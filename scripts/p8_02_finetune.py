"""p8_02 Stage 2 and 3 (plan v6): re-score the saved the earlier study model, fine-tune it with arms N, G, F, and run ODIN.

One process = one (model, attack, seed). Windows are rebuilt ONCE with the earlier study's own code and config (identical
preprocessing) and shared by all arms. the earlier study folders are read only; output goes to <project>/runs/<tag>/<run>/<arm>/.

Arms (plan v6 section 5):
  base  saved the earlier study model re-scored with float32 inference
  N     fine-tuning, the earlier study loss only (control)
  G     fine-tuning + energy-margin loss on generic virtual outliers (VOS-style, embedding space)
  F     fine-tuning + energy-margin loss on family-aware outliers (input space)
  odin  ODIN on the saved model (reference; plan v6 section 6)
Every arm is resumable: an arm whose metrics.json exists is skipped.

  python scripts\\p8_02_finetune.py --model trace_moe --attack TCP_IP-DoS-UDP --seed 42 --tag pilot --execute
  smoke: --epochs 1 --tag smoke  (labelled SMOKE, never reported)
  quick code check on CPU: --device cpu --max-steps 3 --max-eval 20000 --tag codecheck
"""
import argparse
import copy
import gc
import math
import os
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _p8  # noqa: E402

ARMS = ["base", "N", "G", "P", "F", "F2", "F3", "BE", "DNE", "odin", "odin_wide"]   # odin_wide: amendment 1 Dec 2026 (wider eps grid)
# P = NPOS-style outliers (plan v8); F2 = family-aware "far" (larger extrapolation and rescaling);
# F3 = family-aware candidates kept only if far from known classes in embedding space (smoke-test lessons, amendment 2)
ARM_CODE = {"N": 1, "G": 2, "F": 3, "P": 4, "F2": 5, "F3": 6, "BE": 7, "DNE": 8}


# ----------------------------------------------------------------------------- inference
LOGPRIOR = None   # tau * log(training class frequency), set in main (plan v8 Stage 1b / protocol v1)


def infer(model, wd, starts, device, batch=1024):
    """float32 inference (no autocast): energy (logsumexp of 19-class logits), prior-corrected energy
    (logsumexp of logits + tau*log prior, the training-time logit adjustment of the earlier study), MSP, prediction, p(attack)."""
    import torch
    from trace_iomt.train import iterate
    model.eval()
    E, EP, M, P, A = [], [], [], [], []
    lp = torch.tensor(LOGPRIOR, dtype=torch.float32, device=device) if LOGPRIOR is not None else None
    with torch.no_grad():
        for x, p, _ in iterate(wd, starts, batch, device):
            logits, _ = model(x.float(), p)
            l19 = logits["label19"].float()
            pr = model.heads.probabilities(logits)
            E.append(torch.logsumexp(l19, -1).cpu().numpy())
            if lp is not None:
                EP.append(torch.logsumexp(l19 + lp, -1).cpu().numpy())
            M.append(pr["label19"].max(-1).values.cpu().numpy())
            P.append(l19.argmax(-1).cpu().numpy().astype(np.int8))
            A.append(pr["label2"][:, 1].cpu().numpy())
    cat = lambda v: np.concatenate(v) if v else np.zeros(0)  # noqa: E731
    out = {"energy": cat(E).astype(np.float32), "msp": cat(M).astype(np.float32), "pred": cat(P),
           "p_attack": cat(A).astype(np.float32)}
    if EP:
        out["energy_pc"] = cat(EP).astype(np.float32)
    return out


def odin_scores(model, wd, starts, device, T, eps, batch=512):
    """ODIN: max softmax of f(x~)/T with x~ = x - eps * sign(grad_x of -log max softmax(f(x)/T)).
    cuDNN is disabled so the recurrent layers can back-propagate in eval mode."""
    import torch
    from trace_iomt.train import iterate
    model.eval()
    out = []
    with torch.backends.cudnn.flags(enabled=False):
        for x, p, _ in iterate(wd, starts, batch, device):
            x = x.float()
            if eps > 0:
                x = x.clone().requires_grad_(True)
                l19 = model(x, p)[0]["label19"].float() / T
                loss = torch.nn.functional.cross_entropy(l19, l19.argmax(-1))
                g, = torch.autograd.grad(loss, x)
                x = (x - eps * g.sign()).detach()
            with torch.no_grad():
                l19 = model(x, p)[0]["label19"].float() / T
                out.append(torch.softmax(l19, -1).max(-1).values.cpu().numpy())
    return np.concatenate(out).astype(np.float64)


# ----------------------------------------------------------------------------- metrics of one arm
def arm_metrics(sc, y, val, val_y, hid, sib, names, min_n, budgets, benign_idx):
    from sklearn.metrics import f1_score
    unk = y == hid
    comp = _p8.components(y, sc["energy"].astype(np.float64), sc["pred"].astype(np.int64), val["energy"].astype(np.float64),
                          val["pred"].astype(np.int64), hid, sib, len(names), min_n)
    comp["A_pool_msp"] = _p8.auroc(unk, -sc["msp"].astype(np.float64))
    if "energy_pc" in sc:   # prior-corrected energy (protocol v1, Stage 1b score applied to every arm)
        epc = -sc["energy_pc"].astype(np.float64)
        sib_sel = unk | (y == sib)
        comp["A_pool_pc"] = _p8.auroc(unk, epc)
        comp["A_sib_pc"] = _p8.auroc(unk[sib_sel], epc[sib_sel])
        comp["FPR95_pool_pc"] = _p8.fpr_at_95tpr(unk, epc)
    known = ~unk
    labels = np.unique(y[known])
    comp["known_macro_f1_19"] = float(f1_score(y[known], sc["pred"][known].astype(np.int64), labels=labels,
                                               average="macro", zero_division=0))
    comp["heldout_called_attack"] = float((sc["p_attack"][unk] > 0.5).mean()) if unk.any() else float("nan")
    # absorber of THIS model (H5): known class receiving most held-out test windows; its level = median percentile of
    # its validation energies among all validation energies (validation windows only)
    cnt = np.bincount(sc["pred"][unk].astype(np.int64), minlength=len(names))
    cnt[hid] = -1
    ab = int(cnt.argmax())
    allv = np.sort(val["energy"].astype(np.float64))
    ev = val["energy"][val["pred"].astype(np.int64) == ab].astype(np.float64)
    comp["absorber"] = names[ab]
    comp["absorber_share"] = float(cnt[ab] / max(unk.sum(), 1))
    comp["absorber_val_pct"] = float(np.median(np.searchsorted(allv, ev, side="right") / len(allv))) if len(ev) else float("nan")
    # Stage 3: thresholds on Benign VALIDATION windows, detection on the held-out attack, alerts on Benign test windows
    stats = _p8.class_stats(val["energy"].astype(np.float64), val["pred"].astype(np.int64), len(names), min_n)
    z_test, _ = _p8.normalised_scores(sc["energy"], sc["pred"].astype(np.int64), stats)
    z_val, _ = _p8.normalised_scores(val["energy"], val["pred"].astype(np.int64), stats)
    scores = {"raw": (-sc["energy"].astype(np.float64), -val["energy"].astype(np.float64)), "z": (z_test, z_val)}
    if "energy_pc" in sc and "energy_pc" in val:
        scores["pc"] = (-sc["energy_pc"].astype(np.float64), -val["energy_pc"].astype(np.float64))
    ben_t, ben_v = y == benign_idx, val_y == benign_idx
    s3 = {}
    for nm, (st, sv) in scores.items():
        for b in budgets:
            thr = float(np.quantile(sv[ben_v], 1 - b))
            s3[f"{nm}_b{b}"] = {"threshold": thr, "heldout_detection": float((st[unk] > thr).mean()),
                                "benign_test_alert_rate": float((st[ben_t] > thr).mean()),
                                "benign_alerts_per_10k": float((st[ben_t] > thr).mean() * 1e4)}
    comp["stage3"] = s3
    return comp


# ----------------------------------------------------------------------------- outlier generators
class VOSPool:
    """Generic virtual outliers (embedding space): class means + shared covariance; keep the farthest samples."""

    def __init__(self, cfg_vos, n_classes, mode="vos", cfg_npos=None):
        self.c, self.n, self.mode, self.cn = cfg_vos, n_classes, mode, cfg_npos
        self.pool, self.pool_cls = None, None

    def refresh(self, model, wd, train_by_class, device, rng):
        import torch
        from trace_iomt.train import iterate
        model.eval()
        H, C = [], []
        with torch.no_grad():
            for c, st in train_by_class.items():
                take = st if len(st) <= self.c["per_class_embed"] else rng.choice(st, self.c["per_class_embed"], replace=False)
                for x, p, _ in iterate(wd, np.sort(take), 1024, device):
                    H.append(model(x.float(), p)[1].float())
                    C.append(torch.full((len(x),), c, device=device))
        H, C = torch.cat(H), torch.cat(C)
        if self.mode == "bank":   # arm F3: keep the embedding bank only
            self.bank = H
            model.train()
            return
        if self.mode == "npos":   # arm P (plan v8): non-parametric outliers, same embeddings, no Gaussian model
            g = torch.Generator(device=device)
            g.manual_seed(int(rng.integers(0, 2 ** 31 - 1)))
            n = self.cn
            self.pool, self.pool_cls = _p8.npos_outliers(H, C.long(), n["k"], n["n_boundary"], n["sigma_scale"],
                                                         n["candidates_per_class"], n["keep_frac"], g)
            model.train()
            return
        classes = sorted(train_by_class)
        mus = torch.stack([H[C == c].mean(0) for c in classes])
        Hc = H - mus[torch.searchsorted(torch.tensor(classes, device=device), C)]
        d = H.shape[1]
        cov = Hc.T @ Hc / max(len(H) - 1, 1) + self.c["ridge"] * torch.eye(d, device=device)
        L = torch.linalg.cholesky(cov)
        prec = torch.cholesky_inverse(L)
        g = torch.Generator(device=device)
        g.manual_seed(int(rng.integers(0, 2 ** 31 - 1)))
        P, PC = [], []
        k = max(1, int(round(self.c["samples_per_class"] * self.c["keep_frac"])))
        for i, c in enumerate(classes):
            z = torch.randn(self.c["samples_per_class"], d, device=device, generator=g)
            s = mus[i] + z @ L.T
            md = ((s - mus[i]) @ prec * (s - mus[i])).sum(1)
            P.append(s[md.topk(k).indices])
            PC.append(torch.full((k,), c, device=device, dtype=torch.long))
        self.pool, self.pool_cls = torch.cat(P), torch.cat(PC)
        model.train()

    def sample(self, n, rng):
        i = rng.integers(0, len(self.pool), n)
        return self.pool[i], self.pool_cls[i]


class FamilyOutliers:
    """Family-aware outliers (input space): sibling extrapolation + rate rescaling, from known TRAINING windows."""

    def __init__(self, cfg_fam, wd, train_by_class, held, device):
        h = wd.hierarchy
        names, parent19 = h.classes["label19"], list(h.parent19)
        cats = h.classes["label6"]
        self.cf, self.wd, self.dev = cfg_fam, wd, device
        self.tbc = train_by_class
        fl = [names.index(n) for n in cfg_fam["flood_classes"] if n != held]
        self.flood = [c for c in fl if c in train_by_class]
        self.pairs = [pr for pr in _p8.family_pairs(names, parent19, cats, held, cfg_fam)
                      if pr[0] in train_by_class and pr[1] in train_by_class]
        if cfg_fam.get("floods_only"):      # amendment 4: non-flood pairs damaged Malformed/VulScan in the smoke test
            self.pairs = _p8.restrict_pairs(self.pairs, self.flood)
        assert self.pairs, "no family pairs"
        feats = list(wd.features)
        self.rate_idx = [feats.index(f) for f in cfg_fam["rate_features"]]
        self.inv_idx = [feats.index(f) for f in cfg_fam["inverse_features"]]
        self.center, self.scale, self.clip = wd.scaler.center_, wd.scaler.scale_, float(wd.scaler.clip)

    def _pick(self, cls, rng):
        return np.array([self.tbc[c][rng.integers(0, len(self.tbc[c]))] for c in cls], dtype=np.int64)

    def sample(self, n, rng):
        import torch
        n_ex = n // 2
        n_rs = n - n_ex
        pr = [self.pairs[i] for i in rng.integers(0, len(self.pairs), n_ex)]
        a, b = np.array([p[0] for p in pr]), np.array([p[1] for p in pr])
        xa, pa, _ = self.wd.gather(self._pick(a, rng))
        xb, _, _ = self.wd.gather(self._pick(b, rng))
        alpha = rng.uniform(self.cf["alpha_low"], self.cf["alpha_high"], n_ex)
        x1 = _p8.extrapolate(xa.astype(np.float32), xb.astype(np.float32), alpha.astype(np.float32), self.clip)
        rc = np.array([self.flood[i] for i in rng.integers(0, len(self.flood), n_rs)])
        xr, prr, _ = self.wd.gather(self._pick(rc, rng))
        s = _p8.sample_scale(rng, n_rs, self.cf["scale_ranges"]).astype(np.float32)
        x2 = _p8.rescale_rates(xr.astype(np.float32), s, self.rate_idx, self.inv_idx, self.center, self.scale, self.clip)
        x = torch.from_numpy(np.ascontiguousarray(np.concatenate([x1, x2]).astype(np.float32))).to(self.dev)
        p = torch.from_numpy(np.ascontiguousarray(np.concatenate([pa, prr]))).to(self.dev)
        c = torch.from_numpy(np.concatenate([a, rc]).astype(np.int64)).to(self.dev)
        return x, p, c


# ----------------------------------------------------------------------------- fine-tuning
def finetune(arm, base, wd, rc, s2, device, seed, m_in, m_out, train_by_class, held, log, epochs, max_steps):
    import torch
    from trace_iomt.models.heads import HierarchicalLoss
    from trace_iomt.train import _priors, iterate
    from trace_iomt.data.windows import class_balanced_sample
    model = copy.deepcopy(base).to(device)
    torch.manual_seed(seed * 100 + 7)
    crit = HierarchicalLoss(model.heads, _priors(wd), rc["loss"]).to(device)
    opt = torch.optim.AdamW(model.parameters(), lr=s2["lr"], weight_decay=s2["weight_decay"])
    use_amp = bool(s2["amp"]) and device.type == "cuda"
    scaler = torch.amp.GradScaler("cuda", enabled=use_amp)
    bw = float((rc["model"].get("moe") or {}).get("balance_weight", 0.01))
    lam = 0.0 if arm == "N" else float(s2["lambda_energy"])
    if arm == "DNE":                     # amendment D2: the DNE loss has weight 1 in Miao et al. (scale-free, normalized)
        lam = float(s2.get("lambda_dne", 1.0))
    mi, mo = torch.tensor(m_in, device=device), torch.tensor(m_out, device=device)
    # BE and DNE use arm G's virtual outliers, so that only the loss differs from G (amendment D2)
    vos = (VOSPool(s2["vos"], len(mi)) if arm in ("G", "BE", "DNE") else VOSPool(s2["vos"], len(mi), mode="npos", cfg_npos=s2["npos"]) if arm == "P" else None)
    be_gamma, be_beta = float(s2.get("be_gamma", 0.75)), float(s2.get("be_beta", 0.05))
    be_alpha = (be_beta * len(mi) * (mi - mo)).clamp(min=0.0)     # alpha_c = beta * K * (gap of class c), Choi et al. appendix
    be_prior = None
    fam_cfg = {**s2["family"], **s2["family_far"]} if arm == "F2" else s2["family"]
    fam = FamilyOutliers(fam_cfg, wd, train_by_class, held, device) if arm in ("F", "F2", "F3") else None
    if arm == "F3":
        vos = VOSPool(s2["vos"], len(mi), mode="bank")
    lab = wd.labels("train", "label19")
    oversample = bool(rc.get("data", {}).get("oversample_small_classes", False))
    hist, steps_done, ep_states = [], 0, {}
    for ep in range(1, epochs + 1):
        t0 = time.time()
        # identical sample order for every arm (seed independent of the arm)
        idx = class_balanced_sample(lab, rc["windows"]["max_windows_per_class_train"], seed * 1000 + 500 + ep, oversample)
        starts = wd.starts["train"][idx]
        rng = np.random.default_rng([seed, ARM_CODE[arm], ep])
        if vos is not None:
            vos.refresh(model, wd, train_by_class, device, rng)
        if arm == "BE" and be_prior is None:
            # class prior of the outliers (Choi et al., Eq. 3): share of outliers predicted as each class by the starting
            # (saved) model; raised to gamma and L1-normalized (Eq. 6). Computed once, before any update.
            with torch.no_grad():
                h_p, _ = vos.sample(8192, rng)
                pred = model.heads(h_p)["label19"].float().argmax(-1)
                cnt = torch.bincount(pred, minlength=len(mi)).float() + 1.0
                pg = (cnt / cnt.sum()).pow(be_gamma)
                be_prior = pg / pg.sum()
            log.info(f"[BE] outlier class prior (gamma {be_gamma}): max {float(be_prior.max()):.3f} min {float(be_prior.min()):.4f}")
        model.train()
        tot = li_s = lo_s = 0.0
        n = 0
        for x, p, y in iterate(wd, starts, s2["batch_size"], device):
            with torch.autocast(device_type=device.type, enabled=use_amp):
                logits, h = model(x, p)
                loss, _ = crit(logits, y)
                aux = getattr(model, "aux_loss", None)
                if aux is not None and bw > 0:
                    loss = loss + bw * aux
                if lam > 0:
                    S_in = torch.logsumexp(logits["label19"].float(), -1)
                    if arm == "F3":
                        ff = s2["family_filter"]
                        xo, po, c_out = fam.sample(s2["n_out_per_step"] * ff["candidate_mult"], rng)
                        with torch.no_grad():
                            dk = _p8.knn_distance(model(xo, po)[1].float(), vos.bank, ff["k"])
                        keep = dk.topk(s2["n_out_per_step"]).indices
                        xo, po, c_out = xo[keep], po[keep], c_out[keep]
                        S_out = torch.logsumexp(model(xo, po)[0]["label19"].float(), -1)
                    elif vos is not None:
                        h_out, c_out = vos.sample(s2["n_out_per_step"], rng)
                        z_out = model.heads(h_out)["label19"].float()
                        S_out = torch.logsumexp(z_out, -1)
                    else:
                        xo, po, c_out = fam.sample(s2["n_out_per_step"], rng)
                        S_out = torch.logsumexp(model(xo, po)[0]["label19"].float(), -1)
                    if arm == "BE":
                        zg = (torch.softmax(z_out, -1) * be_prior[None, :]).sum(-1).detach()   # Z_gamma (Eq. 6), detached
                        le, li, lo = _p8.balanced_energy_loss(S_in, y["label19"].long(), S_out, c_out.long(), mi, mo, zg, be_alpha)
                    elif arm == "DNE":
                        le, li, lo = _p8.dual_normalized_energy_loss(logits["label19"].float(), z_out)
                    else:
                        le, li, lo = _p8.energy_margin_loss(S_in, y["label19"].long(), S_out, c_out.long(), mi, mo)
                    loss = loss + lam * le
                    li_s += float(li)
                    lo_s += float(lo)
            opt.zero_grad(set_to_none=True)
            scaler.scale(loss).backward()
            scaler.unscale_(opt)
            torch.nn.utils.clip_grad_norm_(model.parameters(), s2["grad_clip"])
            scaler.step(opt)
            scaler.update()
            if not math.isfinite(float(loss)):
                raise RuntimeError(f"{arm}: non-finite loss at epoch {ep}, step {n}")
            tot += float(loss)
            n += 1
            steps_done += 1
            if max_steps and n >= max_steps:
                break
        row = {"epoch": ep, "loss": tot / max(n, 1), "energy_in": li_s / max(n, 1), "energy_out": lo_s / max(n, 1),
               "steps": n, "seconds": round(time.time() - t0, 1)}
        hist.append(row)
        ep_states[ep] = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}   # amendment 4
        log.info(f"[{arm}] epoch {ep}: loss {row['loss']:.4f} | L_in {row['energy_in']:.4f} L_out {row['energy_out']:.4f} "
                 f"| {n} steps | {row['seconds']}s")
    return model, hist, ep_states


# ----------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=None)
    ap.add_argument("--model", default="trace_moe")
    ap.add_argument("--attack", required=True)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--arms", nargs="+", default=["base", "N", "G", "F"])
    ap.add_argument("--epochs", type=int, default=None)
    ap.add_argument("--max-steps", type=int, default=0, help="code check only")
    ap.add_argument("--max-eval", type=int, default=0, help="code check only: evaluate on a fixed subsample")
    ap.add_argument("--odin-val-max", type=int, default=None)
    ap.add_argument("--odin-test-max", type=int, default=0)
    ap.add_argument("--device", default="auto")
    ap.add_argument("--tag", default="pilot")
    ap.add_argument("--execute", action="store_true")
    ap.add_argument("--lambda-energy", type=float, default=None,
                    help="amendment D1 (1 Dec 2026) only: override lambda; use a separate --tag (d1_*), never 'final'")
    a = ap.parse_args()
    if a.lambda_energy is not None and a.tag == "final":
        raise SystemExit("STOP: --lambda-energy is for the D1 ablation; use a d1_* tag, not 'final'")
    cfg = _p8.load_config(a.config)
    s2 = cfg["stage2"]
    epochs = a.epochs or s2["epochs"]
    for arm in a.arms:
        assert arm in ARMS, arm
    name = _p8.run_name(a.model, a.attack, a.seed, cfg["T"])
    root = _p8.P8_ROOT / "runs" / a.tag / name
    todo = [arm for arm in a.arms if not (root / arm / "metrics.json").exists()]
    print(f"{name}: arms {a.arms}; to do {todo}; epochs {epochs}; out {root}")
    if not a.execute or not todo:
        return
    # lambda fallback rule (plan v7 section 5): pilot and full runs use the lambda decided from the smoke test only
    if a.tag not in ("smoke", "codecheck", "gpucheck") and any(arm in ("G", "F", "P", "F2", "F3", "BE", "DNE") for arm in todo):
        rf = _p8.P8_ROOT / "results" / "stage2" / "lambda_rule.json"
        if not rf.exists():
            raise SystemExit("STOP: results/stage2/lambda_rule.json missing; run the smoke test and p8_04 --tag smoke first")
        s2 = {**s2, "lambda_energy": float(_p8.load_json(rf)["lambda_for_pilot_and_full"])}
    if a.lambda_energy is not None:      # amendment D1: explicit lambda for the ablation runs
        s2 = {**s2, "lambda_energy": float(a.lambda_energy)}
    log = _p8.get_logger(f"p8_02_{a.tag}_{a.model}_{a.attack}_s{a.seed}")
    log.info(f"lambda_energy = {s2['lambda_energy']}")
    import torch
    from trace_iomt.experiment import load_prepared, build_run_windows
    from trace_iomt.models.factory import build_model
    from trace_iomt.utils import resolve_device
    device = resolve_device(a.device) if a.device != "cpu" else torch.device("cpu")
    bdir = _p8.check_base_dir(cfg["_bases"] / name)   # 1 Dec 2026: refuse 1-epoch / non-canonical folders
    rc = _p8.load_json(bdir / "config.json")
    bm = _p8.load_json(bdir / "metrics.json")
    sib_file = _p8.P8_ROOT / "results" / "stage1" / "siblings.json"
    sibs = _p8.load_json(sib_file)["siblings"]
    t0 = time.time()
    holder = [load_prepared(rc)]
    wd = build_run_windows(holder, rc, "loao", a.seed, None, log)
    del holder
    gc.collect()
    t_build = time.time() - t0
    rep = wd.report
    assert rep["n_windows_test"] == bm["data_report"]["n_windows_test"], "test windows differ from the earlier study"
    assert rep["n_windows_val"] == bm["data_report"]["n_windows_val"], "validation windows differ from the earlier study"
    names = wd.hierarchy.classes["label19"]
    hid = wd.hierarchy.index["label19"][a.attack]
    sib = sibs[a.attack]["sibling_index"]
    assert names[sib] == sibs[a.attack]["sibling"]
    benign = names.index("Benign")
    st_test, st_val = wd.starts["test"], wd.starts["val"]
    if a.max_eval:
        r = np.random.default_rng(0)
        st_test = np.sort(r.choice(st_test, min(a.max_eval, len(st_test)), replace=False))
        st_val = np.sort(r.choice(st_val, min(a.max_eval, len(st_val)), replace=False))
    y = wd.y["label19"][st_test + wd.T - 1].astype(np.int64)
    val_y = wd.y["label19"][st_val + wd.T - 1].astype(np.int64)
    # protocol amendment 1: explore on the FIRST half (time order) of each test file, confirm on the SECOND half
    import pandas as pd
    from trace_iomt.data.loaders import cache_path
    tab = pd.read_parquet(cache_path(rc["paths"]["processed_dir"], "ciciomt2024"), columns=["source_file", "row_in_file"])
    rows = wd.row_index[st_test + wd.T - 1]
    fr = pd.DataFrame({"f": tab["source_file"].to_numpy()[rows], "r": tab["row_in_file"].to_numpy()[rows]})
    del tab
    gc.collect()
    test_half = np.where(fr.groupby("f")["r"].rank(method="first", pct=True).to_numpy() <= 0.5, 0, 1).astype(np.int8)
    log.info(f"test halves: dev (first half of each file) {int((test_half == 0).sum()):,} | eval (second half) "
             f"{int((test_half == 1).sum()):,} | held-out dev {int(((y == hid) & (test_half == 0)).sum()):,} "
             f"eval {int(((y == hid) & (test_half == 1)).sum()):,}")
    assert not (val_y == hid).any()
    if not a.max_eval:
        assert (y == hid).sum() == bm["ood"]["energy"]["n_unknown"], "held-out test windows differ from the earlier study"
    log.info(f"windows built in {t_build:.0f}s | test {len(st_test):,} val {len(st_val):,} | sibling {names[sib]} | device {device}")
    base = build_model(rc["model"]["name"], len(wd.features), wd.hierarchy, rc["model"])
    base.load_state_dict(torch.load(bdir / "model.pt", map_location="cpu", weights_only=True), strict=True)
    base = base.to(device).eval()
    train_by_class = {}
    tl = wd.labels("train", "label19")
    for c in np.unique(tl):
        train_by_class[int(c)] = wd.starts["train"][tl == c]
    assert hid not in train_by_class, "held-out class in training windows"
    global LOGPRIOR
    from trace_iomt.data.windows import class_counts
    cnt = class_counts(wd.labels("train", "label19"), len(names)).astype(np.float64)   # exactly the earlier study's _priors
    cnt = np.maximum(cnt, 1.0)                     # same clamp as the earlier study's HierarchicalLoss
    LOGPRIOR = (float(rc["loss"].get("tau", 1.0)) * np.log(cnt / cnt.sum())).astype(np.float32)
    base_val = infer(base, wd, st_val, device)
    m_in, m_out, fb = _p8.margins_from_val(base_val["energy"].astype(np.float64), val_y, len(names), s2["margin_in_pct"],
                                           s2["margin_out_pct"], s2["margin_out_delta"], s2["min_val_per_class"])
    common = {"plan": "Paper8-Plan_v7_final.md (design of v6)", "label": "SMOKE (never reported)" if a.tag == "smoke" else a.tag,
              "run": name, "model": a.model, "attack": a.attack, "seed": a.seed, "sibling": names[sib],
              "epochs": epochs, "lambda_energy": float(s2["lambda_energy"]),
              "lambda_dne": float(s2.get("lambda_dne", 1.0)),   # weight of the DNE loss (arm DNE only; amendment D2)
              "max_steps": a.max_steps, "max_eval": a.max_eval, "device": str(device),
              "config_sha256": cfg["_sha256"], "script_sha256": _p8.file_sha256(__file__),
              "helpers_sha256": _p8.file_sha256(HERE / "_p8.py"), "base_model_sha256": _p8.file_sha256(bdir / "model.pt"),
              "versions": _p8.versions(), "windows_build_s": round(t_build, 1),
              "margins": {"m_in": m_in.tolist(), "m_out": m_out.tolist(), "fallback_classes": fb}}
    for arm in todo:
        t1 = time.time()
        if device.type == "cuda":
            torch.cuda.reset_peak_memory_stats()
        hist = []
        if arm in ("odin", "odin_wide"):
            oc = cfg[arm]
            vmax = a.odin_val_max or oc["val_max_windows"]
            r = np.random.default_rng(1)
            vs = np.sort(r.choice(st_val, min(vmax, len(st_val)), replace=False))
            grid = {}
            for eps in oc["eps_grid"]:
                grid[eps] = float(odin_scores(base, wd, vs, device, oc["temperature"], eps).mean())
                log.info(f"[odin] eps {eps}: mean val MSP {grid[eps]:.6f}")
            best = max(grid, key=grid.get)
            edge = best in (oc["eps_grid"][0], oc["eps_grid"][-1])
            ts = st_test if not a.odin_test_max else np.sort(np.random.default_rng(2).choice(st_test, min(a.odin_test_max, len(st_test)), replace=False))
            yt = wd.y["label19"][ts + wd.T - 1].astype(np.int64)
            res = {"eps_grid_mean_val_msp": {str(k): v for k, v in grid.items()}, "eps_chosen": best, "eps_at_edge": edge}
            for eps in sorted(({best, 0.0} if edge else {best}) | (set(oc.get("also_score", [])))):
                s = odin_scores(base, wd, ts, device, oc["temperature"], eps)
                res[f"A_pool_odin_eps{eps}"] = _p8.auroc(yt == hid, -s)
                res[f"FPR95_odin_eps{eps}"] = _p8.fpr_at_95tpr(yt == hid, -s)
            res["n_test_scored"] = int(len(ts))
            met = {**common, "arm": arm, **res}
            sc = None
        else:
            if arm == "base":
                model = base
            else:
                model, hist, ep_states = finetune(arm, base, wd, rc, s2, device, a.seed, m_in, m_out, train_by_class, a.attack, log,
                                       epochs, a.max_steps)
            sc = infer(model, wd, st_test, device)
            val = base_val if arm == "base" else infer(model, wd, st_val, device)
            halves = {}
            for half, hname in ((0, "dev"), (1, "eval")):
                hm = test_half == half
                sub = {k_: v_[hm] for k_, v_ in sc.items()}
                halves[hname] = arm_metrics(sub, y[hm], val if arm != "base" else base_val, val_y, hid, sib, names,
                                                  s2["min_val_per_class"], cfg["stage3"]["benign_budgets"], benign)
            met = {**common, "arm": arm, **arm_metrics(sc, y, val, val_y, hid, sib, names, s2["min_val_per_class"],
                                                         cfg["stage3"]["benign_budgets"], benign), "halves": halves}
            if arm == "base" and not a.max_eval:
                ex = np.load(cfg["_export"] / f"{name}.npz")
                diff = np.abs(sc["energy"].astype(np.float64) - ex["energy"].astype(np.float64))
                met["check_vs_paper4_export"] = {"energy_max_abs_diff": float(diff.max()),
                                                 "energy_mean_abs_diff": float(diff.mean()),
                                                 "auroc_paper4": float(bm["ood"]["energy"]["auroc"]),
                                                 "auroc_float32": met["A_pool_raw"]}
        met["history"] = hist
        met["seconds"] = round(time.time() - t1, 1)
        if device.type == "cuda":
            met["peak_gpu_mb"] = round(torch.cuda.max_memory_allocated() / 2 ** 20, 1)
        d = root / arm
        tmp = root / f"{arm}.{os.getpid()}.tmp"
        tmp.mkdir(parents=True, exist_ok=True)
        if sc is not None:
            np.savez_compressed(tmp / "scores.npz", test_energy=sc["energy"], test_energy_pc=sc.get("energy_pc", np.zeros(0, np.float32)), test_msp=sc["msp"], test_pred=sc["pred"],
                                test_p_attack=sc["p_attack"], test_y=y.astype(np.int8), test_half=test_half,
                                val_energy=(base_val if arm == "base" else val)["energy"],
                                val_pred=(base_val if arm == "base" else val)["pred"], val_y=val_y.astype(np.int8))
        if arm in ARM_CODE:
            torch.save({k: v.detach().cpu() for k, v in model.state_dict().items()}, tmp / "model.pt")
            (tmp / "epochs").mkdir(exist_ok=True)
            for ep_, st_ in ep_states.items():          # amendment 4: epoch chosen later on the dev half
                torch.save(st_, tmp / "epochs" / f"epoch_{ep_}.pt")
            del model
        _p8.save_json(met, tmp / "metrics.json")
        if d.exists():
            raise SystemExit(f"STOP: {d} exists without metrics.json; inspect it (nothing overwritten)")
        for attempt_ in range(10):          # Windows: antivirus/indexer can briefly lock a new file (seen 30 Nov 2026)
            try:
                os.replace(tmp, d)
                break
            except PermissionError as e_:
                log.warning(f"[{arm}] rename failed ({e_!r}); retry {attempt_ + 1}/10 in 3 s")
                gc.collect()
                time.sleep(3)
        else:
            raise SystemExit(f"STOP: could not rename {tmp} to {d}; results are complete inside {tmp}")
        msg = f"[{arm}] done in {met['seconds']}s"
        if "A_pool_raw" in met:
            msg += (f" | pool raw {met['A_pool_raw']:.4f} z {met['A_pool_z']:.4f} | sib {met['A_sib_raw']:.4f} | "
                    f"known F1-19 {met['known_macro_f1_19']:.4f}")
        log.info(msg)
        if device.type == "cuda":
            torch.cuda.empty_cache()
    log.info(f"p8_02 finished {name} ({a.tag}) in {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
