"""p8_26 BiLSTM-DNN fine-tuning summary (3 Dec 2026). EXPLORATORY: reads existing metrics only, no verdicts.
Design: arms base, N, G, P, F2; 5 attacks x 5 seeds, evaluation half; runs/bilstm_ft (separate folder). Written only if all 125 cells exist.
Same metrics and contrasts as the main experiments: per-seed mean difference over the attack group, percentile bootstrap over seeds (10,000).
  python -I scripts\\p8_26_bilstm_summary.py
Output: results/stage2/bilstm_ft_summary/{per_run.csv, means.csv, contrasts.csv}"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd

P8 = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(P8 / "scripts"))
import _p8  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
ATT = ["TCP_IP-DoS-UDP", "MQTT-DDoS-Publish_Flood", "ARP_Spoofing", "Recon-VulScan", "MQTT-Malformed_Data"]
GROUPS = {"all": ATT, "floods": ATT[:2], "benign_absorbed": ATT[2:]}
ARMS = ["base", "N", "G", "P", "F2"]
SEEDS = range(42, 47)
MET = ["A_sib_raw", "A_sib_z", "A_pool_raw", "A_pool_z", "known_macro_f1_19", "absorber_val_pct", "det_raw_b0.01", "det_z_b0.01", "det_z_b0.05", "alert_z_b0.01"]
PAIRS = [("N", "base"), ("G", "N"), ("G", "base"), ("P", "N"), ("F2", "N"), ("F2", "G"), ("P", "G")]
OUT = P8 / "results" / "stage2" / "bilstm_ft_summary"


def load(att, s, arm):
    f = P8 / "runs" / "bilstm_ft" / f"bilstm_dnn_loao_T16_{att}_seed{s}" / arm / "metrics.json"
    if not f.exists():
        return None
    h = json.loads(f.read_text(encoding="utf-8"))["halves"]["eval"]
    r = {k: h.get(k) for k in ("A_sib_raw", "A_sib_z", "A_pool_raw", "A_pool_z", "known_macro_f1_19", "absorber_val_pct")}
    for sc, b in (("raw", "0.01"), ("z", "0.01"), ("z", "0.05")):
        t = (h.get("stage3") or {}).get(f"{sc}_b{b}") or {}
        r[f"det_{sc}_b{b}"] = t.get("heldout_detection")
        if (sc, b) == ("z", "0.01"):
            r["alert_z_b0.01"] = t.get("benign_test_alert_rate")
    return r


def main():
    bs = _p8.load_config(None)["bootstrap"]
    rows, miss = [], []
    for a in ATT:
        for s in SEEDS:
            for arm in ARMS:
                r = load(a, s, arm)
                if r is None:
                    miss.append(f"{a}/{s}/{arm}")
                else:
                    rows.append({"attack": a, "seed": s, "arm": arm, **r})
    if miss:
        raise SystemExit(f"STOP: {len(miss)} cells missing, e.g. {miss[:3]}")
    d = pd.DataFrame(rows)
    nulls = d[MET].isna().sum()
    print("cells:", len(d), "| null values per metric:", nulls[nulls > 0].to_dict())
    means, out = [], []
    for g, atts in GROUPS.items():
        sub = d[d.attack.isin(atts)]
        m = sub.groupby("arm")[MET].mean().reset_index(); m.insert(0, "group", g); means.append(m)
        for x, y in PAIRS:
            for k in MET:
                diff = (sub[sub.arm == x].groupby("seed")[k].mean() - sub[sub.arm == y].groupby("seed")[k].mean()).dropna()
                if len(diff) < 5:
                    continue
                mu, lo, hi = _p8.bootstrap_seed_mean(diff.to_numpy(), bs["n"], bs["rng_seed"], bs["ci"])
                out.append({"group": g, "contrast": f"{x} - {y}", "metric": k, "seeds_positive": int((diff > 0).sum()), "mean": mu, "lo": lo, "hi": hi})
    OUT.mkdir(parents=True, exist_ok=True)
    d.to_csv(OUT / "per_run.csv", index=False)
    pd.concat(means).to_csv(OUT / "means.csv", index=False)
    pd.DataFrame(out).to_csv(OUT / "contrasts.csv", index=False)
    pm = d.groupby(["attack", "arm"])[MET].mean(); pm.to_csv(OUT / "per_attack_means.csv")
    print(pd.concat(means).round(3).to_string(index=False))
    print(pm[["A_sib_raw", "A_pool_z", "det_z_b0.01"]].round(3).to_string())
    c = pd.DataFrame(out)
    print(c[c.metric.isin(["A_sib_raw", "A_pool_z", "det_z_b0.01", "known_macro_f1_19"])].round(4).to_string(index=False))


main()
