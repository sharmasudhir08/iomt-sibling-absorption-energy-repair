"""p8_14 D1/D2 summary, uniform design (rewritten 2 Dec 2026 for a uniform design). EXPLORATORY: reads existing metrics only.
Design: every cell is 5 attacks x 5 seeds (42-46), evaluation half, for each model (trace_moe, transformer).
  D2: arms BE and DNE (runs/d2) against N, G and base (runs/final).
  D1: arm G with lambda 0.05, lambda 0.2 (1 epoch) and 3 epochs (runs/d1_*) against G at lambda 0.1, 1 epoch (runs/final), and N.
A model is summarized ONLY if every unit of the design exists; otherwise it is reported as incomplete and no table is written (no partial tables).
Per contrast: per-seed mean difference over the five attacks, percentile bootstrap over seeds (10,000), as in the main paper; per-attack rows too.
Output: results/stage2/d1d2_5x5/ (CSV, status.json, summary.md).   python -I scripts\\p8_14_d1d2_summary.py"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd

P8 = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(P8 / "scripts"))
import _p8  # noqa: E402

ATT = ["TCP_IP-DoS-UDP", "MQTT-DDoS-Publish_Flood", "ARP_Spoofing", "Recon-VulScan", "MQTT-Malformed_Data"]
SEEDS = range(42, 47)
MODELS = ["trace_moe", "transformer"]
MET = ["A_sib_raw", "A_pool_z", "A_pool_raw", "known_macro_f1_19", "absorber_val_pct", "det_raw_b0.01", "alert_raw_b0.01", "det_z_b0.01", "alert_z_b0.01"]
OUT = P8 / "results" / "stage2" / "d1d2_5x5"


def load(model, tag, arm, att, s):
    f = P8 / "runs" / tag / f"{model}_loao_T16_{att}_seed{s}" / arm / "metrics.json"
    if not f.exists():
        return None
    h = json.loads(f.read_text(encoding="utf-8"))["halves"]["eval"]
    r = {k: h.get(k) for k in ("A_sib_raw", "A_pool_z", "A_pool_raw", "known_macro_f1_19", "absorber_val_pct")}
    for sc in ("raw", "z"):
        t = (h.get("stage3") or {}).get(f"{sc}_b0.01") or {}
        r[f"det_{sc}_b0.01"] = t.get("heldout_detection"); r[f"alert_{sc}_b0.01"] = t.get("benign_test_alert_rate")
    return r


def table(model, cfgs):
    rows, missing = [], []
    for name, (tag, arm) in cfgs.items():
        for a in ATT:
            for s in SEEDS:
                r = load(model, tag, arm, a, s)
                if r is None:
                    missing.append(f"{tag}/{arm}/{a}/seed{s}")
                else:
                    rows.append({"config": name, "attack": a, "seed": s, **r})
    return (pd.DataFrame(rows) if not missing else None), missing


def contrasts(df, pairs, bs):
    out = []
    for x, y in pairs:
        for scope in ["ALL"] + ATT:
            sub = df[df.attack.isin(ATT if scope == "ALL" else [scope])]
            for m in MET:
                px = sub[sub.config == x].groupby("seed")[m].mean(); py = sub[sub.config == y].groupby("seed")[m].mean()
                d = (px - py).dropna()
                if len(d) < 2:
                    continue
                mu, lo, hi = _p8.bootstrap_seed_mean(d.to_numpy(), bs["n"], bs["rng_seed"], bs["ci"])
                out.append({"contrast": f"{x} - {y}", "scope": scope, "metric": m, "n_seeds": len(d), "seeds_positive": int((d > 0).sum()),
                            "mean": mu, "lo": lo, "hi": hi})
    return pd.DataFrame(out)


def main():
    bs = _p8.load_config(None)["bootstrap"]
    OUT.mkdir(parents=True, exist_ok=True)
    status, lines = {}, ["# Paper 8 D1/D2 summary, uniform design 5 attacks x 5 seeds (EXPLORATORY, evaluation half; no verdicts)", ""]
    for model in MODELS:
        d2c = {"base": ("final", "base"), "N": ("final", "N"), "G": ("final", "G"), "BE": ("d2", "BE"), "DNE": ("d2", "DNE")}
        d1c = {"G_default": ("final", "G"), "G_lam0.05": ("d1_lam0.05", "G"), "G_lam0.2": ("d1_lam0.2", "G"), "G_3ep": ("d1_ep3", "G"), "N": ("final", "N")}
        for kind, cfgs, pairs in [("d2", d2c, [("BE", "N"), ("BE", "G"), ("DNE", "N"), ("DNE", "G"), ("BE", "base"), ("DNE", "base"), ("G", "N")]),
                                  ("d1", d1c, [("G_lam0.05", "G_default"), ("G_lam0.2", "G_default"), ("G_3ep", "G_default"), ("G_default", "N")])]:
            df, missing = table(model, cfgs)
            key = f"{kind}_{model}"
            if df is None:
                status[key] = {"complete": False, "missing_units": len(missing)}
                lines += [f"## {key}: INCOMPLETE ({len(missing)} units missing; no table written)", ""]
                print(f"{key}: INCOMPLETE, {len(missing)} missing"); continue
            k = contrasts(df, pairs, bs)
            df.to_csv(OUT / f"{key}_per_run.csv", index=False); k.to_csv(OUT / f"{key}_contrasts.csv", index=False)
            status[key] = {"complete": True, "units": int(len(df))}
            lines += [f"## {key}: complete ({len(df)} cells)", "", k[k.scope == "ALL"].drop(columns="scope").to_markdown(index=False, floatfmt=".4f"), ""]
            print(f"{key}: complete")
    (OUT / "status.json").write_text(json.dumps(status, indent=1), encoding="utf-8")
    (OUT / "summary.md").write_text("\n".join(lines), encoding="utf-8")


main()
