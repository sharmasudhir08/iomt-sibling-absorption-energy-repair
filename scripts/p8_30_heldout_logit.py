"""p8_30 Diagnostic (3 Dec 2026), CPU only, saved artifacts only. EXPLORATORY, post hoc.
The 19-way heads keep an output for the held-out class, which has no training windows. Question: how much does that output
enter the energy score and the results of the main arms?
For every cell of the saved archive (2 models x 5 attacks x 5 seeds x arms base, N, G, P, F2 = 250): logits are rebuilt as
H @ W' + b from the saved embeddings and the saved head weights; energy is computed over all 19 outputs (E19, as in the
runs; checked against the saved energy) and over the 18 trained outputs (E18). Samples are the Tier B samples of the
evaluation half (held-out; absorber; Benign; uniform known), so numbers are not the full-half numbers of the paper.
Alert thresholds: 1% of the Benign validation windows of the archive.
Output (new folder, nothing overwritten): results/saved_artifact_analyses_20261201/HELDOUT_LOGIT_20261203/
  python -I scripts\\p8_30_heldout_logit.py"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _p8  # noqa: E402

import torch  # noqa: E402
from scipy.special import logsumexp  # noqa: E402
from sklearn.metrics import roc_auc_score  # noqa: E402

ARCH = Path(r"P8_full_arrays")
OUT = _p8.P8_ROOT / "results" / "saved_artifact_analyses_20261201" / "HELDOUT_LOGIT_20261203"
MODELS = ["trace_moe", "transformer"]
ATT = ["TCP_IP-DoS-UDP", "MQTT-DDoS-Publish_Flood", "ARP_Spoofing", "Recon-VulScan", "MQTT-Malformed_Data"]
ARMS = ["base", "N", "G", "P", "F2"]


def main():
    if (OUT / "per_cell.csv").exists():
        raise SystemExit(f"{OUT} already has results; nothing overwritten")
    cfg = _p8.load_config()
    bs = cfg["bootstrap"]
    rows = []
    for m in MODELS:
        for a in ATT:
            for s in range(42, 47):
                name = _p8.run_name(m, a, s, cfg["T"])
                for arm in ARMS:
                    z = np.load(ARCH / f"{name}_{arm}.npz")
                    mp = (cfg["_bases"] / name / "model.pt") if arm == "base" else (_p8.P8_ROOT / "runs" / "final" / name / arm / "model.pt")
                    sd = torch.load(mp, map_location="cpu", weights_only=True)
                    W = sd["heads.heads.label19.weight"].numpy().astype(np.float64)
                    b = sd["heads.heads.label19.bias"].numpy().astype(np.float64)
                    n1, n2, n3, nq = [int(x) for x in z["group_bounds"]]
                    y = z["test_y"].astype(int)
                    hid = int(y[0])
                    assert (y[:n1] == hid).all() and not (y[n3:] == hid).any()
                    L = z["H_test"].astype(np.float64) @ W.T + b
                    Lv = z["H_val"].astype(np.float64) @ W.T + b
                    r = {"model": m, "attack": a, "seed": s, "arm": arm, "held_out_index": hid,
                         "recompute_median_absdiff": float(np.median(np.abs(logsumexp(L, 1) - z["E_test"])))}
                    known = L[n3:]
                    r["known_argmax_heldout"] = float((known.argmax(1) == hid).mean())
                    r["known_share_heldout"] = float(np.exp(known[:, hid] - logsumexp(known, 1)).mean())
                    r["heldout_share_heldout"] = float(np.exp(L[:n1, hid] - logsumexp(L[:n1], 1)).mean())
                    for tag, l, lv in (("E19", L, Lv), ("E18", np.delete(L, hid, 1), np.delete(Lv, hid, 1))):
                        sc = -logsumexp(l, 1)
                        r[f"A_pool_{tag}"] = float(roc_auc_score(np.r_[np.ones(n1), np.zeros(nq - n3)], np.r_[sc[:n1], sc[n3:]]))
                        r[f"A_abs_{tag}"] = float(roc_auc_score(np.r_[np.ones(n1), np.zeros(n2 - n1)], sc[:n2]))
                        thr = float(np.quantile(-logsumexp(lv, 1), 0.99))
                        r[f"DR_{tag}"] = float((sc[:n1] > thr).mean())
                        r[f"AR_{tag}"] = float((sc[n2:n3] > thr).mean())
                    rows.append(r)
        print(f"{m}: done", flush=True)
    d = pd.DataFrame(rows)
    OUT.mkdir(parents=True, exist_ok=True)
    d.to_csv(OUT / "per_cell.csv", index=False)
    cols = ["known_argmax_heldout", "known_share_heldout", "heldout_share_heldout", "A_pool_E19", "A_pool_E18", "A_abs_E19", "A_abs_E18",
            "DR_E19", "DR_E18", "AR_E19", "AR_E18"]
    mean = d.groupby(["model", "arm"])[cols].mean()
    mean.to_csv(OUT / "mean_by_arm.csv")
    out = []
    for m in MODELS:
        for x, y in (("N", "base"), ("G", "base"), ("G", "N"), ("P", "N"), ("F2", "G"), ("F2", "N")):
            for met in ("A_pool", "A_abs", "DR"):
                for tag in ("E19", "E18"):
                    p = d[(d.model == m)].pivot_table(index=["seed", "attack"], columns="arm", values=f"{met}_{tag}")
                    v = (p[x] - p[y]).groupby("seed").mean()
                    mu, lo, hi = _p8.bootstrap_seed_mean(v.to_numpy(), bs["n"], bs["rng_seed"], bs["ci"])
                    out.append({"model": m, "contrast": f"{x} - {y}", "metric": met, "energy": tag, "mean": mu, "lo": lo, "hi": hi,
                                "seeds_positive": int((v > 0).sum())})
    c = pd.DataFrame(out)
    c.to_csv(OUT / "contrasts.csv", index=False)
    pd.set_option("display.width", 250)
    print("max recompute difference (median per cell):", d.recompute_median_absdiff.max())
    print(mean.round(4).to_string())
    w = c.pivot_table(index=["model", "contrast", "metric"], columns="energy", values=["mean", "lo", "hi"])
    print(w.round(4).to_string())
    flip = []
    for k, g in c.groupby(["model", "contrast", "metric"]):
        g = g.set_index("energy")
        cls = {t: (1 if g.lo[t] > 0 else -1 if g.hi[t] < 0 else 0) for t in ("E19", "E18")}
        if cls["E19"] != cls["E18"]:
            flip.append((k, cls["E19"], cls["E18"]))
    print("contrasts whose interval changes side of zero:", flip if flip else "none")


main()
