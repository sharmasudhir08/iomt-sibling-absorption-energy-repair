"""p8_12 Tier B (B1 + B2), 1 Dec 2026. GPU INFERENCE ONLY on saved models; no training.

For one (model, attack, seed): rebuild the windows exactly as p8_02 does (the earlier study code and config), load the saved
the earlier study base model and the four fine-tuned arms (N, G, P, F2) from runs/final, and extract the embedding h (the input
of the classification heads) for:
  * a class-balanced bank of training windows (at most 200,000, as the earlier study's kNN score), held-out class absent;
  * eval-half test windows: all held-out windows (cap 20,000), 20,000 absorber windows, 20,000 Benign windows and a
    uniform sample of 60,000 known windows.
Per arm it reports (label: EXPLORATORY, post hoc, descriptive):
  B2  kNN-50 score (distance to the 50th nearest bank embedding, L2-normalised, Sun et al. 2022) and Mahalanobis score
      (minimum class-conditional distance, shared Ledoit-Wolf covariance): pooled AUROC (held-out vs uniform known) and
      within-sibling AUROC (held-out vs absorber); energy AUROC on the same windows for comparison.
  B1  geometry: distance of held-out embeddings to the absorber centroid relative to the absorber's own windows;
      share of each held-out window's 50 nearest bank neighbours that belong to the absorber; silhouette (cosine)
      of held-out vs absorber (2,000 each).
  C1  (added 1 Dec 2026) alert budgets: thresholds at 1% and 5% of up to 20,000 VALIDATION Benign windows
      for energy, kNN-50 and Mahalanobis (one global threshold each); detection rate on the held-out sample and Benign
      alert rate on the eval-half Benign sample.
  C2  (added 1 Dec 2026) seed 42 only: 1,500 embeddings per group (held-out, absorber, Benign) per arm, float16, saved to
      B1B2/emb/ for visualization.
Self-check: energies recomputed here are compared with runs/final/<run>/<arm>/scores.npz on the same windows.

  python -I scripts\\p8_12_embeddings.py --model trace_moe --attack TCP_IP-DoS-UDP --seed 42 --execute
  python -I scripts\\p8_12_embeddings.py --summarize
"""
import argparse
import gc
import glob
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _p8  # noqa: E402

OUT = _p8.P8_ROOT / "results" / "saved_artifact_analyses_20261201" / "B1B2"
ARMS = ["base", "N", "G", "P", "F2"]
RNG = 20261201


def embed(model, wd, starts, device, batch=2048):
    import torch
    from trace_iomt.train import iterate
    model.eval()
    H, E = [], []
    with torch.no_grad():
        for x, p, _ in iterate(wd, starts, batch, device):
            logits, h = model(x.float(), p)
            H.append(h.float().cpu())
            E.append(torch.logsumexp(logits["label19"].float(), -1).cpu())
    return torch.cat(H), torch.cat(E).numpy().astype(np.float64)


def knn_and_share(Q, R, r_lab, k, absorber, chunk=1024):   # 1024: GPU memory headroom when a D1 lane runs in parallel
    import torch
    Qn = torch.nn.functional.normalize(Q.float(), dim=1)
    Rn = torch.nn.functional.normalize(R.float(), dim=1)
    dist, share = [], []
    for i in range(0, len(Qn), chunk):
        d = torch.cdist(Qn[i:i + chunk], Rn)
        v, ix = d.topk(k, dim=1, largest=False)
        dist.append(v[:, -1].cpu())
        share.append((r_lab[ix] == absorber).float().mean(1).cpu())
    return torch.cat(dist).numpy(), torch.cat(share).numpy()


def maha_fit(R, r_lab):
    from sklearn.covariance import LedoitWolf
    R = R.numpy().astype(np.float64)
    cls = np.unique(r_lab)
    mu = np.stack([R[r_lab == c].mean(0) for c in cls])
    return mu, LedoitWolf().fit(R - mu[np.searchsorted(cls, r_lab)]).precision_


def mahalanobis(Q, R=None, r_lab=None, fit=None):
    mu, P = fit if fit is not None else maha_fit(R, r_lab)
    Q = Q.numpy().astype(np.float64)
    best = np.full(len(Q), np.inf)
    for m in mu:
        d = Q - m
        best = np.minimum(best, np.einsum("ij,jk,ik->i", d, P, d))
    return best


def run(a):
    import torch
    from sklearn.metrics import roc_auc_score, silhouette_score
    cfg = _p8.load_config()
    name = _p8.run_name(a.model, a.attack, a.seed, cfg["T"])
    out = OUT / f"{name}.json"
    fulldir = Path(a.full_dir) if a.full_dir else OUT / "full"
    full_missing = [arm for arm in ARMS if not (fulldir / f"{name}_{arm}.npz").exists()]
    if out.exists() and not (a.save_full_only and full_missing):
        print(f"{name}: done already")
        return
    print(f"{name}: to do; out {out}")
    if not a.execute:
        return
    OUT.mkdir(parents=True, exist_ok=True)
    log = _p8.get_logger(f"p8_12_{a.model}_{a.attack}_s{a.seed}")
    from trace_iomt.experiment import load_prepared, build_run_windows
    from trace_iomt.models.factory import build_model
    from trace_iomt.utils import resolve_device
    device = resolve_device("auto")
    bdir = _p8.check_base_dir(cfg["_bases"] / name)
    rc, bm = _p8.load_json(bdir / "config.json"), _p8.load_json(bdir / "metrics.json")
    t0 = time.time()
    holder = [load_prepared(rc)]
    wd = build_run_windows(holder, rc, "loao", a.seed, None, log)
    del holder
    gc.collect()
    assert wd.report["n_windows_test"] == bm["data_report"]["n_windows_test"], "test windows differ from the earlier study"
    names = wd.hierarchy.classes["label19"]
    hid = wd.hierarchy.index["label19"][a.attack]
    benign = names.index("Benign")
    st_test = wd.starts["test"]
    y = wd.y["label19"][st_test + wd.T - 1].astype(np.int64)
    base_sc = np.load(_p8.P8_ROOT / "runs" / "final" / name / "base" / "scores.npz")
    half = base_sc["test_half"]
    assert len(half) == len(st_test) and np.array_equal(base_sc["test_y"].astype(np.int64), y), "scores.npz order differs"
    absorber_name = _p8.load_json(_p8.P8_ROOT / "runs" / "final" / name / "base" / "metrics.json")["halves"]["eval"]["absorber"]
    absorber = names.index(absorber_name)
    rng = np.random.default_rng(RNG)
    ev = half == 1
    pick = lambda m, n: np.sort(rng.choice(np.where(m)[0], min(n, int(m.sum())), replace=False))  # noqa: E731
    i_unk = pick(ev & (y == hid), 20000)
    i_abs = pick(ev & (y == absorber), 20000)
    i_ben = pick(ev & (y == benign), 20000)
    i_kn = pick(ev & (y != hid), 60000)
    q_idx = np.concatenate([i_unk, i_abs, i_ben, i_kn])
    tl = wd.labels("train", "label19")
    cap = 200_000 // (len(names) - 1)
    b_idx = np.sort(np.concatenate([rng.choice(np.where(tl == c)[0], min(cap, int((tl == c).sum())), replace=False)
                                    for c in np.unique(tl) if c != hid]))
    r_lab = torch.as_tensor(tl[b_idx].astype(np.int64))
    # C1 (1 Dec 2026): validation Benign windows set the 1% / 5% alert thresholds of every score
    st_val = wd.starts["val"]
    yv = wd.y["label19"][st_val + wd.T - 1].astype(np.int64)
    i_vb = pick(yv == benign, 20000)
    # C2: embeddings for visualization, seed 42 only (1,500 per group, float16)
    save_emb = a.seed == 42
    emb_sel = {g: np.sort(rng.choice(np.arange(lo, hi), min(1500, hi - lo), replace=False))
               for g, (lo, hi) in {"heldout": (0, len(i_unk)), "absorber": (len(i_unk), len(i_unk) + len(i_abs)),
                                   "benign": (len(i_unk) + len(i_abs), len(i_unk) + len(i_abs) + len(i_ben))}.items()}
    log.info(f"windows built in {time.time() - t0:.0f}s | held-out {len(i_unk)} absorber {absorber_name} {len(i_abs)} "
             f"Benign {len(i_ben)} known {len(i_kn)} | bank {len(b_idx)}")
    res = {"run": name, "model": a.model, "attack": a.attack, "seed": a.seed, "absorber": absorber_name,
           "n": {"heldout": len(i_unk), "absorber": len(i_abs), "benign": len(i_ben), "known_uniform": len(i_kn),
                 "bank": len(b_idx)}, "label": "exploratory (post hoc)", "arms": {},
           "script_sha256": _p8.file_sha256(Path(__file__)), "versions": _p8.versions()}
    n1, n2, n3 = len(i_unk), len(i_unk) + len(i_abs), len(i_unk) + len(i_abs) + len(i_ben)
    selfcheck = {}
    prev_json = json.loads(out.read_text(encoding="utf-8")) if (a.save_full_only and out.exists()) else None
    for arm in ARMS:
        t1 = time.time()
        model = build_model(rc["model"]["name"], len(wd.features), wd.hierarchy, rc["model"])
        mp = bdir / "model.pt" if arm == "base" else _p8.P8_ROOT / "runs" / "final" / name / arm / "model.pt"
        model.load_state_dict(torch.load(mp, map_location="cpu", weights_only=True), strict=True)
        model = model.to(device)
        Hq, Eq = embed(model, wd, st_test[q_idx], device)
        Hb, _ = embed(model, wd, wd.starts["train"][b_idx], device)
        sc = np.load(_p8.P8_ROOT / "runs" / "final" / name / arm / "scores.npz")
        de = np.abs(Eq - sc["test_energy"][q_idx].astype(np.float64))
        knn, share = knn_and_share(Hq.to(device), Hb.to(device), r_lab.to(device), 50, absorber)
        mfit = maha_fit(Hb, r_lab.numpy())
        maha = mahalanobis(Hq, fit=mfit)
        Hv, Ev = embed(model, wd, st_val[i_vb], device)
        knn_v, _ = knn_and_share(Hv.to(device), Hb.to(device), r_lab.to(device), 50, absorber)
        maha_v = mahalanobis(Hv, fit=mfit)
        unk_k = np.r_[np.ones(n1), np.zeros(len(i_kn))]
        unk_s = np.r_[np.ones(n1), np.zeros(len(i_abs))]
        sel_k = np.r_[np.arange(n1), np.arange(n3, len(q_idx))]
        sel_s = np.arange(n2)
        r = {"energy_selfcheck_median_absdiff": float(np.median(de)), "energy_selfcheck_p99_absdiff": float(np.percentile(de, 99))}
        for sname, s, sv in (("energy", -Eq, -Ev), ("knn50", knn, knn_v), ("maha", maha, maha_v)):
            r[f"A_pool_{sname}"] = float(roc_auc_score(unk_k, s[sel_k]))
            r[f"A_sib_{sname}"] = float(roc_auc_score(unk_s, s[sel_s]))
            for b in (0.01, 0.05):   # C1: higher score = more unknown; one global threshold from validation Benign
                thr = float(np.quantile(sv, 1 - b))
                r[f"DR_{sname}_b{b}"] = float((s[:n1] > thr).mean())
                r[f"AR_{sname}_b{b}"] = float((s[n2:n3] > thr).mean())
        fulldir.mkdir(parents=True, exist_ok=True)   # save everything (author rule, 2 Dec 2026)
        np.savez_compressed(fulldir / f"{name}_{arm}.npz",
                            H_test=Hq.numpy().astype(np.float16), E_test=Eq.astype(np.float32), knn_test=np.asarray(knn, np.float32),
                            share_test=np.asarray(share, np.float32), maha_test=np.asarray(maha, np.float32),
                            H_val=Hv.numpy().astype(np.float16), E_val=Ev.astype(np.float32), knn_val=np.asarray(knn_v, np.float32),
                            maha_val=np.asarray(maha_v, np.float32), H_bank=Hb.numpy().astype(np.float16),
                            test_window_index=q_idx.astype(np.int64), test_window_start=st_test[q_idx].astype(np.int64), test_y=y[q_idx].astype(np.int8),
                            group_bounds=np.array([n1, n2, n3, len(q_idx)]), val_window_start=st_val[i_vb].astype(np.int64),
                            bank_window_start=wd.starts["train"][b_idx].astype(np.int64), bank_label=tl[b_idx].astype(np.int8),
                            absorber_class=np.array(absorber_name), seed=np.array(a.seed))
        if save_emb:
            (OUT / "emb").mkdir(exist_ok=True)
            Hall = Hq.numpy()
            np.savez_compressed(OUT / "emb" / f"{name}_{arm}.npz", **{g: Hall[ix].astype(np.float16) for g, ix in emb_sel.items()},
                                absorber_class=np.array(absorber_name))   # 'absorber' is already a group name
        Hn = Hq.numpy().astype(np.float64)
        mu_abs = Hb[r_lab == absorber].numpy().mean(0)
        mu_ben = Hb[r_lab == benign].numpy().mean(0)
        d_unk_abs = np.linalg.norm(Hn[:n1] - mu_abs, axis=1).mean()
        d_abs_abs = np.linalg.norm(Hn[n1:n2] - mu_abs, axis=1).mean()
        d_unk_ben = np.linalg.norm(Hn[:n1] - mu_ben, axis=1).mean()
        d_ben_ben = np.linalg.norm(Hn[n2:n3] - mu_ben, axis=1).mean()
        s1 = rng.choice(n1, min(2000, n1), replace=False)
        s2 = n1 + rng.choice(len(i_abs), min(2000, len(i_abs)), replace=False)
        sil = silhouette_score(np.r_[Hn[s1], Hn[s2]], np.r_[np.zeros(len(s1)), np.ones(len(s2))], metric="cosine")
        r.update({"dist_ratio_heldout_to_absorber": float(d_unk_abs / d_abs_abs),
                  "dist_ratio_heldout_to_benign": float(d_unk_ben / d_ben_ben),
                  "nn50_share_absorber_heldout": float(share[:n1].mean()),
                  "nn50_share_absorber_absorberwindows": float(share[n1:n2].mean()),
                  "silhouette_heldout_vs_absorber": float(sil), "seconds": round(time.time() - t1, 1)})
        res["arms"][arm] = r
        if prev_json is not None:   # re-extraction of a finished unit: compare with the stored aggregates
            selfcheck[arm] = {k: abs(r[k] - prev_json["arms"][arm][k]) for k in ("A_pool_energy", "A_pool_knn50", "A_pool_maha", "A_sib_energy", "A_sib_knn50")}
        log.info(f"[{arm}] pool energy {r['A_pool_energy']:.3f} knn {r['A_pool_knn50']:.3f} maha {r['A_pool_maha']:.3f} | "
                 f"sib energy {r['A_sib_energy']:.3f} knn {r['A_sib_knn50']:.3f} | nn-share {r['nn50_share_absorber_heldout']:.3f} "
                 f"| sil {sil:.3f} | selfcheck median |dE| {r['energy_selfcheck_median_absdiff']:.2e} | {r['seconds']}s")
        del model, Hq, Hb, Hv
        torch.cuda.empty_cache()
    if prev_json is not None:   # never overwrite a finished result: write the self-check instead
        (fulldir / f"{name}_selfcheck.json").write_text(json.dumps(selfcheck, indent=1), encoding="utf-8")
        log.info(f"arrays written to {fulldir}; self-check max |diff| = {max(max(v.values()) for v in selfcheck.values()):.2e}")
        return
    tmp = out.with_suffix(".tmp")
    tmp.write_text(json.dumps(res, indent=1), encoding="utf-8")
    tmp.replace(out)
    log.info(f"written {out}")


def summarize():
    import pandas as pd
    from scipy.stats import spearmanr
    rows = []
    for f in sorted(glob.glob(str(OUT / "*.json"))):
        d = json.load(open(f, encoding="utf-8"))
        for arm, r in d["arms"].items():
            rows.append({"model": d["model"], "attack": d["attack"], "seed": d["seed"], "absorber": d["absorber"], "arm": arm, **r})
    df = pd.DataFrame(rows)
    df.round(5).to_csv(OUT / "per_run_per_arm.csv", index=False)
    keys = [c for c in df.columns if c.startswith(("A_", "dist_", "nn50_", "silhouette", "DR_", "AR_"))]
    df.groupby(["model", "attack", "arm"])[keys].mean().round(4).to_csv(OUT / "mean_over_seeds.csv")
    w = df.pivot_table(index=["model", "attack", "seed"], columns="arm", values="nn50_share_absorber_heldout")
    diffs = []
    for arm in ["N", "G", "P", "F2"]:
        for k in ["A_sib_knn50", "A_pool_knn50", "A_pool_maha", "nn50_share_absorber_heldout", "silhouette_heldout_vs_absorber"]:
            p = df.pivot_table(index=["model", "attack", "seed"], columns="arm", values=k)
            dd = (p[arm] - p["base"]).groupby(level=["model", "attack"]).mean()
            for (m, at), v in dd.items():
                diffs.append({"model": m, "attack": at, "arm": arm, "metric": k, "mean_change_vs_base": round(float(v), 4)})
    pd.DataFrame(diffs).to_csv(OUT / "change_vs_base.csv", index=False)
    print("units:", df[["model", "attack", "seed"]].drop_duplicates().shape[0], "| max energy self-check median |dE|:",
          float(df.energy_selfcheck_median_absdiff.max()))
    print(df.groupby(["model", "attack", "arm"])[["A_pool_energy", "A_pool_knn50", "A_pool_maha", "A_sib_energy",
                                                  "A_sib_knn50", "nn50_share_absorber_heldout"]].mean().round(3).to_string())


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--model")
    ap.add_argument("--attack")
    ap.add_argument("--seed", type=int)
    ap.add_argument("--execute", action="store_true")
    ap.add_argument("--summarize", action="store_true")
    ap.add_argument("--full-dir", default=None, help="folder for the full arrays (default: <B1B2>/full)")
    ap.add_argument("--save-full-only", action="store_true", help="rerun a finished unit only to save its arrays; the stored JSON is not overwritten")
    a = ap.parse_args()
    summarize() if a.summarize else run(a)
