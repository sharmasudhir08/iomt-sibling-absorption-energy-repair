"""Post hoc, exploratory (1 Dec 2026): is the absorber-energy relation specific to the energy score?
Reads only saved files: Paper 8 stage1_exploratory/absorber_energy_per_run.csv (absorber validation-energy percentile,
75 saved the earlier study runs) and the earlier study T3/per_run_feature_scores.csv (energy and kNN-50 AUROC, same 75 runs).
Spearman with a 10,000-resample bootstrap over runs. No training, no inference."""
import sys, numpy as np, pandas as pd
from scipy.stats import spearmanr
sys.stdout.reconfigure(encoding='utf-8')
R = r'earlier_study'
a = pd.read_csv(R + r'\documents_v2\Paper 8\results\stage1_exploratory\absorber_energy_per_run.csv')
f = pd.read_csv(R + r'\results_v3_paper3\p4_analyses_20261121\T3\per_run_feature_scores.csv').rename(columns={'held_out_class': 'attack'})
m = a.merge(f[['model', 'attack', 'seed', 'energy_auroc', 'knn50_auroc', 'mahalanobis_lw_auroc']], on=['model', 'attack', 'seed'])
assert len(m) == 75, len(m)
print('energy AUROC check vs Paper 8 file, max |diff|:', float((m.energy_auroc - m.A_pool_raw).abs().max()))
rng = np.random.default_rng(0)
out = []
def boot(x, y, groups=None):
    r = spearmanr(x, y).statistic
    b = [spearmanr(x[i], y[i]).statistic for i in (rng.integers(0, len(x), len(x)) for _ in range(10000))]
    return r, *np.nanpercentile(b, [2.5, 97.5])
for sub, g in [('all 75', m)] + [(k, v) for k, v in m.groupby('model')]:
    for s in ['energy_auroc', 'knn50_auroc', 'mahalanobis_lw_auroc']:
        r, lo, hi = boot(g.absorber_val_pct.to_numpy(), g[s].to_numpy())
        out.append(dict(subset=sub, score=s, n=len(g), spearman=round(r, 3), lo=round(lo, 3), hi=round(hi, 3)))
o = pd.DataFrame(out); print(o.to_string(index=False))
fl = m[m.attack.isin(['TCP_IP-DoS-UDP', 'MQTT-DDoS-Publish_Flood'])]
t = fl.groupby(['model', 'attack'])[['absorber_val_pct', 'energy_auroc', 'knn50_auroc', 'mahalanobis_lw_auroc']].mean().round(3)
print(t.to_string())
o.to_csv(R + r'\documents_v2\Paper 8\results\stage1_exploratory\knn_vs_absorber\spearman.csv', index=False)
t.to_csv(R + r'\documents_v2\Paper 8\results\stage1_exploratory\knn_vs_absorber\floods_mean.csv')
