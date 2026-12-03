"""p8_19 E4 class-conditional (conformal-style) thresholds and E5 low-FPR precision/recall (amendment Paper8_Protocol_v2_1_amend_CalibPrecision_20261202.md).
EXPLORATORY, CPU only, read-only on runs/final/*/*/scores.npz.   python -I scripts\\p8_19_calib_precision.py [--only <run name>] [--out-name test]
Writes results/saved_artifact_analyses_20261201/POSTHOC2/E4_E5/<out-name>/{e4_per_run.csv, e5_per_run.csv, selfcheck.json}. Full run only if all 250 cells exist."""
import argparse, json, sys, time
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _p8  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
P8 = _p8.P8_ROOT
CFG = _p8.load_config()
MIN_N = int(CFG["stage2"]["min_val_per_class"])
NAMES = _p8.load_json(CFG["_bases"] / _p8.run_name("trace_moe", "ARP_Spoofing", 42, CFG["T"]) / "metrics.json")["hierarchy"]["classes"]["label19"]
BEN = NAMES.index("Benign")
MODELS = ["trace_moe", "transformer"]
ATT = ["TCP_IP-DoS-UDP", "MQTT-DDoS-Publish_Flood", "ARP_Spoofing", "Recon-VulScan", "MQTT-Malformed_Data"]
FLOODS = ["TCP_IP-DoS-UDP", "MQTT-DDoS-Publish_Flood"]
ARMS = ["base", "N", "G", "P", "F2"]
SEEDS = [42, 43, 44, 45, 46]
BUDGETS = (0.01, 0.05)
PREV = (0.5, 0.1, 0.01)


QMETHOD = "linear"  # set by --quantile-method; 'higher' = exact order statistic (audit D18)


def conformal_thr(cal, beta):
    n = len(cal)
    q = min(1.0, np.ceil((n + 1) * (1 - beta)) / n)
    return float(np.quantile(cal, q, method=QMETHOD))


def class_thresholds(u_val, cls_val, known_val_mask, beta):
    """threshold per class from validation windows of that class (cls_val); global threshold of all known validation windows as fallback."""
    t_glob = conformal_thr(u_val[known_val_mask], beta)
    return np.array([conformal_thr(u_val[(cls_val == c) & known_val_mask], beta) if ((cls_val == c) & known_val_mask).sum() >= MIN_N else t_glob
                     for c in range(len(NAMES))])


def run_one(m, a, s, arm):
    z = np.load(P8 / "runs" / "final" / _p8.run_name(m, a, s, CFG["T"]) / arm / "scores.npz")
    te, tp, ty, th = z["test_energy"].astype(np.float64), z["test_pred"].astype(int), z["test_y"].astype(int), z["test_half"]
    ve, vp, vy = z["val_energy"].astype(np.float64), z["val_pred"].astype(int), z["val_y"].astype(int)
    hid = NAMES.index(a)
    ev = th == 1
    unk, kn, tb = (ty == hid) & ev, (ty != hid) & ev, (ty == BEN) & ev
    u_t, u_v = -te, -ve
    st = _p8.class_stats(ve, vp, len(NAMES), MIN_N)
    zt, _ = _p8.normalised_scores(z["test_energy"], tp, st)
    zv, _ = _p8.normalised_scores(z["val_energy"], vp, st)
    vk, vb = vy != hid, vy == BEN            # known validation windows (held-out class is absent from training and validation)
    e4, e5 = [], []
    for b in BUDGETS:
        rules = {}
        rules["raw_global_benign"] = (u_t > np.quantile(u_v[vb], 1 - b))
        rules["z_global_benign"] = (zt > np.quantile(zv[vb], 1 - b))
        rules["conf_true"] = u_t > class_thresholds(u_v, vy, vk, b)[tp]
        rules["conf_pred"] = u_t > class_thresholds(u_v, vp, vk, b)[tp]
        for rname, alert in rules.items():
            e4.append({"model": m, "attack": a, "seed": s, "arm": arm, "budget": b, "rule": rname, "DR": float(alert[unk].mean()),
                       "AR_benign": float(alert[tb].mean()), "AR_known": float(alert[kn].mean())})
        for sname, (st_, sv_) in {"raw": (u_t, u_v), "z": (zt, zv)}.items():
            for cal_name, cal_mask in (("benign", vb), ("known", vk)):
                thr = np.quantile(sv_[cal_mask], 1 - b)
                alert = st_ > thr
                rec, fpr = float(alert[unk].mean()), float(alert[kn].mean())
                row = {"model": m, "attack": a, "seed": s, "arm": arm, "budget": b, "score": sname, "threshold_from": cal_name,
                       "recall": rec, "FPR_known": fpr, "AR_benign": float(alert[tb].mean())}
                nat = unk.sum() / max(unk.sum() + kn.sum(), 1)
                for pi in (("natural", nat),) + tuple((f"{p}", p) for p in PREV):
                    num = pi[1] * rec; den = num + (1 - pi[1]) * fpr
                    row[f"PPV_pi{pi[0]}"] = float(num / den) if den > 0 else float("nan")
                e5.append(row)
    return e4, e5


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default=None, help="run name (test mode, all arms)")
    ap.add_argument("--out-name", default="full")
    ap.add_argument("--quantile-method", default="linear")
    a = ap.parse_args()
    global QMETHOD
    QMETHOD = a.quantile_method
    out = P8 / "results" / "saved_artifact_analyses_20261201" / "POSTHOC2" / "E4_E5" / a.out_name
    out.mkdir(parents=True, exist_ok=True)
    runs = ([(a.only.split("_loao")[0], a.only.split("T16_")[1].rsplit("_seed", 1)[0], int(a.only.rsplit("seed", 1)[1]))] if a.only
            else [(m, t, s) for m in MODELS for t in ATT for s in SEEDS])
    miss = [f"{m}/{t}/{s}/{arm}" for m, t, s in runs for arm in ARMS
            if not (P8 / "runs" / "final" / _p8.run_name(m, t, s, CFG["T"]) / arm / "scores.npz").exists()]
    if miss:
        raise SystemExit(f"STOP: {len(miss)} cells missing (uniform design), e.g. {miss[:2]}")
    E4, E5, t0 = [], [], time.time()
    for i, (m, t, s) in enumerate(runs):
        for arm in ARMS:
            e4, e5 = run_one(m, t, s, arm); E4 += e4; E5 += e5
        if i % 5 == 4 or i == len(runs) - 1:
            print(f"{i + 1}/{len(runs)} runs {time.time() - t0:.0f}s", flush=True)
    d4, d5 = pd.DataFrame(E4), pd.DataFrame(E5)
    d4.to_csv(out / "e4_per_run.csv", index=False); d5.to_csv(out / "e5_per_run.csv", index=False)
    # self-check against the official stage-3 file (raw global threshold on Benign validation windows)
    s3 = pd.read_csv(P8 / "results" / "stage2" / "final_eval" / "stage3.csv")
    chk = []
    for b in BUDGETS:
        ref = s3[s3.score_budget == f"raw_b{b}"][["model", "attack", "seed", "arm", "heldout_detection", "benign_test_alert_rate"]]
        mine = d4[(d4.rule == "raw_global_benign") & (d4.budget == b)].merge(ref, on=["model", "attack", "seed", "arm"])
        if len(mine):
            chk.append({"budget": b, "n": int(len(mine)), "max_abs_diff_DR": float((mine.DR - mine.heldout_detection).abs().max()),
                        "max_abs_diff_AR": float((mine.AR_benign - mine.benign_test_alert_rate).abs().max())})
    (out / "selfcheck.json").write_text(json.dumps(chk, indent=1), encoding="utf-8")
    print("selfcheck:", chk)
    print(d4.groupby(["model", "budget", "rule"])[["DR", "AR_benign", "AR_known"]].mean().round(4).to_string())


main()
