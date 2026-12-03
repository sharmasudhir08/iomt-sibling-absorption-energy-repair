"""p8_06 Stage 1b (plan v8 / protocol v1): prior-corrected energy on the 75 saved the earlier study runs.

E_pc = logsumexp(z + tau * log pi): z = exported 19-class logits (score_export), pi = training-window class frequencies
of that (attack, seed), rebuilt with the earlier study's own window code (labels only; no model, no GPU), held-out class clamped
to 1 window exactly as the earlier study's loss. tau from the run config (the earlier study: 1.0).
Hypotheses (fixed before this script ran): H7 floods pooled, mean(A_pool_pc - A_pool_raw) >= 0.05 and lower bound > 0;
H8 Benign-absorbed attacks, lower bound of (A_pool_pc - A_pool_raw) > -0.05; E1b descriptive.
Writes results/stage1b/. CPU; needs about 5 GB free RAM per window build (run when no other process builds windows).
"""
import gc
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _p8  # noqa: E402
from p8_01_stage1_decompose import load_run  # noqa: E402


def train_counts(cfg, attack, seed, n_cls, cache):
    f = cache / f"train_counts_{attack}_seed{seed}.npy"
    if f.exists():
        return np.load(f)
    from trace_iomt.experiment import load_prepared, build_run_windows
    rc = _p8.load_json(cfg["_bases"] / _p8.run_name("trace_moe", attack, seed, cfg["T"]) / "config.json")
    holder = [load_prepared(rc)]
    wd = build_run_windows(holder, rc, "loao", seed, None, None)
    del holder
    from trace_iomt.data.windows import class_counts
    c = class_counts(wd.labels("train", "label19"), n_cls)   # exactly the earlier study's _priors
    del wd
    gc.collect()
    np.save(f, c)
    return c


def lse(a):
    m = a.max(1, keepdims=True)
    return (m + np.log(np.exp(a - m).sum(1, keepdims=True)))[:, 0]


def main():
    cfg = _p8.load_config()
    log = _p8.get_logger("p8_06_stage1b")
    bs = cfg["bootstrap"]
    out = _p8.P8_ROOT / "results" / "stage1b"
    cache = out / "train_counts"
    cache.mkdir(parents=True, exist_ok=True)
    s1 = pd.read_csv(_p8.P8_ROOT / "results" / "stage1" / "per_run.csv")
    sib = _p8.load_json(_p8.P8_ROOT / "results" / "stage1" / "siblings.json")["siblings"]
    names = _p8.load_json(cfg["_bases"] / _p8.run_name("trace_moe", "ARP_Spoofing", 42) / "metrics.json")["hierarchy"]["classes"]["label19"]
    t0 = time.time()
    rows = []
    for _, r in s1.iterrows():
        att, sd, m = r.attack, int(r.seed), r.model
        cnt = train_counts(cfg, att, sd, len(names), cache).astype(np.float64)
        rc = _p8.load_json(cfg["_bases"] / _p8.run_name(m, att, sd, cfg["T"]) / "config.json")
        tau = float(rc["loss"].get("tau", 1.0))
        lp = tau * np.log(np.maximum(cnt, 1.0) / np.maximum(cnt, 1.0).sum())
        ex = np.load(cfg["_export"] / f"{_p8.run_name(m, att, sd, cfg['T'])}.npz")
        z = ex["logits19"].astype(np.float64)
        y = ex["y19"].astype(np.int64)
        hid = int(ex["hid"])
        assert cnt[hid] == 0, f"held-out class has training windows: {att} seed {sd}"
        e_raw = lse(z)
        assert np.abs(e_raw - ex["energy"].astype(np.float64)).max() < 1e-2, "recomputed energy differs from export"
        e_pc = lse(z + lp[None, :])
        unk = y == hid
        s = sib[att]["sibling_index"]
        sel = unk | (y == s)
        rows.append({"model": m, "attack": att, "seed": sd, "flood": att in cfg["flood_attacks"],
                     "A_pool_raw": _p8.auroc(unk, -e_raw), "A_pool_pc": _p8.auroc(unk, -e_pc),
                     "A_sib_raw": _p8.auroc(unk[sel], -e_raw[sel]), "A_sib_pc": _p8.auroc(unk[sel], -e_pc[sel]),
                     "FPR95_pc": _p8.fpr_at_95tpr(unk, -e_pc), "tau": tau})
        log.info(f"{m} {att} s{sd}: pool raw {rows[-1]['A_pool_raw']:.4f} pc {rows[-1]['A_pool_pc']:.4f} | "
                 f"sib raw {rows[-1]['A_sib_raw']:.4f} pc {rows[-1]['A_sib_pc']:.4f}")
    df = pd.DataFrame(rows)
    df["pc_effect"] = df["A_pool_pc"] - df["A_pool_raw"]
    df.to_csv(out / "per_run.csv", index=False)
    hyp = []
    for m in cfg["models"]:
        g = df[(df.model == m) & df.flood].groupby("seed")["pc_effect"].mean().sort_index()
        mu, lo, hi = _p8.bootstrap_seed_mean(g.to_numpy(), bs["n"], bs["rng_seed"], bs["ci"])
        hyp.append({"hypothesis": "H7", "model": m, "mean": mu, "lo": lo, "hi": hi,
                    "seeds_positive": int((g > 0).sum()), "verdict": _p8.verdict_increase(mu, lo, hi, 0.05)})
        g = df[(df.model == m) & ~df.flood].groupby("seed")["pc_effect"].mean().sort_index()
        mu, lo, hi = _p8.bootstrap_seed_mean(g.to_numpy(), bs["n"], bs["rng_seed"], bs["ci"])
        hyp.append({"hypothesis": "H8", "model": m, "mean": mu, "lo": lo, "hi": hi,
                    "seeds_positive": int((g > -0.05).sum()),
                    "verdict": "SUPPORTED (no loss beyond -0.05)" if lo > -0.05 else "NOT SUPPORTED"})
    hyp = pd.DataFrame(hyp)
    hyp.to_csv(out / "hypotheses.csv", index=False)
    ab = pd.read_csv(_p8.P8_ROOT / "results" / "stage1_exploratory" / "absorber_energy_per_run.csv")
    mrg = ab.merge(df[["model", "attack", "seed", "A_pool_pc"]], on=["model", "attack", "seed"])
    e1b = {"spearman_raw": float(spearmanr(mrg.absorber_val_pct, mrg.A_pool_raw)[0]),
           "spearman_pc": float(spearmanr(mrg.absorber_val_pct, mrg.A_pool_pc)[0]), "n_runs": len(mrg)}
    agg = df.groupby(["model", "attack"])[["A_pool_raw", "A_pool_pc", "A_sib_raw", "A_sib_pc"]].mean().round(4)
    txt = ["# Stage 1b: prior-corrected energy (protocol v1)", "", hyp.to_markdown(index=False, floatfmt=".4f"), "",
           f"E1b (descriptive): Spearman absorber percentile vs AUROC raw {e1b['spearman_raw']:.3f}, prior-corrected {e1b['spearman_pc']:.3f} ({e1b['n_runs']} runs)", "",
           agg.to_markdown()]
    (out / "summary.md").write_text("\n".join(txt), encoding="utf-8")
    _p8.save_json({"e1b": e1b, "script_sha256": _p8.file_sha256(__file__), "config_sha256": cfg["_sha256"],
                   "versions": _p8.versions(), "seconds": round(time.time() - t0, 1)}, out / "provenance.json")
    print("\n".join(txt))


if __name__ == "__main__":
    main()
