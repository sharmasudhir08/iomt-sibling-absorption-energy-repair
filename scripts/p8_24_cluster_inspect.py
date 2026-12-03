"""p8_24 Reject -> cluster -> inspect on the archive (saved-artifact analysis, CPU only, 2 Dec 2026). EXPLORATORY.
Question (open-set pipelines of the DOC++ type): when the held-out attack is absorbed and only partly flagged, do the ALERTED windows form clusters in the
embedding space that an operator could inspect? Per archive cell (model, attack, seed, arm): alerted windows = windows of the sampled evaluation set whose unfamiliarity score exceeds
the threshold at the 5% Benign budget from the archived validation Benign windows (scores: energy, kNN-50, Mahalanobis; one global threshold). The alerted embeddings (L2-normalized)
are clustered with k-means (k = 10, fixed seed 42). Metrics: number of alerts, share of the alerts that are held-out windows (precision), recall of the held-out windows, the share
of the held-out ALERTS that fall into clusters in which held-out windows are the majority ("inspectable"), and the number of clusters an operator must open (clusters ranked by their
held-out count) to see 80% of the held-out alerts. Seed-mean per attack. Writes results/saved_artifact_analyses_20261201/POSTHOC2/E8_cluster/.   python -I scripts\\p8_24_cluster_inspect.py"""
import sys, time
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _p8  # noqa: E402
from sklearn.cluster import KMeans

sys.stdout.reconfigure(encoding="utf-8")
ARCH = Path(r"P8_full_arrays")
CFG = _p8.load_config()
OUT = _p8.P8_ROOT / "results" / "saved_artifact_analyses_20261201" / "POSTHOC2" / "E8_cluster"
MODELS = ["trace_moe", "transformer"]
ATT = ["TCP_IP-DoS-UDP", "MQTT-DDoS-Publish_Flood", "ARP_Spoofing", "Recon-VulScan", "MQTT-Malformed_Data"]
ARMS = ["base", "N", "G", "P", "F2"]
SEEDS = [42, 43, 44, 45, 46]
BUDGET, KC = 0.05, 10


def one(m, a, s, arm):
    z = np.load(ARCH / f"{_p8.run_name(m, a, s, CFG['T'])}_{arm}.npz", allow_pickle=True)
    n1, n2, n3, nq = [int(x) for x in z["group_bounds"]]
    H = z["H_test"].astype(np.float32); H /= np.maximum(np.linalg.norm(H, axis=1, keepdims=True), 1e-12)
    held = np.zeros(nq, bool); held[:n1] = True
    rows = []
    for sname, st, sv in (("energy", -z["E_test"].astype(np.float64), -z["E_val"].astype(np.float64)),
                          ("knn50", z["knn_test"].astype(np.float64), z["knn_val"].astype(np.float64)),
                          ("maha", z["maha_test"].astype(np.float64), z["maha_val"].astype(np.float64))):
        thr = np.quantile(sv, 1 - BUDGET)
        al = st > thr
        na, nh = int(al.sum()), int((al & held).sum())
        r = {"model": m, "attack": a, "seed": s, "arm": arm, "score": sname, "n_alerts": na, "n_heldout_alerts": nh,
             "recall": nh / n1, "precision": nh / na if na else np.nan}
        if nh >= 20 and na >= KC:
            lab = KMeans(KC, n_init=3, random_state=42).fit_predict(H[al])
            hh = held[al]
            cnt_h = np.array([(hh & (lab == c)).sum() for c in range(KC)]); cnt_a = np.array([(lab == c).sum() for c in range(KC)])
            maj = cnt_h * 2 > cnt_a
            r["inspectable_share"] = float(cnt_h[maj].sum() / nh)
            order = np.argsort(-cnt_h); cum = np.cumsum(cnt_h[order]) / nh
            r["clusters_for_80pct"] = int(np.searchsorted(cum, 0.8) + 1)
            r["best_cluster_purity"] = float(np.max(cnt_h / np.maximum(cnt_a, 1)))
        rows.append(r)
    return rows


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows, t0 = [], time.time()
    for m in MODELS:
        for a in ATT:
            for s in SEEDS:
                for arm in ARMS:
                    rows += one(m, a, s, arm)
            print(m, a, f"{time.time() - t0:.0f}s", flush=True)
    d = pd.DataFrame(rows); d.to_csv(OUT / "per_cell.csv", index=False)
    g = d.groupby(["model", "attack", "score"])[["n_alerts", "recall", "precision", "inspectable_share", "clusters_for_80pct", "best_cluster_purity"]].mean().round(3)
    g.to_csv(OUT / "summary.csv"); print(g.to_string())


main()
