"""p8_05 EXPLORATORY (post hoc, noticed after Stage 1 on 30 Nov 2026): does the energy level of the class that absorbs
an unseen attack predict the energy-score AUROC?

For each of the 75 saved the earlier study runs:
  absorber      = known class that receives most held-out test windows in THAT run
  absorber_pct  = median percentile of the absorber's validation energies within all known validation energies
                  (validation windows only; no held-out data used to compute the level)
  A_pool_raw    = Stage 1 pooled energy AUROC
Spearman correlation (per model and pooled) with a bootstrap over runs. Writes results/stage1_exploratory/.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _p8  # noqa: E402
from p8_01_stage1_decompose import load_run  # noqa: E402

cfg = _p8.load_config()
out = _p8.P8_ROOT / "results" / "stage1_exploratory"
out.mkdir(parents=True, exist_ok=True)
s1 = pd.read_csv(_p8.P8_ROOT / "results" / "stage1" / "per_run.csv")
names = _p8.load_json(cfg["_bases"] / _p8.run_name("trace_moe", "ARP_Spoofing", 42) / "metrics.json")["hierarchy"]["classes"]["label19"]
rows = []
for _, r in s1.iterrows():
    d = load_run(cfg, r.model, r.attack, int(r.seed))
    unk = d["y"] == d["hid"]
    cnt = np.bincount(d["pred"][unk], minlength=len(names))
    cnt[d["hid"]] = -1
    ab = int(cnt.argmax())
    allv = np.sort(d["val_e"])
    ev = d["val_e"][d["val_pred"] == ab]
    pct = float(np.median(np.searchsorted(allv, ev, side="right") / len(allv))) if len(ev) else float("nan")
    rows.append({"model": r.model, "attack": r.attack, "seed": int(r.seed), "absorber": names[ab],
                 "absorbed_share": float(cnt[ab] / unk.sum()), "absorber_val_pct": pct, "A_pool_raw": r.A_pool_raw,
                 "A_sib_raw": r.A_sib_raw})
df = pd.DataFrame(rows)
df.to_csv(out / "absorber_energy_per_run.csv", index=False)
rng = np.random.default_rng(42)
res = []
for grp, g in [("all", df)] + list(df.groupby("model")):
    g = g.dropna(subset=["absorber_val_pct"])
    rho = spearmanr(g.absorber_val_pct, g.A_pool_raw)[0]
    bs = []
    for _ in range(10000):
        i = rng.integers(0, len(g), len(g))
        bs.append(spearmanr(g.absorber_val_pct.to_numpy()[i], g.A_pool_raw.to_numpy()[i])[0])
    res.append({"group": grp, "n_runs": len(g), "spearman": rho, "lo": float(np.nanquantile(bs, 0.025)),
                "hi": float(np.nanquantile(bs, 0.975))})
res = pd.DataFrame(res)
res.to_csv(out / "spearman.csv", index=False)
txt = ["# EXPLORATORY (post hoc): absorber energy level vs energy-score AUROC", "",
       "Pattern noticed after Stage 1; not a pre-specified test. Bootstrap over runs (runs are not independent: "
       "5 seeds x 5 attacks x 3 models), so intervals are optimistic.", "",
       res.to_markdown(index=False, floatfmt=".3f"), "",
       df.groupby(["model", "attack"])[["absorber_val_pct", "A_pool_raw", "absorbed_share"]].mean().round(3).to_markdown()]
(out / "summary.md").write_text("\n".join(txt), encoding="utf-8")
print("\n".join(txt))
