"""p8_01 Stage 1 (plan v6, 30 Nov 2026): decompose the energy-score failure of the 75 saved the earlier study runs.

CPU only, no training, no inference: reads the earlier study's exported scores (score_export/*.npz: test energy, logits19,
labels, validation energy) and the validation labels and predictions in zero_day/<run>/predictions.npz (read only).
Writes results/stage1/: siblings.json, per_run.csv, per_model_attack.csv, hypotheses.csv, summary.md, provenance.json.

  python scripts\\p8_01_stage1_decompose.py [--models ...] [--attacks ...] [--seeds ...] [--out results/stage1]
"""
import argparse
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _p8  # noqa: E402

COMPS = ["A_pool_raw", "A_pool_z", "A_pool_pct", "A_sib_raw", "A_sib_z", "FPR95_pool_raw", "FPR95_pool_z",
         "absorbed_by_sibling"]


def load_run(cfg, model, attack, seed):
    name = _p8.run_name(model, attack, seed, cfg["T"])
    ex = np.load(cfg["_export"] / f"{name}.npz")
    pr = np.load(cfg["_bases"] / name / "predictions.npz")
    y = ex["y19"].astype(np.int64)
    pred = ex["logits19"].astype(np.float32).argmax(1)
    val_y, val_pred = pr["val_y_true_label19"].astype(np.int64), pr["val_y_pred_label19"].astype(np.int64)
    val_e = ex["val_energy"].astype(np.float64)
    # alignment checks (plan v6 section 3)
    assert np.array_equal(y, pr["y_true_label19"].astype(np.int64)), f"{name}: test labels differ"
    assert len(val_e) == len(val_y), f"{name}: validation lengths differ"
    agree = float((pred == pr["y_pred_label19"]).mean())
    assert agree > 0.999, f"{name}: logits argmax agrees with saved predictions on only {agree:.4f}"
    hid = int(ex["hid"])
    assert not (val_y == hid).any(), f"{name}: held-out class present in validation"
    return {"name": name, "y": y, "energy": ex["energy"].astype(np.float64), "pred": pred, "val_e": val_e,
            "val_y": val_y, "val_pred": val_pred, "hid": hid, "pred_agree": agree}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=None)
    ap.add_argument("--models", nargs="+")
    ap.add_argument("--attacks", nargs="+")
    ap.add_argument("--seeds", nargs="+", type=int)
    ap.add_argument("--out", default="results/stage1")
    a = ap.parse_args()
    cfg = _p8.load_config(a.config)
    log = _p8.get_logger("p8_01_stage1")
    models, attacks, seeds = a.models or cfg["models"], a.attacks or cfg["attacks"], a.seeds or cfg["seeds"]
    out = _p8.P8_ROOT / a.out
    out.mkdir(parents=True, exist_ok=True)
    s1, bs = cfg["stage1"], cfg["bootstrap"]
    t0 = time.time()
    names = _p8.load_json(cfg["_bases"] / _p8.run_name("trace_moe", cfg["attacks"][0], 42, cfg["T"]) / "metrics.json")
    names = names["hierarchy"]["classes"]["label19"]
    n_cls = len(names)

    # 1) sibling class per attack: TRACE-MoE base, held-out test windows, summed over seeds (rule fixed in plan v6)
    sib = {}
    for att in attacks:
        counts = np.zeros(n_cls, np.int64)
        for sd in seeds:
            r = load_run(cfg, s1["sibling_model"], att, sd)
            unk = r["y"] == r["hid"]
            counts += np.bincount(r["pred"][unk], minlength=n_cls)
            hid = r["hid"]
        counts[hid] = -1
        s = int(np.argmax(counts))
        sib[att] = {"sibling": names[s], "sibling_index": s, "held_out_index": int(hid),
                    "share": float(counts[s] / counts[counts >= 0].sum()),
                    "counts": {names[i]: int(c) for i, c in enumerate(counts) if c > 0}}
        log.info(f"sibling of {att}: {names[s]} ({sib[att]['share']:.3f} of held-out windows, TRACE-MoE, {len(seeds)} seeds)")
    _p8.save_json({"rule": "known class receiving most held-out test windows from the TRACE-MoE base model, summed over seeds",
                   "seeds": seeds, "siblings": sib}, out / "siblings.json")

    # 2) components per run
    rows = []
    for m in models:
        for att in attacks:
            for sd in seeds:
                r = load_run(cfg, m, att, sd)
                c = _p8.components(r["y"], r["energy"], r["pred"], r["val_e"], r["val_pred"], r["hid"],
                                   sib[att]["sibling_index"], n_cls, s1["min_val_per_class"])
                rows.append({"model": m, "attack": att, "seed": sd, "flood": att in cfg["flood_attacks"],
                             "sibling": sib[att]["sibling"], "pred_agree": r["pred_agree"], **c})
                log.info(f"{r['name']}: pool raw {c['A_pool_raw']:.4f} z {c['A_pool_z']:.4f} | sib raw {c['A_sib_raw']:.4f} "
                         f"| absorbed {c['absorbed_by_sibling']:.3f}")
    df = pd.DataFrame(rows)
    df["partA_effect"] = df["A_pool_z"] - df["A_pool_raw"]
    df.to_csv(out / "per_run.csv", index=False)

    # 3) per model x attack summary with bootstrap intervals over seeds
    agg = []
    for (m, att), g in df.groupby(["model", "attack"], sort=False):
        row = {"model": m, "attack": att, "sibling": g["sibling"].iloc[0], "n_seeds": len(g)}
        for k in COMPS + ["partA_effect"]:
            mu, lo, hi = _p8.bootstrap_seed_mean(g.sort_values("seed")[k].to_numpy(), bs["n"], bs["rng_seed"], bs["ci"])
            row.update({k: mu, f"{k}_lo": lo, f"{k}_hi": hi})
        agg.append(row)
    agg = pd.DataFrame(agg)
    agg.to_csv(out / "per_model_attack.csv", index=False)

    # 4) hypotheses H1, H2 per model, flood attacks pooled (attacks of a seed kept together)
    hyp = []
    fl = df[df["flood"]]
    for m in models:
        g = fl[fl["model"] == m].groupby("seed")[["partA_effect", "A_sib_raw"]].mean().sort_index()
        mu, lo, hi = _p8.bootstrap_seed_mean(g["partA_effect"].to_numpy(), bs["n"], bs["rng_seed"], bs["ci"])
        hyp.append({"hypothesis": "H1", "model": m, "quantity": "A_pool_z - A_pool_raw (floods)", "mean": mu, "lo": lo,
                    "hi": hi, "seeds_positive": int((g["partA_effect"] > 0).sum()), "n_seeds": len(g),
                    "verdict": _p8.verdict_increase(mu, lo, hi, s1["h1_margin"]), "primary": m == "trace_moe"})
        mu, lo, hi = _p8.bootstrap_seed_mean(g["A_sib_raw"].to_numpy(), bs["n"], bs["rng_seed"], bs["ci"])
        hyp.append({"hypothesis": "H2", "model": m, "quantity": "A_sib_raw (floods)", "mean": mu, "lo": lo, "hi": hi,
                    "seeds_positive": int((g["A_sib_raw"] < s1["h2_mean_below"]).sum()), "n_seeds": len(g),
                    "verdict": _p8.verdict_h2(mu, lo, hi, s1["h2_mean_below"], s1["h2_upper_below"],
                                              s1["h2_not_supported_lower"]), "primary": m == "trace_moe"})
    hyp = pd.DataFrame(hyp)
    hyp.to_csv(out / "hypotheses.csv", index=False)

    # 5) summary and provenance
    fmt = lambda v: f"{v:.4f}"  # noqa: E731
    lines = ["# Paper 8 Stage 1: decomposition of the energy-score failure", "",
             f"Generated {time.strftime('%Y-%m-%d %H:%M:%S')} by `p8_01_stage1_decompose.py`; {len(df)} runs; "
             "rules fixed in `Paper8-Plan_v6_two_part_failure.md` before this run. CPU only; scores exported by the earlier study.", "",
             "## Sibling classes (rule: TRACE-MoE base, held-out windows, summed over seeds)", ""]
    for att, v in sib.items():
        lines.append(f"- {att} -> **{v['sibling']}** ({v['share']:.3f})")
    lines += ["", "## Hypotheses (floods pooled; TRACE-MoE primary)", "",
              "| H | model | quantity | mean | 95% CI | seeds in direction | verdict |", "|---|---|---|---|---|---|---|"]
    for _, r in hyp.iterrows():
        lines.append(f"| {r.hypothesis} | {r.model} | {r.quantity} | {fmt(r['mean'])} | [{fmt(r.lo)}, {fmt(r.hi)}] | "
                     f"{r.seeds_positive}/{r.n_seeds} | {r.verdict} |")
    lines += ["", "## Components per model and attack (mean over 5 seeds, 95% CI)", "",
              "| model | attack | sibling | A_pool_raw | A_pool_z | part A effect | A_sib_raw | absorbed |",
              "|---|---|---|---|---|---|---|---|"]
    for _, r in agg.iterrows():
        lines.append(f"| {r.model} | {r.attack} | {r.sibling} | {fmt(r.A_pool_raw)} [{fmt(r.A_pool_raw_lo)}, {fmt(r.A_pool_raw_hi)}] | "
                     f"{fmt(r.A_pool_z)} [{fmt(r.A_pool_z_lo)}, {fmt(r.A_pool_z_hi)}] | {fmt(r.partA_effect)} | "
                     f"{fmt(r.A_sib_raw)} [{fmt(r.A_sib_raw_lo)}, {fmt(r.A_sib_raw_hi)}] | {fmt(r.absorbed_by_sibling)} |")
    (out / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    _p8.save_json({"script": __file__, "script_sha256": _p8.file_sha256(__file__),
                   "helpers_sha256": _p8.file_sha256(HERE / "_p8.py"), "config": cfg["_path"],
                   "config_sha256": cfg["_sha256"], "versions": _p8.versions(), "n_runs": len(df),
                   "seconds": round(time.time() - t0, 1), "finished": time.strftime("%Y-%m-%d %H:%M:%S")},
                  out / "provenance.json")
    log.info(f"Stage 1 done: {len(df)} runs in {time.time() - t0:.0f}s -> {out}")
    print(hyp.to_string(index=False))


if __name__ == "__main__":
    main()
