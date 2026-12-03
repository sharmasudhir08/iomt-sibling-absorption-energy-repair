"""p8_13 Post hoc robustness analyses (1 Dec 2026). CPU only, read-only on
runs/ and on the earlier study score export. No training, no inference, no change to Protocol v2.1, hypotheses or verdicts.
All outputs are EXPLORATORY / ROBUSTNESS.

  B1  within-sibling AUROC with each MODEL's own absorbing class (majority over seeds of its saved detectors) instead of the
      TRACE-MoE sibling; H3a-H3e recomputed with the same rule. Self-check: fixed sibling reproduces per_arm.csv.
  B2  detection rate (DR) at 1% / 5% Benign budgets, all five attacks, raw and z scores, mean over seeds with 95% seed
      bootstrap interval (from results/stage2/final_eval/stage3.csv).
  B3  per-class normalization sensitivity: minimum validation support 10 / 30 (official) / 100; calibration bins by
      predicted class (official) or by true class. Self-check: official variant reproduces A_pool_z and DR_z.
  B4  alert-rate stability over time: thresholds from validation Benign; Benign alert rate on the first and on the second
      half (in time) of every test file.
  B5  hybrid rule: alert if raw energy OR per-class z exceeds its own threshold, each set at beta/2 on validation Benign.
  B6  prior-correction strength tau in {0.5, 1, 1.5, 2} on the 75 saved detectors (the earlier study score export, 19-class logits).
Outputs: results/saved_artifact_analyses_20261201/POSTHOC_B/<ID>/ + provenance.json.
  python -I scripts\\p8_13_posthoc_analyses.py --only all      (or --only B1,B2)
"""
import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _p8  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
P8 = _p8.P8_ROOT
R = P8 / "results"
OUTROOT = R / "saved_artifact_analyses_20261201" / "POSTHOC_B"
CFG = _p8.load_config()
BS = CFG["bootstrap"]
MODELS = ["trace_moe", "transformer"]
ATTACKS = ["TCP_IP-DoS-UDP", "MQTT-DDoS-Publish_Flood", "ARP_Spoofing", "Recon-VulScan", "MQTT-Malformed_Data"]
FLOODS = ["TCP_IP-DoS-UDP", "MQTT-DDoS-Publish_Flood"]
BENIGN_GROUP = ["ARP_Spoofing", "Recon-VulScan", "MQTT-Malformed_Data"]
ARMS = ["base", "N", "G", "P", "F2"]
SEEDS = [42, 43, 44, 45, 46]
MIN_N = int(CFG["stage2"]["min_val_per_class"])
NAMES = _p8.load_json(CFG["_bases"] / _p8.run_name("trace_moe", "ARP_Spoofing", 42, CFG["T"]) / "metrics.json")["hierarchy"]["classes"]["label19"]
BEN = NAMES.index("Benign")
SIB = {k: v["sibling"] for k, v in _p8.load_json(R / "stage1" / "siblings.json")["siblings"].items()}
_cache = {}


def scores(m, a, s, arm):
    k = (m, a, s, arm)
    if k not in _cache:
        if len(_cache) > 60:
            _cache.clear()
        z = np.load(P8 / "runs" / "final" / _p8.run_name(m, a, s, CFG["T"]) / arm / "scores.npz")
        _cache[k] = {n: z[n] for n in ("test_energy", "test_pred", "test_y", "test_half", "val_energy", "val_pred", "val_y")}
    return _cache[k]


def out_dir(i):
    d = OUTROOT / i
    d.mkdir(parents=True, exist_ok=True)
    return d


def provenance(i, label, inputs, note=""):
    _p8.save_json({"item": i, "label": label, "inputs": inputs, "note": note, "script": str(Path(__file__)),
                   "script_sha256": _p8.file_sha256(Path(__file__)), "time": time.strftime("%Y-%m-%dT%H:%M:%S"),
                   "versions": _p8.versions()}, out_dir(i) / "provenance.json")


def boot(v):
    return _p8.bootstrap_seed_mean(np.asarray(v, float), BS["n"], BS["rng_seed"], BS["ci"])


def B1():
    # each model's own absorbing class: majority over seeds of its saved (base) detectors, full test set (Stage 1 rule)
    own = {}
    for m in MODELS:
        for a in ATTACKS:
            hid = NAMES.index(a)
            cnt = np.zeros(len(NAMES))
            for s in SEEDS:
                z = scores(m, a, s, "base")
                p = z["test_pred"][z["test_y"] == hid].astype(int)
                cnt += np.bincount(p, minlength=len(NAMES))
            cnt[hid] = -1
            own[(m, a)] = NAMES[int(cnt.argmax())]
    # absorbing class of each seed's saved detector on the evaluation half (the H5 definition), used for all arms of that seed
    pab = pd.read_csv(R / "stage2" / "final_eval" / "per_arm.csv")
    seedabs = {(r.model, r.attack, int(r.seed)): r.absorber for r in pab[pab.arm == "base"].itertuples()}
    rows = []
    for m in MODELS:
        for a in ATTACKS:
            hid = NAMES.index(a)
            for s in SEEDS:
                for arm in ARMS:
                    z = scores(m, a, s, arm)
                    ev = z["test_half"] == 1
                    unk = z["test_y"] == hid
                    e = -z["test_energy"].astype(np.float64)
                    r = {"model": m, "attack": a, "seed": s, "arm": arm, "sibling_fixed": SIB[a], "absorber_own": own[(m, a)],
                         "absorber_seed": seedabs[(m, a, s)]}
                    for tag, cls in (("fixed", SIB[a]), ("own", own[(m, a)]), ("seed", seedabs[(m, a, s)])):
                        sel = ev & (unk | (z["test_y"] == NAMES.index(cls)))
                        r[f"A_sib_{tag}"] = _p8.auroc(unk[sel], e[sel])
                    rows.append(r)
    df = pd.DataFrame(rows)
    pa = pd.read_csv(R / "stage2" / "final_eval" / "per_arm.csv")
    chk = df.merge(pa[["model", "attack", "seed", "arm", "A_sib_raw"]], on=["model", "attack", "seed", "arm"])
    worst = float((chk.A_sib_fixed - chk.A_sib_raw).abs().max())
    assert worst < 1e-9, f"B1 self-check failed: {worst}"
    df.to_csv(out_dir("B1") / "A_sib_fixed_vs_own.csv", index=False)
    contr = [("H3a", "G", "N", FLOODS, 0.02), ("H3b", "G", "base", FLOODS, 0.05), ("H3c", "P", "N", BENIGN_GROUP, 0.02),
             ("H3d", "G", "N", BENIGN_GROUP, 0.02), ("H3e", "F2", "G", FLOODS, 0.02)]
    ver = []
    for h, x, yb, grp, dlt in contr:
        for m in MODELS:
            r = {"hypothesis": h, "model": m, "contrast": f"{x} - {yb}"}
            for tag in ("fixed", "own", "seed"):
                w = df[(df.model == m) & df.attack.isin(grp)].pivot_table(index=["seed", "attack"], columns="arm", values=f"A_sib_{tag}")
                per_seed = (w[x] - w[yb]).groupby(level="seed").mean().sort_index()
                mu, lo, hi = boot(per_seed.to_numpy())
                r.update({f"mean_{tag}": mu, f"lo_{tag}": lo, f"hi_{tag}": hi, f"verdict_{tag}": _p8.verdict_increase(mu, lo, hi, dlt)})
            ver.append(r)
    v = pd.DataFrame(ver)
    off = pd.read_csv(R / "stage2" / "final_eval" / "verdicts.csv")
    vv = v.merge(off[["hypothesis", "model", "verdict", "mean"]], on=["hypothesis", "model"])
    assert (vv.verdict_fixed == vv.verdict).all() and (vv.mean_fixed - vv["mean"]).abs().max() < 1e-9, "B1 verdict self-check failed"
    v.to_csv(out_dir("B1") / "H3_fixed_vs_own.csv", index=False)
    pd.DataFrame([{"model": m, "attack": a, "sibling_fixed": SIB[a], "absorber_own": own[(m, a)]} for m in MODELS for a in ATTACKS]) \
        .to_csv(out_dir("B1") / "own_absorbers.csv", index=False)
    provenance("B1", "robustness", ["runs/final/*/<arm>/scores.npz", "results/stage2/final_eval/per_arm.csv, verdicts.csv"],
               f"self-check: fixed sibling reproduces per_arm A_sib_raw (max diff {worst:.1e}) and all official H3 verdicts")
    print(v[["hypothesis", "model", "mean_fixed", "verdict_fixed", "mean_seed", "lo_seed", "hi_seed", "verdict_seed"]].round(3).to_string())


def B2():
    s3 = pd.read_csv(R / "stage2" / "final_eval" / "stage3.csv")
    rows = []
    for (m, a, arm, sb), g in s3.groupby(["model", "attack", "arm", "score_budget"]):
        g = g.sort_values("seed")
        mu, lo, hi = boot(g.heldout_detection)
        rows.append({"model": m, "attack": a, "arm": arm, "score_budget": sb, "DR_mean": mu, "DR_lo": lo, "DR_hi": hi,
                     "AR_mean": g.benign_test_alert_rate.mean(), "n_seeds": len(g)})
    pd.DataFrame(rows).to_csv(out_dir("B2") / "detection_rate_ci.csv", index=False)
    provenance("B2", "presentation", ["results/stage2/final_eval/stage3.csv"])
    print("B2 rows:", len(rows), "score_budgets:", sorted(s3.score_budget.unique()))


def zscore(z, mode, min_n):
    vb = z["val_pred"] if mode == "pred" else z["val_y"]
    st = _p8.class_stats(z["val_energy"].astype(np.float64), vb.astype(int), len(NAMES), min_n)
    zt, _ = _p8.normalised_scores(z["test_energy"], z["test_pred"].astype(int), st)
    zv, _ = _p8.normalised_scores(z["val_energy"], z["val_pred"].astype(int), st)
    return zt, zv


def B3():
    pa = pd.read_csv(R / "stage2" / "final_eval" / "per_arm.csv")
    s3 = pd.read_csv(R / "stage2" / "final_eval" / "stage3.csv")
    rows = []
    for m in MODELS:
        for a in ATTACKS:
            hid = NAMES.index(a)
            for s in SEEDS:
                for arm in ARMS:
                    z = scores(m, a, s, arm)
                    ev = z["test_half"] == 1
                    unk = z["test_y"] == hid
                    for mode, mn in (("pred", 30), ("pred", 10), ("pred", 100), ("true", 30)):
                        zt, zv = zscore(z, mode, mn)
                        thr = float(np.quantile(zv[z["val_y"] == BEN], 0.99))
                        rows.append({"model": m, "attack": a, "seed": s, "arm": arm, "bins": mode, "min_n": mn,
                                     "A_pool_z": _p8.auroc(unk[ev], zt[ev]), "DR_z_b0.01": float((zt[ev & unk] > thr).mean()),
                                     "AR_z_b0.01": float((zt[ev & (z["test_y"] == BEN)] > thr).mean())})
    df = pd.DataFrame(rows)
    off = df[(df.bins == "pred") & (df.min_n == MIN_N)].merge(pa[["model", "attack", "seed", "arm", "A_pool_z"]], on=["model", "attack", "seed", "arm"], suffixes=("", "_off"))
    w1 = float((off.A_pool_z - off.A_pool_z_off).abs().max())
    d3 = s3[s3.score_budget == "z_b0.01"][["model", "attack", "seed", "arm", "heldout_detection"]]
    off2 = df[(df.bins == "pred") & (df.min_n == MIN_N)].merge(d3, on=["model", "attack", "seed", "arm"])
    w2 = float((off2["DR_z_b0.01"] - off2.heldout_detection).abs().max())
    df.to_csv(out_dir("B3") / "normalization_variants_per_run.csv", index=False)
    df.groupby(["model", "attack", "bins", "min_n"])[["A_pool_z", "DR_z_b0.01", "AR_z_b0.01"]].mean().round(4) \
        .to_csv(out_dir("B3") / "normalization_variants_mean.csv")
    provenance("B3", "exploratory (sensitivity)", ["runs/final/*/<arm>/scores.npz"],
               f"self-check official variant: max |A_pool_z diff| {w1:.1e}; max |DR_z@1% diff| {w2:.1e}")
    print(f"B3 self-check A_pool_z {w1:.2e}, DR_z {w2:.2e}")
    assert w1 < 1e-9, "B3 A_pool_z self-check failed"


def B4_B5():
    rows4, rows5 = [], []
    for m in MODELS:
        for a in ATTACKS:
            hid = NAMES.index(a)
            for s in SEEDS:
                for arm in ARMS:
                    z = scores(m, a, s, arm)
                    raw_t, raw_v = -z["test_energy"].astype(np.float64), -z["val_energy"].astype(np.float64)
                    zt, zv = zscore(z, "pred", MIN_N)
                    vb = z["val_y"] == BEN
                    tb = z["test_y"] == BEN
                    unk = z["test_y"] == hid
                    for b in (0.01, 0.05):
                        for sname, st, sv in (("raw", raw_t, raw_v), ("z", zt, zv)):
                            thr = float(np.quantile(sv[vb], 1 - b))
                            rows4.append({"model": m, "attack": a, "seed": s, "arm": arm, "score": sname, "budget": b,
                                          "AR_first_half": float((st[tb & (z["test_half"] == 0)] > thr).mean()),
                                          "AR_second_half": float((st[tb & (z["test_half"] == 1)] > thr).mean())})
                        tr, tz = float(np.quantile(raw_v[vb], 1 - b / 2)), float(np.quantile(zv[vb], 1 - b / 2))
                        ev = z["test_half"] == 1
                        alert_t = (raw_t > tr) | (zt > tz)
                        alert_v = (raw_v > tr) | (zv > tz)
                        rows5.append({"model": m, "attack": a, "seed": s, "arm": arm, "budget": b,
                                      "DR_hybrid": float(alert_t[ev & unk].mean()), "AR_hybrid": float(alert_t[ev & tb].mean()),
                                      "AR_val_hybrid": float(alert_v[vb].mean())})
    d4 = pd.DataFrame(rows4); d4["abs_diff"] = (d4.AR_first_half - d4.AR_second_half).abs()
    d4.to_csv(out_dir("B4") / "alert_rate_halves_per_run.csv", index=False)
    d4.groupby(["model", "score", "budget"]).agg(AR_first=("AR_first_half", "mean"), AR_second=("AR_second_half", "mean"),
                                                  mean_abs_diff=("abs_diff", "mean"), max_abs_diff=("abs_diff", "max"),
                                                  max_AR=("AR_second_half", "max")).round(5).to_csv(out_dir("B4") / "alert_rate_halves_summary.csv")
    provenance("B4", "robustness (deployment)", ["runs/final/*/<arm>/scores.npz"])
    d5 = pd.DataFrame(rows5)
    s3 = pd.read_csv(R / "stage2" / "final_eval" / "stage3.csv")
    s3w = s3.pivot_table(index=["model", "attack", "seed", "arm"], columns="score_budget", values="heldout_detection").reset_index()
    d5 = d5.merge(s3w, on=["model", "attack", "seed", "arm"], how="left")
    d5.to_csv(out_dir("B5") / "hybrid_per_run.csv", index=False)
    provenance("B5", "exploratory (post hoc rule)", ["runs/final/*/<arm>/scores.npz", "results/stage2/final_eval/stage3.csv"])
    print("B4 summary:\n", pd.read_csv(out_dir("B4") / "alert_rate_halves_summary.csv").to_string())


def B6():
    import importlib
    s1b = importlib.import_module("p8_06_stage1b_prior")
    cache = R / "stage1b" / "train_counts"
    s1 = pd.read_csv(R / "stage1" / "per_run.csv")
    rows = []
    for _, r in s1.iterrows():
        att, sd, m = r.attack, int(r.seed), r.model
        cnt = s1b.train_counts(CFG, att, sd, len(NAMES), cache).astype(np.float64)
        ex = np.load(CFG["_export"] / f"{_p8.run_name(m, att, sd, CFG['T'])}.npz")
        zl = ex["logits19"].astype(np.float64)
        y = ex["y19"].astype(np.int64)
        hid = int(ex["hid"])
        unk = y == hid
        lpi = np.log(np.maximum(cnt, 1.0) / np.maximum(cnt, 1.0).sum())
        e_raw = s1b.lse(zl)
        row = {"model": m, "attack": att, "seed": sd, "flood": att in FLOODS, "A_pool_raw": _p8.auroc(unk, -e_raw)}
        for tau in (0.5, 1.0, 1.5, 2.0):
            row[f"A_pool_pc_tau{tau}"] = _p8.auroc(unk, -s1b.lse(zl + tau * lpi[None, :]))
        rows.append(row)
    df = pd.DataFrame(rows)
    off = pd.read_csv(R / "stage1b" / "per_run.csv")
    chk = df.merge(off[["model", "attack", "seed", "A_pool_pc"]], on=["model", "attack", "seed"])
    w = float((chk["A_pool_pc_tau1.0"] - chk.A_pool_pc).abs().max())
    assert w < 1e-9, f"B6 self-check failed {w}"
    df.to_csv(out_dir("B6") / "tau_per_run.csv", index=False)
    summ = []
    for m in df.model.unique():
        for grp, mask in (("floods", df.flood), ("Benign group", ~df.flood)):
            g = df[(df.model == m) & mask]
            for tau in (0.5, 1.0, 1.5, 2.0):
                ps = (g[f"A_pool_pc_tau{tau}"] - g.A_pool_raw).groupby(g.seed).mean().sort_index()
                mu, lo, hi = boot(ps.to_numpy())
                summ.append({"model": m, "group": grp, "tau": tau, "effect_mean": mu, "lo": lo, "hi": hi})
    pd.DataFrame(summ).to_csv(out_dir("B6") / "tau_effect_summary.csv", index=False)
    provenance("B6", "exploratory (sensitivity)", ["the earlier study score export (logits19)", "results/stage1b/train_counts"],
               f"self-check: tau = 1 reproduces stage1b A_pool_pc (max diff {w:.1e})")
    print(pd.DataFrame(summ).round(3).to_string())


ITEMS = {"B1": B1, "B2": B2, "B3": B3, "B4": B4_B5, "B5": B4_B5, "B6": B6}

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="all")
    a = ap.parse_args()
    todo = ["B1", "B2", "B3", "B4", "B6"] if a.only == "all" else [x.strip() for x in a.only.split(",")]
    done = set()
    for i in todo:
        f = ITEMS[i]
        if f in done:
            continue
        t0 = time.time(); print(f"--- {i} start {time.strftime('%H:%M:%S')}", flush=True)
        f(); done.add(f)
        print(f"--- {i} end ({time.time() - t0:.0f}s)", flush=True)
