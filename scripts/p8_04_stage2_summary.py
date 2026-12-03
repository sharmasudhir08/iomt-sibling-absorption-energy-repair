"""p8_04 Stage 2 and 3 summary (plan v6 sections 4 and 5): reads runs/<tag>/*/<arm>/metrics.json.

Writes results/stage2/<tag>/: per_arm.csv, stage3.csv, verdicts.csv (H3, H4 when several seeds exist), pilot.json
(pilot decision rule) and summary.md.   python scripts\\p8_04_stage2_summary.py --tag pilot
"""
import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _p8  # noqa: E402

KEYS = ["A_pool_pc", "A_sib_pc", "A_pool_raw", "A_pool_z", "A_sib_raw", "A_sib_z", "A_pool_msp", "FPR95_pool_raw", "known_macro_f1_19",
        "absorbed_by_sibling", "heldout_called_attack", "absorber", "absorber_share", "absorber_val_pct"]


def h5_h6(df, s3, cfg, bs):
    """H5: Spearman(absorber_val_pct, A_pool_raw) over fine-tuned arms (N, G, P, F2; Protocol v2.1), bootstrap over runs;
    supported if rho < 0 and upper bound < -0.30.  H6: TRACE-MoE, floods, 1% Benign budget, raw score:
    detection(F) - detection(base) >= 0.10 with lower bound > 0 (bootstrap over seeds, floods of a seed together)."""
    from scipy.stats import spearmanr
    out = {}
    # fix 1 Dec 2026: Protocol v2.1 arms N, G, P, F2 (the code still had the plan-v7 arms N, G, F; F does not exist in v2.1)
    ft = df[df.arm.isin(["N", "G", "P", "F2"])].dropna(subset=["absorber_val_pct", "A_pool_raw"])
    if len(ft) >= 5 and ft["absorber_val_pct"].nunique() > 1:
        rho = spearmanr(ft.absorber_val_pct, ft.A_pool_raw)[0]
        rng = np.random.default_rng(bs["rng_seed"])
        x, y = ft.absorber_val_pct.to_numpy(), ft.A_pool_raw.to_numpy()
        b = [spearmanr(x[i], y[i])[0] for i in (rng.integers(0, len(x), len(x)) for _ in range(bs["n"]))]
        lo, hi = float(np.nanquantile(b, 0.025)), float(np.nanquantile(b, 0.975))
        h = cfg["stage2"]["h5"]
        out["H5"] = {"n_runs": len(ft), "spearman": float(rho), "lo": lo, "hi": hi,
                     "verdict": "SUPPORTED" if rho < 0 and hi < h["upper_below"] else
                     ("NOT SUPPORTED" if lo > 0 else "INCONCLUSIVE")}
    t = pd.DataFrame(s3)
    if len(t):
        h = cfg["stage2"]["h6"]
        k = f"{h.get('score', 'raw')}_b{h['budget']}"   # amendment 2: z (per-class) score
        t = t[(t.score_budget == k) & (t.model == h["model"]) & (t.attack.isin(cfg["flood_attacks"]))]
        p = t.pivot_table(index=["seed", "attack"], columns="arm", values="heldout_detection")
        ba = t.pivot_table(index=["seed", "attack"], columns="arm", values="benign_test_alert_rate")
        arm6 = h.get("arm", "G")
        if {arm6, "base"} <= set(p.columns):
            per_seed = (p[arm6] - p["base"]).groupby(level="seed").mean()
            mu, lo, hi = _p8.bootstrap_seed_mean(per_seed.to_numpy(), bs["n"], bs["rng_seed"], bs["ci"])
            v = (_p8.verdict_increase(mu, lo, hi, h["margin"]) if len(per_seed) >= 2 else "single seed: no verdict")
            alert = float(ba[arm6].mean())
            ok_alert = alert <= h.get("max_alert_factor", 2.0) * h["budget"]
            out["H6"] = {"arm": arm6, "n_seeds": int(len(per_seed)), "mean": mu, "lo": lo, "hi": hi,
                         "benign_test_alert_rate": alert, "alert_within_2x_budget": ok_alert,
                         "verdict": v if ok_alert else v + " (but Benign alert rate above 2x budget)"}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", default="pilot")
    ap.add_argument("--subset", default="full", choices=["full", "dev", "eval"],
                    help="amendment 1: dev = first half of each test file (exploration), eval = second half (confirmation)")
    ap.add_argument("--config", default=None)
    a = ap.parse_args()
    cfg = _p8.load_config(a.config)
    s2, bs = cfg["stage2"], cfg["bootstrap"]
    root = _p8.P8_ROOT / "runs" / a.tag
    rows, s3, odin = [], [], []
    for f in sorted(root.glob("*/*/metrics.json")):
        if ".tmp" in f.parent.name or ".duplicate" in f.parent.name:
            continue
        m = _p8.load_json(f)
        if a.subset != "full" and m.get("arm") not in ("odin", "odin_wide"):
            hv = (m.get("halves") or {}).get(a.subset)
            if hv is None:
                raise SystemExit(f"{f}: no {a.subset} half (run made before amendment 1)")
            m = {**m, **hv}
        base = {"run": m["run"], "model": m["model"], "attack": m["attack"], "seed": m["seed"], "arm": m["arm"]}
        if m["arm"] in ("odin", "odin_wide"):
            odin.append({**base, **{k: v for k, v in m.items() if k.startswith(("A_pool_odin", "FPR95_odin", "eps_"))}})
            continue
        rows.append({**base, **{k: m.get(k) for k in KEYS}, "seconds": m.get("seconds")})
        for k, v in (m.get("stage3") or {}).items():
            s3.append({**base, "score_budget": k, **v})
    if not rows:
        raise SystemExit(f"no runs under {root}")
    out = _p8.P8_ROOT / "results" / "stage2" / (a.tag if a.subset == "full" else f"{a.tag}_{a.subset}")
    out.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame(rows)
    df.to_csv(out / "per_arm.csv", index=False)
    pd.DataFrame(s3).to_csv(out / "stage3.csv", index=False)
    if odin:
        pd.DataFrame(odin).to_csv(out / "odin.csv", index=False)

    # paired differences per (model, attack, seed)
    piv = df.pivot_table(index=["model", "attack", "seed"], columns="arm", values=["A_sib_raw", "A_pool_z", "known_macro_f1_19"])
    lines = [f"# Paper 8 Stage 2 summary ({a.tag}, test subset: {a.subset})", ""]
    if a.tag in ("smoke", "codecheck", "gpucheck"):
        lines += ["**SMOKE TEST: never reported; checks that the code runs.**", ""]
    verdicts, pilot = [], None
    have = set(df["arm"])
    contrasts = cfg["final"]["contrasts"]          # Protocol v2: [name, arm_a, arm_b, metric, margin, kind]
    rows_c = []
    groups = cfg["final"].get("groups", {})
    for item in contrasts:
        name, aa, ab, metric, margin, kind = item[:6]
        grp = item[6] if len(item) > 6 else "all"
        if not ({aa, ab} <= have):
            continue
        dd = (piv[(metric, aa)] - piv[(metric, ab)]).dropna()
        if grp != "all":       # v2.1: hypotheses per absorber group
            dd = dd[dd.index.get_level_values("attack").isin(groups[grp])]
            if dd.empty:
                continue
        for mdl, g in dd.groupby(level="model"):
            per_seed = g.groupby(level="seed").mean()
            mu, lo, hi = _p8.bootstrap_seed_mean(per_seed.to_numpy(), bs["n"], bs["rng_seed"], bs["ci"])
            if len(per_seed) < 2:
                v = "single seed: no verdict"
            elif kind == "increase":
                v = _p8.verdict_increase(mu, lo, hi, margin)
            else:
                v = _p8.verdict_noninferior(lo, margin)
            rows_c.append({"hypothesis": name, "model": mdl, "group": grp, "contrast": f"{aa} - {ab}", "metric": metric,
                           "n_seeds": len(per_seed), "seeds_positive": int((per_seed > 0).sum()),
                           "mean": mu, "lo": lo, "hi": hi, "verdict": v})
    if rows_c:
        verdicts = rows_c
        pd.DataFrame(rows_c).to_csv(out / "verdicts.csv", index=False)
    lines += ["## Per arm", "", df.to_markdown(index=False, floatfmt=".4f"), ""]
    if verdicts:
        lines += ["## Hypotheses H3/H4 (Protocol v2 contrasts)", "", pd.DataFrame(verdicts).to_markdown(index=False, floatfmt=".4f"), ""]
    if pilot:
        lines += ["## Pilot rule", "", f"- {pilot['rule']}",
                  "- " + ", ".join(f"{k} {v:.4f}" for k, v in pilot.items() if k.startswith("F")),
                  f"- **{pilot['decision']}**", ""]
    if s3:
        t = pd.DataFrame(s3)
        lines += ["## Stage 3 (thresholds on Benign validation windows)", "",
                  t[["arm", "attack", "seed", "score_budget", "heldout_detection", "benign_test_alert_rate",
                     "benign_alerts_per_10k"]].to_markdown(index=False, floatfmt=".4f"), ""]
    if odin:
        lines += ["## ODIN (reference)", "", pd.DataFrame(odin).to_markdown(index=False, floatfmt=".4f"), ""]
    hh = h5_h6(df, s3, cfg, bs)
    if hh:
        _p8.save_json(hh, out / "h5_h6.json")
        lines += ["## H5 / H6 (plan v7)", ""] + [f"- {k}: {v}" for k, v in hh.items()] + [""]
    # lambda fallback rule (plan v7 section 5): decided ONLY from the smoke test
    if a.tag == "smoke" and a.subset == "full" and {"base", "F", "G"} <= have:
        f1 = df.set_index("arm")["known_macro_f1_19"]
        drop = {arm: float(f1["base"] - f1[arm]) for arm in ("F", "G", "P") if arm in f1.index}
        switch = any(v > cfg["stage2"]["lambda_rule"]["max_f1_drop"] for v in drop.values())
        rule = {"rule": "if known macro-F1 of F, G or P is > 0.01 below base after the 1-epoch smoke, lambda = 0.01",
                "f1_drop": drop, "switch_to_fallback": switch,
                "lambda_for_pilot_and_full": cfg["stage2"]["lambda_rule"]["fallback"] if switch else cfg["stage2"]["lambda_energy"]}
        _p8.save_json(rule, _p8.P8_ROOT / "results" / "stage2" / "lambda_rule.json")
        lines += ["## Lambda rule (decided from the smoke test only)", "", f"- {rule}", ""]
    (out / "summary.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
