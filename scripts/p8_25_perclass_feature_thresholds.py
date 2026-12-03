"""p8_25 Per-class thresholds for the FEATURE-SPACE scores (saved-artifact analysis on the archive, CPU only, 2 Dec 2026). EXPLORATORY.
Needs the lane-9 validation pass (P8_full_arrays\\valall\\<run>_<arm>.npz: validation windows of all classes with kNN-50, Mahalanobis and energy scores) and the Tier B archive (test scores).
Design (written before running): for each score s in {energy (u = -E), kNN-50, Mahalanobis}, unfamiliarity u(x), per-class threshold t_c at level q = min(1, ceil((n_c + 1)(1 - beta)) / n_c) of the
unfamiliarity of the validation windows of TRUE class c (known classes only; classes with fewer than 30 validation windows use the global threshold of all known validation windows); a test window
predicted as class c' raises an alert if u(x) > t_c'. beta in {1%, 5%}. Reference: one global threshold from the Benign validation windows (the official budget). Predicted classes of the archived test windows
are read from runs/final/<run>/<arm>/scores.npz (test_pred at the archived window indices). Metrics on the evaluation-half sample: detection rate of the held-out attack, alert rate on Benign test windows,
alert rate on all known test windows; seed-mean per attack and group (floods / other three). No verdicts.
  python -I scripts\\p8_25_perclass_feature_thresholds.py          (runs only if all 250 valall cells exist)
Output: results/saved_artifact_analyses_20261201/POSTHOC2/E9_perclass_feature/{per_cell.csv, summary.csv}"""
import sys, time
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _p8  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
ARCH = Path(r"P8_full_arrays")
CFG = _p8.load_config()
P8 = _p8.P8_ROOT
OUT = P8 / "results" / "saved_artifact_analyses_20261201" / "POSTHOC2" / "E9_perclass_feature"
NAMES = _p8.load_json(CFG["_bases"] / _p8.run_name("trace_moe", "ARP_Spoofing", 42, CFG["T"]) / "metrics.json")["hierarchy"]["classes"]["label19"]
BEN = NAMES.index("Benign")
MODELS = ["trace_moe", "transformer"]
ATT = ["TCP_IP-DoS-UDP", "MQTT-DDoS-Publish_Flood", "ARP_Spoofing", "Recon-VulScan", "MQTT-Malformed_Data"]
FLOODS = ["TCP_IP-DoS-UDP", "MQTT-DDoS-Publish_Flood"]
ARMS = ["base", "N", "G", "P", "F2"]
SEEDS = [42, 43, 44, 45, 46]
MIN_N, BUDGETS = 30, (0.01, 0.05)


def cthr(cal, beta):
    n = len(cal)
    return float(np.quantile(cal, min(1.0, np.ceil((n + 1) * (1 - beta)) / n), method="higher"))


def one(m, a, s, arm):
    name = _p8.run_name(m, a, s, CFG["T"])
    t = np.load(ARCH / f"{name}_{arm}.npz", allow_pickle=True)
    v = np.load(ARCH / "valall" / f"{name}_{arm}.npz", allow_pickle=True)
    pred = np.load(P8 / "runs" / "final" / name / arm / "scores.npz")["test_pred"][t["test_window_index"]].astype(int)
    n1, n2, n3, nq = [int(x) for x in t["group_bounds"]]
    y = t["test_y"].astype(int); hid = NAMES.index(a)
    unk, tb, kn = np.arange(nq) < n1, y == BEN, y != hid
    vy = v["val_y"].astype(int); vk = vy != hid
    sc = {"energy": (-t["E_test"].astype(np.float64), -v["E_val_all"].astype(np.float64)),
          "knn50": (t["knn_test"].astype(np.float64), v["knn_val_all"].astype(np.float64)),
          "maha": (t["maha_test"].astype(np.float64), v["maha_val_all"].astype(np.float64))}
    rows = []
    for sname, (ut, uv) in sc.items():
        for b in BUDGETS:
            tg = cthr(uv[vk], b)
            tc = np.array([cthr(uv[(vy == c) & vk], b) if ((vy == c) & vk).sum() >= MIN_N else tg for c in range(len(NAMES))])
            rules = {"global_benign": ut > np.quantile(uv[vy == BEN], 1 - b), "perclass_true": ut > tc[pred]}
            for rn, al in rules.items():
                rows.append({"model": m, "attack": a, "seed": s, "arm": arm, "score": sname, "budget": b, "rule": rn,
                             "DR": float(al[unk].mean()), "AR_benign": float(al[tb].mean()), "AR_known": float(al[kn].mean())})
    return rows


def main():
    miss = [f"{m}/{a}/{s}/{arm}" for m in MODELS for a in ATT for s in SEEDS for arm in ARMS
            if not (ARCH / "valall" / f"{_p8.run_name(m, a, s, CFG['T'])}_{arm}.npz").exists()]
    if miss:
        raise SystemExit(f"STOP: {len(miss)} valall cells missing (uniform design; lane 9 must be complete), e.g. {miss[:2]}")
    OUT.mkdir(parents=True, exist_ok=True)
    rows, t0 = [], time.time()
    for m in MODELS:
        for a in ATT:
            for s in SEEDS:
                for arm in ARMS:
                    rows += one(m, a, s, arm)
            print(m, a, f"{time.time() - t0:.0f}s", flush=True)
    d = pd.DataFrame(rows); d["group"] = np.where(d.attack.isin(FLOODS), "floods", "other")
    d.to_csv(OUT / "per_cell.csv", index=False)
    g = d.groupby(["model", "score", "budget", "rule", "group"])[["DR", "AR_benign", "AR_known"]].mean().round(4)
    g.to_csv(OUT / "summary.csv"); print(g.to_string())


main()
