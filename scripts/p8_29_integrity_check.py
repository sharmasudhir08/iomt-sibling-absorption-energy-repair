"""p8_29 Integrity check of the finished runs (3 Dec 2026; read-only, CPU): can the seed-to-seed variation come from a script or bookkeeping bug?
  python -I scripts\\p8_29_integrity_check.py     Output: logs/INTEGRITY_CHECK_20261203.txt"""
import hashlib, json, re, sys, collections
from pathlib import Path
import numpy as np
from sklearn.metrics import roc_auc_score

P8 = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(P8 / "scripts"))
import _p8  # noqa: E402

CFG = _p8.load_config()
LOG = []


def say(s):
    print(s, flush=True); LOG.append(s)


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


names = _p8.load_json(CFG["_bases"] / _p8.run_name("trace_moe", "ARP_Spoofing", 42, CFG["T"]) / "metrics.json")["hierarchy"]["classes"]["label19"]
runs = sorted((P8 / "runs" / "final").glob("*/*/metrics.json"))
runs = [r for r in runs if r.parent.name in ("base", "N", "G", "P", "F2")]
say(f"cells checked in runs/final: {len(runs)}")
bad_id, bad_base, bad_auc, dup, codes, cfgs, eval_sets = [], [], [], collections.defaultdict(list), collections.Counter(), collections.Counter(), collections.defaultdict(set)
base_sha, maxd = {}, 0.0
for f in runs:
    m = json.loads(f.read_text(encoding="utf-8")); arm, name = f.parent.name, f.parent.parent.name
    mm = re.match(r"(\w+?)_loao_T16_(.+)_seed(\d+)$", name)
    model, att, seed = mm.group(1), mm.group(2), int(mm.group(3))
    if (m.get("model"), m.get("attack"), int(m.get("seed")), m.get("arm")) != (model, att, seed, arm):
        bad_id.append(f"{name}/{arm}")
    codes[(m.get("script_sha256", "")[:8], m.get("helpers_sha256", "")[:8])] += 1
    cfgs[m.get("config_sha256", "")[:8]] += 1
    if name not in base_sha:
        base_sha[name] = sha(CFG["_bases"] / name / "model.pt")
    if m.get("base_model_sha256") != base_sha[name]:
        bad_base.append(f"{name}/{arm}")
    if arm != "base":
        dup[sha(f.parent / "model.pt")].append(f"{name}/{arm}")
    z = np.load(f.parent / "scores.npz")
    y, half, e = z["test_y"].astype(int), z["test_half"], z["test_energy"].astype(np.float64)
    hid, sib = names.index(att), names.index(m["sibling"])
    ev = half == 1
    sel = ev & ((y == hid) | (y == sib))
    a = roc_auc_score((y[sel] == hid).astype(int), -e[sel])
    ref = m["halves"]["eval"]["A_sib_raw"]
    maxd = max(maxd, abs(a - ref))
    if abs(a - ref) > 1e-3:
        bad_auc.append(f"{name}/{arm}: recomputed {a:.4f} stored {ref:.4f}")
    eval_sets[(model, att)].add((int((ev & (y == hid)).sum()), int((ev & (y == sib)).sum())))
say(f"folder name vs recorded model/attack/seed/arm mismatches: {len(bad_id)} {bad_id[:3]}")
say(f"base-model SHA-256 mismatches (arm used another seed's or attack's base): {len(bad_base)} {bad_base[:3]}")
say(f"distinct base models: {len(set(base_sha.values()))} of {len(base_sha)} runs")
d = [v for v in dup.values() if len(v) > 1]
say(f"fine-tuned model files that are byte-identical across cells: {len(d)} {d[:2]}")
say(f"script/helper versions used (sha prefix: cells): {dict(codes)}")
say(f"config versions used: {dict(cfgs)}")
say(f"independent recomputation of within-sibling AUROC (evaluation half) from scores.npz: max |difference| {maxd:.2e}; cells above 0.001: {len(bad_auc)} {bad_auc[:3]}")
v = {k: v for k, v in eval_sets.items() if len(v) > 1}
say(f"evaluation-set size differs between seeds or arms for the same attack: {len(v)} of {len(eval_sets)} model-attack pairs {list(v.items())[:2]}")
# exploration (seed 42) against final: the repeated units behind the sentence 'Repeating 20 retrained seed-42 units ...'
diffs = []
for f in sorted((P8 / "runs" / "explore").glob("*/*/metrics.json")):
    arm, name = f.parent.name, f.parent.parent.name
    g = P8 / "runs" / "final" / name / arm / "metrics.json"
    if arm == "base" or not g.exists() or arm not in ("N", "G", "P", "F2"):
        continue
    x, y_ = json.loads(f.read_text(encoding="utf-8")), json.loads(g.read_text(encoding="utf-8"))
    diffs.append((name.split("T16_")[1], arm, x["A_sib_raw"], y_["A_sib_raw"], x.get("script_sha256", "")[:8], y_.get("script_sha256", "")[:8], x["history"][-1] if x.get("history") else None))
say(f"repeated seed-42 units (exploration vs final): {len(diffs)}; |change in within-sibling AUROC| > 0.1 in {sum(abs(a - b) > 0.1 for _, _, a, b, *_ in diffs)}")
for att, arm, a, b, s1, s2, _ in diffs:
    if abs(a - b) > 0.1:
        say(f"   {att} {arm}: {a:.3f} -> {b:.3f} (script {s1} vs {s2})")
say(f"script versions, exploration vs final: {sorted(set((s1, s2) for *_, s1, s2, _ in diffs))}")
(P8 / "logs" / "INTEGRITY_CHECK_20261203.txt").write_text("\n".join(LOG) + "\n", encoding="utf-8")
