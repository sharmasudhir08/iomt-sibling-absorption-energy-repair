"""Shared helpers for the Paper 8 scripts (plan v6, 30 Nov 2026).

Paper 8 extends the earlier study: it reads the earlier study's saved runs and exported scores (read only) and writes only under the
Paper 8 folder. Every scoring rule here is fixed in Paper8-Plan_v6_two_part_failure.md section 3.
"""
import hashlib
import json
import logging
import os
import platform
import sys
from datetime import datetime
from pathlib import Path

import numpy as np
import yaml

P8_ROOT = Path(__file__).resolve().parents[1]


# ----------------------------------------------------------------------------- config, logging, provenance
def load_config(path=None):
    path = Path(path or P8_ROOT / "config" / "paper8.yaml").resolve()
    cfg = yaml.safe_load(path.read_text(encoding="utf-8"))
    cfg["_path"] = str(path)
    cfg["_sha256"] = file_sha256(path)
    root = Path(cfg["paper4_root"])
    cfg["_root"] = root
    cfg["_bases"] = root / cfg["bases_dir"]
    cfg["_export"] = root / cfg["score_export_dir"]
    src = root / "src"
    if str(src) not in sys.path:
        sys.path.insert(0, str(src))
    return cfg


def out_path(*parts):
    p = P8_ROOT.joinpath(*parts)
    p.parent.mkdir(parents=True, exist_ok=True)
    return p


def get_logger(name):
    logs = P8_ROOT / "logs"
    logs.mkdir(parents=True, exist_ok=True)
    lg = logging.getLogger(f"p8.{name}")
    if not lg.handlers:
        lg.setLevel(logging.INFO)
        fmt = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s", "%Y-%m-%d %H:%M:%S")
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S") + f"_pid{os.getpid()}"
        for h in (logging.StreamHandler(sys.stdout), logging.FileHandler(logs / f"{name}_{stamp}.log", encoding="utf-8")):
            h.setFormatter(fmt)
            lg.addHandler(h)
    return lg


def file_sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _json_default(o):
    if isinstance(o, np.integer):
        return int(o)
    if isinstance(o, np.floating):
        return float(o)
    if isinstance(o, np.ndarray):
        return o.tolist()
    return str(o)


def save_json(obj, path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(obj, indent=2, default=_json_default), encoding="utf-8")
    os.replace(tmp, path)


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def versions():
    import sklearn
    out = {"python": platform.python_version(), "numpy": np.__version__, "sklearn": sklearn.__version__,
           "host": platform.node(), "cpu": platform.processor()}
    try:
        import torch
        out.update(torch=torch.__version__, cuda=torch.cuda.is_available(),
                   gpu=torch.cuda.get_device_name(0) if torch.cuda.is_available() else "none")
    except Exception:
        pass
    return out


def check_base_dir(d):
    """1 Dec 2026 (author instruction): never load a 1-epoch, smoke, backup or duplicate base model.
    Refuses names with _1epoch_backup, __v or _partial_, a DO_NOT_USE_1EPOCH_MODEL.txt marker, or history.csv with <= 1 epoch."""
    d = Path(d)
    if any(s in d.name for s in ("_1epoch_backup", "__v", "_partial_")):
        raise SystemExit(f"STOP: non-canonical base folder {d}")
    if (d / "DO_NOT_USE_1EPOCH_MODEL.txt").exists():
        raise SystemExit(f"STOP: {d} is marked DO NOT USE (1-epoch model)")
    h = d / "history.csv"
    if not h.exists() or sum(1 for _ in open(h, encoding="utf-8")) - 1 <= 1:
        raise SystemExit(f"STOP: {d} has no history.csv or only 1 epoch")
    return d


def run_name(model, attack, seed, T=16):
    return f"{model}_loao_T{T}_{attack}_seed{seed}"


# ----------------------------------------------------------------------------- scores and AUROC
def auroc(unknown_mask, score):
    """AUROC with the held-out attack as positive; `score` higher = more likely unknown. Ties: average rank
    (sklearn's roc_auc_score is equivalent to the Mann-Whitney statistic with mid-ranks)."""
    from sklearn.metrics import roc_auc_score
    unknown_mask = np.asarray(unknown_mask, bool)
    if unknown_mask.all() or not unknown_mask.any():
        return float("nan")
    return float(roc_auc_score(unknown_mask, np.asarray(score, np.float64)))


def fpr_at_95tpr(unknown_mask, score):
    from sklearn.metrics import roc_curve
    unknown_mask = np.asarray(unknown_mask, bool)
    if unknown_mask.all() or not unknown_mask.any():
        return float("nan")
    fpr, tpr, _ = roc_curve(unknown_mask, np.asarray(score, np.float64))
    i = np.searchsorted(tpr, 0.95, side="left")
    return float(fpr[min(i, len(fpr) - 1)])


def class_stats(val_energy, val_pred, n_classes, min_n):
    """Per predicted class: mean, SD and sorted energies of validation windows (known classes only)."""
    g_mu, g_sd = float(np.mean(val_energy)), float(np.std(val_energy) or 1.0)
    g_sorted = np.sort(val_energy)
    stats = []
    for c in range(n_classes):
        e = val_energy[val_pred == c]
        if len(e) >= min_n:
            sd = float(np.std(e))
            stats.append({"mu": float(np.mean(e)), "sd": sd if sd > 1e-6 else g_sd, "sorted": np.sort(e),
                          "n": int(len(e)), "fallback": False})
        else:
            stats.append({"mu": g_mu, "sd": g_sd, "sorted": g_sorted, "n": int(len(e)), "fallback": True})
    return stats


def normalised_scores(energy, pred, stats):
    """z: -(E - mu_c)/sd_c ; pct: -(percentile of E among validation windows predicted as c). Higher = unknown."""
    energy = np.asarray(energy, np.float64)
    z = np.empty_like(energy)
    pct = np.empty_like(energy)
    for c, st in enumerate(stats):
        m = pred == c
        if not m.any():
            continue
        z[m] = -(energy[m] - st["mu"]) / st["sd"]
        pct[m] = -np.searchsorted(st["sorted"], energy[m], side="right") / max(len(st["sorted"]), 1)
    return z, pct


def components(y, energy, pred, val_energy, val_pred, hid, sib, n_classes, min_n):
    """Stage 1 AUROC components of one run (plan v6 section 3)."""
    unk = y == hid
    stats = class_stats(val_energy, val_pred, n_classes, min_n)
    z, pct = normalised_scores(energy, pred, stats)
    raw = -np.asarray(energy, np.float64)
    sib_sel = unk | (y == sib)
    return {"A_pool_raw": auroc(unk, raw), "A_pool_z": auroc(unk, z), "A_pool_pct": auroc(unk, pct),
            "A_sib_raw": auroc(unk[sib_sel], raw[sib_sel]), "A_sib_z": auroc(unk[sib_sel], z[sib_sel]),
            "FPR95_pool_raw": fpr_at_95tpr(unk, raw), "FPR95_pool_z": fpr_at_95tpr(unk, z),
            "n_unknown": int(unk.sum()), "n_known": int((~unk).sum()), "n_sibling": int((y == sib).sum()),
            "absorbed_by_sibling": float((pred[unk] == sib).mean()) if unk.any() else float("nan"),
            "n_fallback_classes": int(sum(s["fallback"] for s in stats))}


# ----------------------------------------------------------------------------- bootstrap and verdicts
def bootstrap_seed_mean(values_by_seed, n=10000, rng_seed=42, ci=0.95):
    """values_by_seed: array (n_seeds,) of per-seed values (already averaged over pooled attacks).
    Percentile bootstrap over seeds. Returns mean, lo, hi."""
    v = np.asarray(values_by_seed, np.float64)
    v = v[~np.isnan(v)]
    if len(v) == 0:
        return float("nan"), float("nan"), float("nan")
    rng = np.random.default_rng(rng_seed)
    idx = rng.integers(0, len(v), size=(n, len(v)))
    means = v[idx].mean(axis=1)
    a = (1 - ci) / 2
    return float(v.mean()), float(np.quantile(means, a)), float(np.quantile(means, 1 - a))


def verdict_increase(mean, lo, hi, margin):
    """Four-tier rule for an expected increase of at least `margin` (H1, H3)."""
    if np.isnan(mean):
        return "NOT COMPUTABLE"
    if mean >= margin and lo > 0:
        return "SUPPORTED"
    if lo >= -margin and hi <= margin:
        return "NOT SUPPORTED (equivalent)"
    if hi < 0:
        return "NOT SUPPORTED (opposite)"
    return "INCONCLUSIVE"


def verdict_h2(mean, lo, hi, mean_below, upper_below, not_supported_lower):
    if np.isnan(mean):
        return "NOT COMPUTABLE"
    if mean < mean_below and hi < upper_below:
        return "SUPPORTED"
    if lo >= not_supported_lower:
        return "NOT SUPPORTED"
    return "INCONCLUSIVE"


def verdict_noninferior(lo, margin):
    if np.isnan(lo):
        return "NOT COMPUTABLE"
    return "SUPPORTED (non-inferior)" if lo > -margin else "NOT SUPPORTED"


# ----------------------------------------------------------------------------- families for outlier synthesis
def family_pairs(class_names, parent19, cat_names, held, fam_cfg):
    """Ordered pairs (a, b) of KNOWN classes in one family: the same category (MQTT, Recon, DoS, DDoS) or a listed
    DoS/DDoS protocol pair. The held-out class is never part of a pair."""
    idx = {n: i for i, n in enumerate(class_names)}
    known = [i for i, n in enumerate(class_names) if n != held]
    pairs = set()
    for cat in fam_cfg["categories"]:
        ci = cat_names.index(cat)
        members = [i for i in known if parent19[i] == ci]
        for a in members:
            for b in members:
                if a != b:
                    pairs.add((a, b))
    for a_n, b_n in fam_cfg["protocol_pairs"]:
        if a_n == held or b_n == held:
            continue
        a, b = idx[a_n], idx[b_n]
        pairs.add((a, b))
        pairs.add((b, a))
    return sorted(pairs)


def restrict_pairs(pairs, allowed):
    """Keep only family pairs whose two classes are both in `allowed` (amendment 4: flood classes only)."""
    s = set(allowed)
    return [pr for pr in pairs if pr[0] in s and pr[1] in s]


def extrapolate(xa, xb, alpha, clip):
    """x = x_a + alpha (x_a - x_b), clipped to the scaler range. Works for numpy arrays or torch tensors."""
    if hasattr(alpha, "view") and hasattr(xa, "dim"):
        alpha = alpha.view(-1, *([1] * (xa.dim() - 1)))
    else:
        alpha = np.asarray(alpha).reshape(-1, *([1] * (np.ndim(xa) - 1)))
    x = xa + alpha * (xa - xb)
    return x.clamp(-clip, clip) if hasattr(x, "clamp") else np.clip(x, -clip, clip)


def rescale_rates(x, s, rate_idx, inv_idx, center, scale, clip):
    """Rate features x s and inverse features / s in RAW units (robust scaler inverted), then re-scaled and clipped.
    x: (B, T, F) scaled; s: (B,). numpy or torch."""
    is_t = hasattr(x, "clamp")
    x = x.clone() if is_t else np.array(x, copy=True)
    if is_t:
        import torch
        c = torch.as_tensor(center, dtype=x.dtype, device=x.device)
        sc = torch.as_tensor(scale, dtype=x.dtype, device=x.device)
        s = s.view(-1, 1)
    else:
        c, sc = np.asarray(center, x.dtype), np.asarray(scale, x.dtype)
        s = np.asarray(s, x.dtype).reshape(-1, 1)
    for j in rate_idx:
        raw = x[..., j] * sc[j] + c[j]
        x[..., j] = (raw * s - c[j]) / sc[j]
    for j in inv_idx:
        raw = x[..., j] * sc[j] + c[j]
        x[..., j] = (raw / s - c[j]) / sc[j]
    return x.clamp(-clip, clip) if is_t else np.clip(x, -clip, clip)


def sample_scale(rng, n, ranges):
    """Log-uniform factor from one of the ranges (chosen with equal probability)."""
    r = np.asarray(ranges, np.float64)
    k = rng.integers(0, len(r), n)
    lo, hi = np.log(r[k, 0]), np.log(r[k, 1])
    return np.exp(lo + rng.random(n) * (hi - lo))


def knn_distance(Q, R, k, chunk=2048, exclude_self=False):
    """k-th nearest-neighbour cosine-space distance (L2 on L2-normalised vectors) of each row of Q to rows of R."""
    import torch
    Qn = torch.nn.functional.normalize(Q.float(), dim=1)
    Rn = torch.nn.functional.normalize(R.float(), dim=1)
    kk = k + 1 if exclude_self else k
    out = []
    for i in range(0, len(Qn), chunk):
        d = torch.cdist(Qn[i:i + chunk], Rn)
        out.append(d.topk(min(kk, d.shape[1]), dim=1, largest=False).values[:, -1])
    return torch.cat(out)


def npos_outliers(H, C, k, n_boundary, sigma_scale, n_cand, keep_frac, generator):
    """NPOS-style (Tao et al., ICLR 2023) non-parametric outliers in embedding space, per known class c:
    1) boundary points = the n_boundary class members with the largest k-NN distance to all ID embeddings;
    2) candidates = boundary points + Gaussian noise with SD sigma_scale * per-dimension SD of class c;
    3) keep the keep_frac of candidates with the largest k-NN distance to all ID embeddings.
    No Gaussian model of the class is assumed (unlike VOS). Returns (pool, pool_class)."""
    import torch
    d_id = knn_distance(H, H, k, exclude_self=True)
    P, PC = [], []
    for c in torch.unique(C).tolist():
        m = C == c
        Hc, dc = H[m], d_id[m]
        nb = min(n_boundary, len(Hc))
        b = Hc[dc.topk(nb).indices]
        sd = Hc.float().std(0).clamp_min(1e-6) if len(Hc) > 1 else torch.ones(H.shape[1], device=H.device)
        idx = torch.randint(0, nb, (n_cand,), device=H.device, generator=generator)
        cand = b[idx] + sigma_scale * sd * torch.randn(n_cand, H.shape[1], device=H.device, generator=generator)
        keep = max(1, int(round(n_cand * keep_frac)))
        dc_c = knn_distance(cand, H, k)
        P.append(cand[dc_c.topk(keep).indices])
        PC.append(torch.full((keep,), int(c), device=H.device, dtype=torch.long))
    return torch.cat(P), torch.cat(PC)


def energy_margin_loss(S_in, y_in, S_out, c_out, m_in, m_out):
    """L_E = mean(relu(m_in[y] - S_in)^2) + mean(relu(S_out - m_out[c_out])^2); S = logsumexp logits (higher=known)."""
    import torch
    li = torch.relu(m_in[y_in] - S_in).pow(2).mean()
    lo = torch.relu(S_out - m_out[c_out]).pow(2).mean() if S_out.numel() else S_in.new_zeros(())
    return li + lo, li.detach(), lo.detach()


def balanced_energy_loss(S_in, y_in, S_out, c_out, m_in, m_out, z_gamma, alpha):
    """Amendment D2, arm BE (Choi et al., CVPR 2023, Eq. 7), in our sign convention S = logsumexp (higher = known):
    L = mean(relu(m_in[y] - S_in)^2) + mean( z * relu(S_out - (m_out[c] - alpha[c] * z))^2 ),
    z = Z_gamma of each outlier (detached). The outlier margin is pushed further from the known energies for outliers whose
    predicted class attracts many outliers, and their loss is weighted by z."""
    import torch
    li = torch.relu(m_in[y_in] - S_in).pow(2).mean()
    lo = (z_gamma * torch.relu(S_out - (m_out[c_out] - alpha[c_out] * z_gamma)).pow(2)).mean()
    return li + lo, li.detach(), lo.detach()


def dual_normalized_energy_loss(logits_in, logits_out):
    """Amendment D2, arm DNE (Miao et al., NeurIPS 2024, Eqs. 6-10; training loss only, no test-time adaptation).
    F_j(x_i) = exp(f_j(x_i)) / sum over the joint in+out batch of exp(f_j(.)), computed in log space.
    Class-wise: C_j(in) = sum_i F_j(x_i^in), C_j(out) = sum_i F_j(x_i^out); L_C = sum_j relu(1 - C_j(in))^2 + relu(C_j(out) - 0)^2.
    Sample-wise: S(x) = sum_j F_j(x); L_S = mean_in relu(k/b_in - S)^2 + mean_out relu(S - 0)^2. Returns L_S + L_C."""
    import torch
    allz = torch.cat([logits_in, logits_out], 0).float()
    logF = allz - torch.logsumexp(allz, dim=0, keepdim=True)
    Fm = logF.exp()
    b_in, k = logits_in.shape[0], logits_in.shape[1]
    F_in, F_out = Fm[:b_in], Fm[b_in:]
    L_C = (torch.relu(1.0 - F_in.sum(0)).pow(2) + torch.relu(F_out.sum(0)).pow(2)).sum()
    L_S = torch.relu(k / b_in - F_in.sum(1)).pow(2).mean() + torch.relu(F_out.sum(1)).pow(2).mean()
    return L_S + L_C, L_S.detach(), L_C.detach()


def margins_from_val(S_val, y_val, n_classes, pct_in, pct_out, delta, min_n):
    """Per-class margins from base-model validation energies of each TRUE known class."""
    g_in, g_out = np.percentile(S_val, pct_in), np.percentile(S_val, pct_out) - delta
    m_in, m_out, fb = np.full(n_classes, g_in), np.full(n_classes, g_out), []
    for c in range(n_classes):
        e = S_val[y_val == c]
        if len(e) >= min_n:
            m_in[c] = np.percentile(e, pct_in)
            m_out[c] = np.percentile(e, pct_out) - delta
        else:
            fb.append(c)
    return m_in.astype(np.float32), m_out.astype(np.float32), fb
