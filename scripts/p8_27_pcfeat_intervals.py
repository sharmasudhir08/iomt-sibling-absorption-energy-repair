"""p8_27 Paired per-class minus global detection for the saved detectors (arm base), with the seed bootstrap of the main paper. EXPLORATORY; reads E9 per_cell.csv only.
  python -I scripts\\p8_27_pcfeat_intervals.py     Output: E9_perclass_feature/paired_intervals.csv"""
import sys
from pathlib import Path
import pandas as pd

P8 = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(P8 / "scripts"))
import _p8  # noqa: E402

E9 = P8 / "results/saved_artifact_analyses_20261201/POSTHOC2/E9_perclass_feature"
d = pd.read_csv(E9 / "per_cell.csv"); d = d[d.arm == "base"]
bs = _p8.load_config(None)["bootstrap"]
FL = ["TCP_IP-DoS-UDP", "MQTT-DDoS-Publish_Flood"]
out = []
for (m, sc, b), g in d.groupby(["model", "score", "budget"]):
    for scope, atts in (("DoS-UDP", FL[:1]), ("MQTT-DDoS-Pub", FL[1:]), ("other three", None)):
        s = g[g.attack.isin(atts)] if atts else g[~g.attack.isin(FL)]
        w = s.groupby(["seed", "rule"]).DR.mean().unstack()
        x = (w["perclass_true"] - w["global_benign"]).to_numpy()
        mu, lo, hi = _p8.bootstrap_seed_mean(x, bs["n"], bs["rng_seed"], bs["ci"])
        out.append({"model": m, "score": sc, "budget": b, "scope": scope, "mean_diff": mu, "lo": lo, "hi": hi, "seeds_positive": int((x > 0).sum())})
r = pd.DataFrame(out); r.to_csv(E9 / "paired_intervals.csv", index=False)
print(r[r.score != "energy"].round(3).to_string(index=False))
