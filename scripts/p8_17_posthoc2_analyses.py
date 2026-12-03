"""p8_17 Further post hoc analyses (2 Dec 2026).
CPU only, read-only on runs/ (scores.npz). No training, no inference, no change to the protocol, hypotheses or verdicts. EXPLORATORY.

  E2  within-capture recalibration. Official thresholds come from validation Benign windows (the end of the training captures) and are exceeded early in
      the test captures (Table S9). Here the threshold is instead set at the same budget on the BENIGN windows of the FIRST half (in time) of each test file
      (trusted recent Benign traffic of the same capture) and applied to the SECOND half (the evaluation half): Benign alert rate (AR) and detection rate (DR)
      of the held-out attack, raw and per-class normalized scores (normalization statistics stay those of the validation windows), 1% and 5% budgets,
      all 250 fine-tuned runs. The first half is used only for calibration, so nothing about the evaluation half is tuned.
  (E1, seed ensembling, is NOT possible from saved artifacts: the test windows differ between seeds, class counts differ, and scores.npz stores no window
   identifiers; see results/.../POSTHOC2/E1_NOT_FEASIBLE.md.)
Output: results/saved_artifact_analyses_20261201/POSTHOC2/E2/  (per_run.csv, summary.csv, provenance.json).    python -I scripts\\p8_17_posthoc2_analyses.py
"""
import sys, time
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _p8  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
P8 = _p8.P8_ROOT
CFG = _p8.load_config()
OUT = P8 / "results" / "saved_artifact_analyses_20261201" / "POSTHOC2" / "E2"
OUT.mkdir(parents=True, exist_ok=True)
MODELS = ["trace_moe", "transformer"]
ATTACKS = ["TCP_IP-DoS-UDP", "MQTT-DDoS-Publish_Flood", "ARP_Spoofing", "Recon-VulScan", "MQTT-Malformed_Data"]
FLOODS = ["TCP_IP-DoS-UDP", "MQTT-DDoS-Publish_Flood"]
ARMS = ["base", "N", "G", "P", "F2"]
SEEDS = [42, 43, 44, 45, 46]
MIN_N = int(CFG["stage2"]["min_val_per_class"])
NAMES = _p8.load_json(CFG["_bases"] / _p8.run_name("trace_moe", "ARP_Spoofing", 42, CFG["T"]) / "metrics.json")["hierarchy"]["classes"]["label19"]
BEN = NAMES.index("Benign")


def run_one(m, a, s, arm):
    z = np.load(P8 / "runs" / "final" / _p8.run_name(m, a, s, CFG["T"]) / arm / "scores.npz")
    te, tp, ty, th = z["test_energy"].astype(np.float64), z["test_pred"].astype(int), z["test_y"], z["test_half"]
    ve, vp, vy = z["val_energy"].astype(np.float64), z["val_pred"].astype(int), z["val_y"]
    st = _p8.class_stats(ve, vp, len(NAMES), MIN_N)
    zt, _ = _p8.normalised_scores(z["test_energy"], tp, st)
    zv, _ = _p8.normalised_scores(z["val_energy"], vp, st)
    hid = NAMES.index(a)
    tb, unk, ev, first = ty == BEN, ty == hid, th == 1, th == 0
    vb = vy == BEN
    rows = []
    for b in (0.01, 0.05):
        for sname, tst, vst in (("raw", -te, -ve), ("z", zt, zv)):
            thr_val = float(np.quantile(vst[vb], 1 - b))
            thr_rec = float(np.quantile(tst[tb & first], 1 - b))     # Benign windows of the first half of the test files
            for tname, thr in (("validation", thr_val), ("first-half Benign", thr_rec)):
                rows.append({"model": m, "attack": a, "seed": s, "arm": arm, "score": sname, "budget": b, "threshold_from": tname,
                             "AR_second_half": float((tst[tb & ev] > thr).mean()), "DR_second_half": float((tst[unk & ev] > thr).mean())})
    return rows


def main():
    t0, rows = time.time(), []
    for m in MODELS:
        for a in ATTACKS:
            for s in SEEDS:
                for arm in ARMS:
                    rows += run_one(m, a, s, arm)
        print(f"{m} done {time.time() - t0:.0f}s", flush=True)
    d = pd.DataFrame(rows)
    d["group"] = np.where(d.attack.isin(FLOODS), "floods", "other")
    d.to_csv(OUT / "per_run.csv", index=False)
    g = (d.groupby(["model", "score", "budget", "threshold_from"])
          .agg(AR_mean=("AR_second_half", "mean"), AR_max=("AR_second_half", "max"), n=("AR_second_half", "size")).reset_index())
    dr = d.groupby(["model", "score", "budget", "threshold_from", "group"]).DR_second_half.mean().unstack("group").reset_index()
    g = g.merge(dr, on=["model", "score", "budget", "threshold_from"])
    g["AR_abs_dev_from_budget"] = (d.assign(dev=(d.AR_second_half - d.budget).abs()).groupby(["model", "score", "budget", "threshold_from"]).dev.mean().values)
    g.round(5).to_csv(OUT / "summary.csv", index=False)
    _p8.save_json({"item": "E2", "label": "exploratory (deployment)", "inputs": ["runs/final/*/<arm>/scores.npz"], "script": str(Path(__file__)),
                   "script_sha256": _p8.file_sha256(Path(__file__)), "time": time.strftime("%Y-%m-%dT%H:%M:%S"), "versions": _p8.versions()},
                  OUT / "provenance.json")
    print(g.round(4).to_string())


main()
