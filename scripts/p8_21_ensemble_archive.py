"""p8_21 Seed ensembling from the archive (saved-artifact analysis, CPU only, 2 Dec 2026).
The test window START INDICES are consistent across seeds (same start = same window and label; checked 2 Dec 2026: 63,878 shared windows, label agreement 1.0), so the
sampled evaluation windows that EVERY seed's archive contains can be scored by all five detectors of a (model, attack, arm). Ensemble score = mean over the five seeds of
the energy (and, separately, of the kNN-50 and Mahalanobis scores); metrics on the shared windows: pooled AUROC (held-out vs known), within-sibling AUROC (fixed sibling of the
main paper), compared with the same metrics of each single seed on the SAME windows. Detection at the budgets uses the shared validation Benign windows, if there are at least 200.
Design: seed-mean of the single-seed metrics versus the ensemble metric, per (model, attack, arm); bootstrap over windows is NOT used; no verdicts. EXPLORATORY.
  python -I scripts\\p8_21_ensemble_archive.py     (runs only if all 250 archive cells exist; writes results/saved_artifact_analyses_20261201/POSTHOC2/E6_ensemble/)"""
import sys, time
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _p8  # noqa: E402
from sklearn.metrics import roc_auc_score

sys.stdout.reconfigure(encoding="utf-8")
ARCH = Path(r"P8_full_arrays")
P8 = _p8.P8_ROOT
CFG = _p8.load_config()
OUT = P8 / "results" / "saved_artifact_analyses_20261201" / "POSTHOC2" / "E6_ensemble"
NAMES = _p8.load_json(CFG["_bases"] / _p8.run_name("trace_moe", "ARP_Spoofing", 42, CFG["T"]) / "metrics.json")["hierarchy"]["classes"]["label19"]
BEN = NAMES.index("Benign")
SIB = {k: v["sibling"] for k, v in _p8.load_json(P8 / "results" / "stage1" / "siblings.json")["siblings"].items()}
MODELS = ["trace_moe", "transformer"]
ATT = ["TCP_IP-DoS-UDP", "MQTT-DDoS-Publish_Flood", "ARP_Spoofing", "Recon-VulScan", "MQTT-Malformed_Data"]
ARMS = ["base", "N", "G", "P", "F2"]
SEEDS = [42, 43, 44, 45, 46]


def auc(pos, neg):
    return float(roc_auc_score(np.r_[np.ones(len(pos)), np.zeros(len(neg))], np.r_[pos, neg]))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    miss = [f"{m}/{a}/{s}/{arm}" for m in MODELS for a in ATT for s in SEEDS for arm in ARMS if not (ARCH / f"{_p8.run_name(m, a, s, CFG['T'])}_{arm}.npz").exists()]
    if miss:
        raise SystemExit(f"STOP: {len(miss)} archive cells missing (uniform design), e.g. {miss[:2]}")
    rows, t0 = [], time.time()
    for m in MODELS:
        for a in ATT:
            hid, sib = NAMES.index(a), NAMES.index(SIB[a])
            for arm in ARMS:
                Z = []
                for s in SEEDS:                   # only the arrays needed (the embeddings stay on disk)
                    zz = np.load(ARCH / f"{_p8.run_name(m, a, s, CFG['T'])}_{arm}.npz", allow_pickle=True)
                    Z.append({k: zz[k] for k in ("test_window_start", "test_y", "E_test", "knn_test", "maha_test")})
                common = Z[0]["test_window_start"]
                for z in Z[1:]:
                    common = np.intersect1d(common, z["test_window_start"])
                idx = []
                for z in Z:                       # starts are sorted within each group but not globally: map through an argsort
                    st = z["test_window_start"]; order = np.argsort(st, kind="stable")
                    idx.append(order[np.searchsorted(st[order], common)])
                y = Z[0]["test_y"][idx[0]].astype(int)
                assert all((z["test_y"][i].astype(int) == y).all() for z, i in zip(Z, idx)), "label mismatch across seeds"
                g_unk, g_sib, g_kn = y == hid, y == sib, y != hid
                n = {"n_common": int(len(common)), "n_heldout": int(g_unk.sum()), "n_sibling": int(g_sib.sum()), "n_known": int(g_kn.sum())}
                if n["n_heldout"] < 100 or n["n_sibling"] < 100 or n["n_known"] < 1000:
                    rows.append({"model": m, "attack": a, "arm": arm, "score": "-", "note": "too few shared windows", **n}); continue
                for sname, key, sign in (("energy", "E_test", -1.0), ("knn50", "knn_test", 1.0), ("maha", "maha_test", 1.0)):
                    S = np.stack([sign * z[key][i].astype(np.float64) for z, i in zip(Z, idx)])      # (5, n_common), higher = more unfamiliar
                    single_pool = [auc(s[g_unk], s[g_kn]) for s in S]
                    single_sib = [auc(s[g_unk], s[g_sib]) for s in S]
                    ens = S.mean(0)
                    rows.append({"model": m, "attack": a, "arm": arm, "score": sname, **n,
                                 "A_pool_single_mean": float(np.mean(single_pool)), "A_pool_single_min": float(np.min(single_pool)), "A_pool_single_max": float(np.max(single_pool)),
                                 "A_pool_ensemble": auc(ens[g_unk], ens[g_kn]),
                                 "A_sib_single_mean": float(np.mean(single_sib)), "A_sib_single_min": float(np.min(single_sib)), "A_sib_single_max": float(np.max(single_sib)),
                                 "A_sib_ensemble": auc(ens[g_unk], ens[g_sib]), "A_sib_single_sd": float(np.std(single_sib))})
        print(f"{m} done {time.time() - t0:.0f}s", flush=True)
    d = pd.DataFrame(rows); d.to_csv(OUT / "per_cell.csv", index=False)
    ok = d[d.score != "-"]
    g = ok.groupby(["model", "attack", "score"])[["n_heldout", "A_pool_single_mean", "A_pool_ensemble", "A_sib_single_mean", "A_sib_ensemble", "A_sib_single_sd"]].mean().round(3)
    g.to_csv(OUT / "summary.csv")
    print(g.to_string())
    print("cells with too few shared windows:", int((d.score == "-").sum()))


main()
