"""p8_00 CPU unit tests of the Paper 8 helpers (no data, no GPU)."""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _p8  # noqa: E402

fails = []


def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        fails.append(name)


# AUROC: perfect, inverted, ties = 0.5
y = np.array([0, 0, 0, 1, 1])
check("auroc perfect", _p8.auroc(y, [0, 1, 2, 3, 4]) == 1.0)
check("auroc inverted", _p8.auroc(y, [4, 3, 2, 1, 0]) == 0.0)
check("auroc all ties = 0.5", _p8.auroc(y, [1, 1, 1, 1, 1]) == 0.5)
check("auroc single class = nan", np.isnan(_p8.auroc(np.zeros(4), [1, 2, 3, 4])))

# normalisation: class-specific shift removed
rng = np.random.default_rng(0)
val_pred = np.r_[np.zeros(500, int), np.ones(500, int)]
val_e = np.r_[rng.normal(5, 1, 500), rng.normal(30, 1, 500)]
st = _p8.class_stats(val_e, val_pred, 3, 30)
check("class 2 falls back to global", st[2]["fallback"] and not st[0]["fallback"])
e = np.array([5.0, 30.0, 6.0, 31.0])
p = np.array([0, 1, 0, 1])
z, pct = _p8.normalised_scores(e, p, st)
check("z equalises class means", abs(z[0] - z[1]) < 0.3 and abs(z[2] - z[3]) < 0.3)
check("pct within [-1, 0]", (pct <= 0).all() and (pct >= -1).all())
# a known class with low energy no longer looks unknown after z
y2 = np.r_[np.zeros(1000, int), np.ones(200, int)]
pred2 = np.r_[np.zeros(500, int), np.ones(500, int), np.ones(200, int)]
e2 = np.r_[rng.normal(5, 1, 500), rng.normal(30, 1, 500), rng.normal(29, 1, 200)]
raw_a = _p8.auroc(y2 == 1, -e2)
z2, _ = _p8.normalised_scores(e2, pred2, st)
check("z removes cross-class scale (synthetic)", _p8.auroc(y2 == 1, z2) > raw_a + 0.2)

# components on a synthetic run
y3 = np.r_[np.zeros(300, int), np.ones(300, int), np.full(100, 2)]
pred3 = np.r_[np.zeros(300, int), np.ones(400, int)]
e3 = np.r_[rng.normal(5, 1, 300), rng.normal(30, 1, 300), rng.normal(30, 1, 100)]
c = _p8.components(y3, e3, pred3, val_e, val_pred, hid=2, sib=1, n_classes=3, min_n=30)
check("components: absorbed = 1", c["absorbed_by_sibling"] == 1.0)
check("components: A_sib about 0.5", 0.35 < c["A_sib_raw"] < 0.65)

# bootstrap and verdicts
mu, lo, hi = _p8.bootstrap_seed_mean([0.1, 0.12, 0.09, 0.11, 0.1], 2000, 42)
check("bootstrap mean", abs(mu - 0.104) < 1e-9 and lo <= mu <= hi)
check("verdict supported", _p8.verdict_increase(0.1, 0.05, 0.15, 0.05) == "SUPPORTED")
check("verdict equivalent", _p8.verdict_increase(0.0, -0.01, 0.01, 0.05) == "NOT SUPPORTED (equivalent)")
check("verdict opposite", _p8.verdict_increase(-0.2, -0.3, -0.1, 0.05) == "NOT SUPPORTED (opposite)")
check("verdict inconclusive", _p8.verdict_increase(0.03, -0.1, 0.2, 0.05) == "INCONCLUSIVE")
check("h2 supported", _p8.verdict_h2(0.4, 0.3, 0.55, 0.6, 0.7, 0.7) == "SUPPORTED")
check("h2 not supported", _p8.verdict_h2(0.8, 0.75, 0.85, 0.6, 0.7, 0.7) == "NOT SUPPORTED")
check("noninferior", _p8.verdict_noninferior(-0.005, 0.01).startswith("SUPPORTED"))

# families: held-out never appears
names = ['ARP_Spoofing', 'Benign', 'MQTT-DDoS-Connect_Flood', 'MQTT-DDoS-Publish_Flood', 'MQTT-DoS-Connect_Flood',
         'MQTT-DoS-Publish_Flood', 'MQTT-Malformed_Data', 'Recon-OS_Scan', 'Recon-Ping_Sweep', 'Recon-Port_Scan',
         'Recon-VulScan', 'TCP_IP-DDoS-ICMP', 'TCP_IP-DDoS-SYN', 'TCP_IP-DDoS-TCP', 'TCP_IP-DDoS-UDP', 'TCP_IP-DoS-ICMP',
         'TCP_IP-DoS-SYN', 'TCP_IP-DoS-TCP', 'TCP_IP-DoS-UDP']
parent = [1, 0, 3, 3, 3, 3, 3, 2, 2, 2, 2, 5, 5, 5, 5, 4, 4, 4, 4]
cats = ['Benign', 'Spoofing', 'Recon', 'MQTT', 'DoS', 'DDoS']
cfg = _p8.load_config()
fam = cfg["stage2"]["family"]
pairs = _p8.family_pairs(names, parent, cats, "TCP_IP-DoS-UDP", fam)
flat = {i for pr in pairs for i in pr}
check("held-out not in any pair", 18 not in flat)
check("Benign and ARP not in any pair", 0 not in flat and 1 not in flat)
check("DoS-TCP/DDoS-TCP protocol pair present", (17, 13) in pairs and (13, 17) in pairs)
check("DDoS-UDP still has partners", any(a == 14 for a, _ in pairs))

# outlier synthesis
xa, xb = np.ones((2, 16, 45), np.float32), np.zeros((2, 16, 45), np.float32)
x = _p8.extrapolate(xa, xb, np.array([0.5, 1.0]), 10.0)
check("extrapolate numpy", np.allclose(x[0], 1.5) and np.allclose(x[1], 2.0))
import torch  # noqa: E402
xt = _p8.extrapolate(torch.ones(2, 16, 45), torch.zeros(2, 16, 45), torch.tensor([0.5, 20.0]), 10.0)
check("extrapolate torch + clip", torch.allclose(xt[0], torch.full((16, 45), 1.5)) and float(xt[1].max()) == 10.0)
center, scale = np.zeros(45), np.full(45, 2.0)
xr = rng.normal(0, 1, (3, 16, 45)).astype(np.float32)
same = _p8.rescale_rates(xr, np.ones(3), [3, 4, 5], [38], center, scale, 10.0)
check("rescale s=1 is identity", np.allclose(same, np.clip(xr, -10, 10), atol=1e-6))
dbl = _p8.rescale_rates(np.ones((1, 16, 45), np.float32), np.array([2.0]), [3], [38], center, scale, 10.0)
check("rescale rate x2 (raw 2 -> 4 -> z 2)", np.allclose(dbl[0, :, 3], 2.0) and np.allclose(dbl[0, :, 38], 0.5))
dt = _p8.rescale_rates(torch.ones(1, 16, 45), torch.tensor([2.0]), [3], [38], center, scale, 10.0)
check("rescale torch matches numpy", np.allclose(dt.numpy(), dbl))
s = _p8.sample_scale(rng, 10000, [[0.25, 0.5], [2, 4]])
check("scale ranges", ((s >= 0.25) & (s <= 0.5) | (s >= 2) & (s <= 4)).all())

# margin loss
m_in, m_out = torch.tensor([5.0, 5.0]), torch.tensor([1.0, 1.0])
L, li, lo = _p8.energy_margin_loss(torch.tensor([6.0, 7.0]), torch.tensor([0, 1]), torch.tensor([0.0]), torch.tensor([0]), m_in, m_out)
check("margin loss zero when satisfied", float(L) == 0.0)
L, li, lo = _p8.energy_margin_loss(torch.tensor([3.0]), torch.tensor([0]), torch.tensor([4.0]), torch.tensor([1]), m_in, m_out)
check("margin loss value (2^2 + 3^2)", abs(float(L) - 13.0) < 1e-6)
mi, mo, fb = _p8.margins_from_val(np.r_[np.arange(100.0), np.arange(10.0)], np.r_[np.zeros(100, int), np.ones(10, int)],
                                  3, 10, 1, 2.0, 30)
check("margins: per class and fallback", abs(mi[0] - 9.9) < 1e-4 and 1 in fb and 2 in fb)

# NPOS-style outliers (arm P, plan v8): outliers lie farther from ID data than ID points themselves
gen = torch.Generator().manual_seed(0)
H = torch.cat([torch.randn(300, 8) + 5, torch.randn(300, 8) - 5])
Cc = torch.cat([torch.zeros(300, dtype=torch.long), torch.ones(300, dtype=torch.long)])
pool, pc = _p8.npos_outliers(H, Cc, k=10, n_boundary=20, sigma_scale=0.5, n_cand=400, keep_frac=0.05, generator=gen)
check("npos pool size and classes", pool.shape == (40, 8) and set(pc.tolist()) == {0, 1})
d_out = _p8.knn_distance(pool, H, 10).mean()
d_in = _p8.knn_distance(H, H, 10, exclude_self=True).mean()
check("npos outliers farther than ID points", float(d_out) > float(d_in))

# amendment 4: floods-only restriction of family pairs
fp = _p8.family_pairs(names, parent, cats, "TCP_IP-DoS-UDP", fam)
fl_idx = [names.index(n) for n in fam["flood_classes"] if n != "TCP_IP-DoS-UDP"]
rp = _p8.restrict_pairs(fp, fl_idx)
check("floods-only pairs exclude Malformed (6) and Recon (7-10)",
      len(rp) > 0 and all(a not in (6, 7, 8, 9, 10) and b not in (6, 7, 8, 9, 10) for a, b in rp))
check("floods-only keeps DoS-TCP/DDoS-TCP", (17, 13) in rp)

print(f"\n{len(fails)} failure(s)")
sys.exit(1 if fails else 0)
