"""p8_10 Tier A analyses on SAVED artifacts (plan: Paper8_Plan_SavedArtifact_Analyses_20261201.md).

CPU only, read-only on runs/. No training, no inference, no change to Protocol v2.1, hypotheses or verdicts.
Each item writes to results/saved_artifact_analyses_20261201/<ID>/ with a provenance.json.
Labels: presentation | robustness | exploratory (post hoc, descriptive).

  python -I scripts\\p8_10_saved_analyses.py --only all        (or e.g. --only A1,A4)
"""
import argparse
import glob
import hashlib
import json
import os
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr
from sklearn.metrics import f1_score, roc_auc_score

sys.stdout.reconfigure(encoding="utf-8")
P8 = Path(__file__).resolve().parents[1]
RUNS = P8 / "runs" / "final"
OUT = P8 / "results" / "saved_artifact_analyses_20261201"
EVAL = P8 / "results" / "stage2" / "final_eval"
FULL = P8 / "results" / "stage2" / "final"
CFG_T3 = Path(r"earlier_study\results_v3_paper3\p4_analyses_20261121\T3\per_run_feature_scores.csv")
ARMS = ["base", "N", "G", "P", "F2"]
MODELS = ["trace_moe", "transformer"]
ATTACKS = ["TCP_IP-DoS-UDP", "MQTT-DDoS-Publish_Flood", "ARP_Spoofing", "Recon-VulScan", "MQTT-Malformed_Data"]
FLOOD = ATTACKS[:2]
BENIGN_GROUP = ATTACKS[2:]
SEEDS = [42, 43, 44, 45, 46]
NAMES = sorted(["ARP_Spoofing", "Benign", "MQTT-DDoS-Connect_Flood", "MQTT-DDoS-Publish_Flood", "MQTT-DoS-Connect_Flood",
                "MQTT-DoS-Publish_Flood", "MQTT-Malformed_Data", "Recon-OS_Scan", "Recon-Ping_Sweep", "Recon-Port_Scan",
                "Recon-VulScan", "TCP_IP-DDoS-ICMP", "TCP_IP-DDoS-SYN", "TCP_IP-DDoS-TCP", "TCP_IP-DDoS-UDP",
                "TCP_IP-DoS-ICMP", "TCP_IP-DoS-SYN", "TCP_IP-DoS-TCP", "TCP_IP-DoS-UDP"])
IDX = {n: i for i, n in enumerate(NAMES)}
BENIGN = IDX["Benign"]
RNG_SEED = 20261201
NB = 10000


def check_names():
    sib = json.load(open(P8 / "results" / "stage1" / "siblings.json", encoding="utf-8"))["siblings"]
    for att, d in sib.items():
        assert IDX[att] == d["held_out_index"], (att, IDX[att], d["held_out_index"])
        assert IDX[d["sibling"]] == d["sibling_index"], (d["sibling"], d["sibling_index"])


def out_dir(item):
    d = OUT / item
    d.mkdir(parents=True, exist_ok=True)
    return d


def provenance(item, label, inputs, note=""):
    me = Path(__file__)
    json.dump({"item": item, "label": label, "inputs": inputs, "note": note,
               "script": str(me), "script_sha256": hashlib.sha256(me.read_bytes()).hexdigest(),
               "time": time.strftime("%Y-%m-%dT%H:%M:%S"), "python": sys.version.split()[0],
               "numpy": np.__version__, "pandas": pd.__version__},
              open(out_dir(item) / "provenance.json", "w", encoding="utf-8"), indent=1)


def run_name(m, a, s):
    return f"{m}_loao_T16_{a}_seed{s}"


def load_scores(m, a, s, arm):
    z = np.load(RUNS / run_name(m, a, s) / arm / "scores.npz")
    return {k: z[k] for k in z.files}


def per_arm(full=False):
    return pd.read_csv((FULL if full else EVAL) / "per_arm.csv")


def boot_mean(x, rng):
    x = np.asarray(x, float)
    b = x[rng.integers(0, len(x), (NB, len(x)))].mean(1)
    return float(x.mean()), float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5))


def four_tier(mean, lo, hi, delta):
    """Protocol rule as in Methods: supported if mean >= delta and lo > 0; equivalent if lo > -delta and hi < delta;
    opposite if hi < 0; else inconclusive."""
    if mean >= delta and lo > 0:
        return "SUPPORTED"
    if lo > -delta and hi < delta:
        return "EQUIVALENT"
    if hi < 0:
        return "NOT SUPPORTED (opposite)"
    return "INCONCLUSIVE"


# ----------------------------------------------------------------------------------------------------------------- A1
def A1():
    """Per-seed within-sibling and pooled AUROC, all arms (presentation)."""
    d, df = out_dir("A1"), per_arm()
    for met in ["A_sib_raw", "A_pool_raw", "A_sib_z", "A_pool_z"]:
        t = df.pivot_table(index=["model", "attack", "seed"], columns="arm", values=met)[ARMS].round(4)
        t.to_csv(d / f"per_seed_{met}.csv")
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axes = plt.subplots(2, 5, figsize=(16, 6), sharey=True)
    for i, m in enumerate(MODELS):
        for j, a in enumerate(ATTACKS):
            ax, g = axes[i, j], df[(df.model == m) & (df.attack == a)]
            for k, arm in enumerate(ARMS):
                v = g[g.arm == arm].sort_values("seed")["A_sib_raw"].to_numpy()
                ax.scatter(np.full(len(v), k) + np.linspace(-0.15, 0.15, len(v)), v, s=14)
                ax.hlines(v.mean(), k - 0.3, k + 0.3, color="k", lw=1)
            ax.set_xticks(range(len(ARMS)), ARMS)
            ax.axhline(0.5, ls=":", color="grey", lw=0.8)
            ax.set_title(f"{m} | {a}", fontsize=8)
    axes[0, 0].set_ylabel("within-sibling AUROC (eval half)")
    axes[1, 0].set_ylabel("within-sibling AUROC (eval half)")
    fig.tight_layout()
    fig.savefig(d / "fig_per_seed_A_sib_raw.png", dpi=200)
    fig.savefig(d / "fig_per_seed_A_sib_raw.pdf")
    provenance("A1", "presentation", [str(EVAL / "per_arm.csv")], "points = seeds 42-46; bar = mean")
    print("A1 done")


# ----------------------------------------------------------------------------------------------------------------- A2
def A2():
    """Eval-half vs full-test verdict consistency (robustness)."""
    e = pd.read_csv(EVAL / "verdicts.csv")
    f = pd.read_csv(FULL / "verdicts.csv")
    k = ["hypothesis", "model", "group", "contrast", "metric"]
    m = e.merge(f, on=k, suffixes=("_eval", "_full"))
    m["same_sign"] = np.sign(m.mean_eval) == np.sign(m.mean_full)
    m["same_verdict"] = m.verdict_eval == m.verdict_full
    m[k + ["mean_eval", "lo_eval", "hi_eval", "verdict_eval", "mean_full", "lo_full", "hi_full", "verdict_full",
           "same_sign", "same_verdict"]].round(4).to_csv(out_dir("A2") / "eval_vs_full_verdicts.csv", index=False)
    provenance("A2", "robustness", [str(EVAL / "verdicts.csv"), str(FULL / "verdicts.csv")],
               "the eval half is primary (Protocol v2.1); full test is supplementary")
    print("A2 done:", int(m.same_verdict.sum()), "of", len(m), "same verdict;", int(m.same_sign.sum()), "same sign")


# ----------------------------------------------------------------------------------------------------------------- A3
def A3():
    """Seed dependence: arm result vs the saved base model of the same seed (exploratory)."""
    d, df = out_dir("A3"), per_arm()
    w = df.pivot_table(index=["model", "attack", "seed"], columns="arm", values="A_sib_raw").reset_index()
    rows = []
    for m in MODELS:
        for grp, atts in [("flood", FLOOD), ("benign", BENIGN_GROUP), ("all", ATTACKS)]:
            g = w[(w.model == m) & w.attack.isin(atts)]
            for arm in ["N", "G", "P", "F2"]:
                r1 = spearmanr(g.base, g[arm]).statistic
                r2 = spearmanr(g.base, g[arm] - g.base).statistic
                rows.append(dict(model=m, group=grp, arm=arm, n=len(g), spearman_base_vs_arm=r1,
                                 spearman_base_vs_change=r2, sd_base=g.base.std(), sd_arm=g[arm].std()))
    pd.DataFrame(rows).round(4).to_csv(d / "seed_dependence.csv", index=False)
    w.round(4).to_csv(d / "per_seed_base_and_arms_A_sib_raw.csv", index=False)
    provenance("A3", "exploratory", [str(EVAL / "per_arm.csv")], "post hoc; n = 5 seeds x attacks in group, not independent")
    print("A3 done")


# ----------------------------------------------------------------------------------------------------------------- A4
def A4():
    """Absorption shift: predicted classes of held-out windows per arm, eval half (exploratory)."""
    d, rows = out_dir("A4"), []
    for m in MODELS:
        for a in ATTACKS:
            hid = IDX[a]
            for s in SEEDS:
                for arm in ARMS:
                    z = load_scores(m, a, s, arm)
                    sel = (z["test_y"] == hid) & (z["test_half"] == 1)
                    c = np.bincount(z["test_pred"][sel].astype(np.int64), minlength=len(NAMES)) / max(sel.sum(), 1)
                    rows.append({"model": m, "attack": a, "seed": s, "arm": arm, "n": int(sel.sum()),
                                 **{NAMES[i]: c[i] for i in range(len(NAMES))}})
    df = pd.DataFrame(rows)
    df.round(5).to_csv(d / "heldout_predicted_class_shares_per_seed.csv", index=False)
    mean = df.groupby(["model", "attack", "arm"])[NAMES].mean()
    top = []
    for (m, a, arm), r in mean.iterrows():
        r = r.sort_values(ascending=False)
        top.append(dict(model=m, attack=a, arm=arm, top1=r.index[0], share1=r.iloc[0], top2=r.index[1], share2=r.iloc[1],
                        top3=r.index[2], share3=r.iloc[2], share_benign=r["Benign"]))
    pd.DataFrame(top).round(4).to_csv(d / "heldout_top3_classes_mean_over_seeds.csv", index=False)
    provenance("A4", "exploratory", ["runs/final/*/<arm>/scores.npz (test_pred, test_y, test_half)"],
               "shares of held-out eval-half windows assigned to each known class")
    print("A4 done")


# ----------------------------------------------------------------------------------------------------------------- A5
def A5():
    """Energy of held-out vs absorber vs Benign windows, eval half (presentation/exploratory). Also reproduces A_pool_raw."""
    d, rows, worst = out_dir("A5"), [], 0.0
    pa = per_arm().set_index(["model", "attack", "seed", "arm"])
    samp = {}
    rng = np.random.default_rng(RNG_SEED)
    for m in MODELS:
        for a in ATTACKS:
            hid = IDX[a]
            for s in SEEDS:
                for arm in ARMS:
                    z = load_scores(m, a, s, arm)
                    ev = z["test_half"] == 1
                    y, e, p = z["test_y"][ev], z["test_energy"][ev].astype(np.float64), z["test_pred"][ev]
                    unk = y == hid
                    auc = roc_auc_score(unk, -e)
                    worst = max(worst, abs(auc - pa.loc[(m, a, s, arm), "A_pool_raw"]))
                    ab = NAMES.index(pa.loc[(m, a, s, arm), "absorber"])
                    grp = {"heldout": unk, "absorber_true": y == ab, "benign_true": y == BENIGN}
                    r = {"model": m, "attack": a, "seed": s, "arm": arm, "absorber": NAMES[ab], "A_pool_raw_recomputed": auc}
                    for gname, mask in grp.items():
                        v = e[mask]
                        r.update({f"{gname}_q25": np.percentile(v, 25), f"{gname}_median": np.median(v),
                                  f"{gname}_q75": np.percentile(v, 75), f"{gname}_n": int(mask.sum())})
                        if (m, a) in (("trace_moe", "TCP_IP-DoS-UDP"), ("trace_moe", "ARP_Spoofing")) and arm in ("base", "G", "P"):
                            samp.setdefault((m, a, arm, gname), []).append(rng.choice(v, min(4000, len(v)), replace=False))
                    rows.append(r)
    pd.DataFrame(rows).round(4).to_csv(d / "energy_quantiles_per_seed.csv", index=False)
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    for ax, a in zip(axes, ["TCP_IP-DoS-UDP", "ARP_Spoofing"]):
        data, labels = [], []
        for arm in ("base", "G", "P"):
            for gname in ("heldout", "absorber_true", "benign_true"):
                data.append(np.concatenate(samp[("trace_moe", a, arm, gname)]))
                labels.append(f"{arm}\n{gname.split('_')[0]}")
        ax.boxplot(data, showfliers=False)
        ax.set_xticks(range(1, len(labels) + 1), labels, fontsize=7)
        ax.set_title(f"TRACE-MoE | held-out {a} (eval half, 5 seeds)", fontsize=9)
        ax.set_ylabel("energy (log-sum-exp of logits)")
    fig.tight_layout()
    fig.savefig(d / "fig_energy_groups_trace_moe.png", dpi=200)
    fig.savefig(d / "fig_energy_groups_trace_moe.pdf")
    provenance("A5", "presentation/exploratory", ["runs/final/*/<arm>/scores.npz"],
               f"self-check: max |recomputed A_pool_raw - per_arm.csv| = {worst:.2e}")
    print(f"A5 done; A_pool_raw self-check max diff {worst:.2e}")
    assert worst < 1e-3, "A_pool_raw does not reproduce; stop and inspect"


# ----------------------------------------------------------------------------------------------------------------- A6
def A6():
    """Benign alert drift: validation budget vs test Benign alert rate (presentation)."""
    s3 = pd.read_csv(EVAL / "stage3.csv")
    s3["budget"] = s3.score_budget.str.extract(r"_b([0-9.]+)").astype(float)
    s3["score"] = s3.score_budget.str.split("_").str[0]
    s3["alert_over_budget"] = s3.benign_test_alert_rate / s3.budget
    t = s3.groupby(["model", "score", "budget", "arm"]).agg(
        test_alert_mean=("benign_test_alert_rate", "mean"), test_alert_max=("benign_test_alert_rate", "max"),
        ratio_mean=("alert_over_budget", "mean"), detection_mean=("heldout_detection", "mean")).round(4)
    t.to_csv(out_dir("A6") / "alert_drift.csv")
    provenance("A6", "presentation", [str(EVAL / "stage3.csv")], "budget is set on Benign validation windows")
    print("A6 done")


# ----------------------------------------------------------------------------------------------------------------- A7
def A7():
    """Per-class known F1, base vs G and P, eval half (robustness for H4)."""
    rows = []
    for m in MODELS:
        for a in ATTACKS:
            hid = IDX[a]
            known = [i for i in range(len(NAMES)) if i != hid]
            for s in SEEDS:
                f = {}
                for arm in ("base", "N", "G", "P", "F2"):
                    z = load_scores(m, a, s, arm)
                    sel = (z["test_half"] == 1) & (z["test_y"] != hid)
                    f[arm] = f1_score(z["test_y"][sel], z["test_pred"][sel], labels=known, average=None, zero_division=0)
                for j, c in enumerate(known):
                    rows.append({"model": m, "attack": a, "seed": s, "class": NAMES[c],
                                 **{f"f1_{arm}": f[arm][j] for arm in f}})
    df = pd.DataFrame(rows)
    for arm in ("N", "G", "P", "F2"):
        df[f"d_{arm}"] = df[f"f1_{arm}"] - df["f1_base"]
    df.round(5).to_csv(out_dir("A7") / "per_class_f1_per_seed.csv", index=False)
    df.groupby(["model", "class"])[["d_N", "d_G", "d_P", "d_F2"]].mean().round(4).to_csv(out_dir("A7") / "per_class_f1_change_mean.csv")
    provenance("A7", "robustness", ["runs/final/*/<arm>/scores.npz"], "known classes = 18 classes other than the held-out one")
    print("A7 done")


# ----------------------------------------------------------------------------------------------------------------- A8
def A8():
    """Robustness: verdict recomputation (self-check), leave-one-seed-out, H5 clustered by attack, kNN jackknife."""
    d, df = out_dir("A8"), per_arm()
    v = pd.read_csv(EVAL / "verdicts.csv")
    deltas = {"H3a": 0.02, "H3b": 0.05, "H3c": 0.02, "H3d": 0.02, "H3e": 0.02}
    spec = {"H3a": ("G", "N", FLOOD), "H3b": ("G", "base", FLOOD), "H3c": ("P", "N", BENIGN_GROUP),
            "H3d": ("G", "N", BENIGN_GROUP), "H3e": ("F2", "G", FLOOD)}
    w = df.pivot_table(index=["model", "attack", "seed"], columns="arm", values="A_sib_raw").reset_index()
    rows, check = [], []
    for h, (x, ref, atts) in spec.items():
        for m in MODELS:
            g = w[(w.model == m) & w.attack.isin(atts)].copy()
            g["c"] = g[x] - g[ref]
            per_seed = g.groupby("seed").c.mean()
            mean, lo, hi = boot_mean(per_seed.to_numpy(), np.random.default_rng(RNG_SEED))
            off = v[(v.hypothesis == h) & (v.model == m)].iloc[0]
            check.append(dict(hypothesis=h, model=m, mean_recomputed=mean, mean_official=off["mean"],
                              verdict_recomputed=four_tier(mean, lo, hi, deltas[h]), verdict_official=off["verdict"]))
            for drop in SEEDS:
                ps = per_seed.drop(drop)
                mm, ll, hh = boot_mean(ps.to_numpy(), np.random.default_rng(RNG_SEED))
                rows.append(dict(hypothesis=h, model=m, dropped_seed=drop, mean=mm, lo=ll, hi=hh,
                                 verdict=four_tier(mm, ll, hh, deltas[h]), verdict_all5=off["verdict"]))
    pd.DataFrame(check).round(4).to_csv(d / "selfcheck_recomputed_vs_official.csv", index=False)
    pd.DataFrame(rows).round(4).to_csv(d / "leave_one_seed_out.csv", index=False)
    # H5 with attack-level resampling (cluster bootstrap) and leave-one-attack-out
    h5 = df[df.arm.isin(["N", "G", "P", "F2"])]
    r_all = spearmanr(h5.absorber_val_pct, h5.A_pool_raw).statistic
    rng = np.random.default_rng(RNG_SEED)
    bs = []
    for _ in range(NB):
        pick = rng.choice(ATTACKS, len(ATTACKS), replace=True)
        g = pd.concat([h5[h5.attack == a] for a in pick])
        bs.append(spearmanr(g.absorber_val_pct, g.A_pool_raw).statistic)
    jk = {a: spearmanr(h5[h5.attack != a].absorber_val_pct, h5[h5.attack != a].A_pool_raw).statistic for a in ATTACKS}
    res = {"H5_spearman_all": r_all, "n": len(h5), "cluster_bootstrap_by_attack_2.5": float(np.nanpercentile(bs, 2.5)),
           "cluster_bootstrap_by_attack_97.5": float(np.nanpercentile(bs, 97.5)), "leave_one_attack_out": jk}
    # kNN vs absorber (the earlier study saved runs): attack jackknife
    a = pd.read_csv(P8 / "results" / "stage1_exploratory" / "absorber_energy_per_run.csv")
    f = pd.read_csv(CFG_T3).rename(columns={"held_out_class": "attack"})
    mm = a.merge(f[["model", "attack", "seed", "energy_auroc", "knn50_auroc", "mahalanobis_lw_auroc"]], on=["model", "attack", "seed"])
    res["knn_vs_absorber_leave_one_attack_out"] = {
        s: {att: spearmanr(mm[mm.attack != att].absorber_val_pct, mm[mm.attack != att][s]).statistic for att in ATTACKS}
        for s in ["energy_auroc", "knn50_auroc", "mahalanobis_lw_auroc"]}
    json.dump(res, open(d / "h5_and_knn_attack_robustness.json", "w", encoding="utf-8"), indent=1, default=float)
    provenance("A8", "robustness", [str(EVAL / "per_arm.csv"), str(EVAL / "verdicts.csv"), str(CFG_T3)],
               "seed bootstrap as in p8_04 (attacks of a seed kept together); 10,000 resamples; rng seed 20261201")
    print("A8 done; recomputed vs official verdict matches:",
          sum(c["verdict_recomputed"] == c["verdict_official"] for c in check), "of", len(check))


# ----------------------------------------------------------------------------------------------------------------- A9
def A9():
    """Prior-corrected energy on the fine-tuned arms, eval half (exploratory)."""
    rows = []
    pa = per_arm().set_index(["model", "attack", "seed", "arm"])
    for m in MODELS:
        for a in ATTACKS:
            hid = IDX[a]
            for s in SEEDS:
                for arm in ARMS:
                    z = load_scores(m, a, s, arm)
                    ev = z["test_half"] == 1
                    y = z["test_y"][ev]
                    ab = NAMES.index(pa.loc[(m, a, s, arm), "absorber"])
                    unk = y == hid
                    sib = (y == ab) | unk
                    r = {"model": m, "attack": a, "seed": s, "arm": arm}
                    for nm in ("test_energy", "test_energy_pc"):
                        e = z[nm][ev].astype(np.float64)
                        r[f"A_pool_{nm[5:]}"] = roc_auc_score(unk, -e)
                        r[f"A_sib_{nm[5:]}"] = roc_auc_score(unk[sib], -e[sib])
                    rows.append(r)
    df = pd.DataFrame(rows)
    df.round(4).to_csv(out_dir("A9") / "prior_corrected_per_arm_per_seed.csv", index=False)
    df.groupby(["model", "attack", "arm"]).mean(numeric_only=True).drop(columns="seed").round(4).to_csv(out_dir("A9") / "prior_corrected_mean.csv")
    provenance("A9", "exploratory", ["runs/final/*/<arm>/scores.npz"],
               "A_sib uses the absorber of each run (per_arm.csv), held-out vs true absorber-class windows")
    print("A9 done")


# ----------------------------------------------------------------------------------------------------------------- A10
def A10():
    """GPU non-determinism: seed-42 exploration vs final, same units, dev half (presentation)."""
    rows = []
    for f in sorted(glob.glob(str(P8 / "runs" / "explore" / "*" / "*" / "metrics.json"))):
        p = Path(f)
        g = RUNS / p.parent.parent.name / p.parent.name / "metrics.json"
        if not g.exists():
            continue
        e, fi = json.load(open(f, encoding="utf-8")), json.load(open(g, encoding="utf-8"))
        he, hf = (e.get("halves") or {}).get("dev", e), (fi.get("halves") or {}).get("dev", fi)
        rows.append(dict(run=p.parent.parent.name, arm=p.parent.name,
                         A_sib_raw_explore=he.get("A_sib_raw"), A_sib_raw_final=hf.get("A_sib_raw"),
                         A_pool_raw_explore=he.get("A_pool_raw"), A_pool_raw_final=hf.get("A_pool_raw"),
                         loss_explore=(e.get("history") or [{}])[0].get("loss"), loss_final=(fi.get("history") or [{}])[0].get("loss"),
                         script_same=e.get("script_sha256") == fi.get("script_sha256"),
                         config_same=e.get("config_sha256") == fi.get("config_sha256")))
    df = pd.DataFrame(rows)
    if len(df):
        df["d_A_sib"] = df.A_sib_raw_final - df.A_sib_raw_explore
        df["d_loss"] = df.loss_final - df.loss_explore
    df.round(6).to_csv(out_dir("A10") / "explore_vs_final_dev_half.csv", index=False)
    provenance("A10", "presentation", ["runs/explore/*", "runs/final/*"],
               "same seed and data order; differences come from non-deterministic GPU kernels under AMP")
    print("A10 done;", len(df), "pairs")


# ----------------------------------------------------------------------------------------------------------------- A11
def A11():
    """Reproducibility manifest from metrics.json (presentation)."""
    rows = []
    for f in sorted(glob.glob(str(RUNS / "*" / "*" / "metrics.json"))):
        m = json.load(open(f, encoding="utf-8"))
        v = m.get("versions", {})
        rows.append(dict(run=m.get("run"), arm=m.get("arm"), model=m.get("model"), attack=m.get("attack"), seed=m.get("seed"),
                         epochs=m.get("epochs"), seconds=m.get("seconds"), peak_gpu_mb=m.get("peak_gpu_mb"),
                         script_sha256=(m.get("script_sha256") or "")[:12], config_sha256=(m.get("config_sha256") or "")[:12],
                         helpers_sha256=(m.get("helpers_sha256") or "")[:12], base_model_sha256=(m.get("base_model_sha256") or "")[:12],
                         python=v.get("python"), torch=v.get("torch"), gpu=v.get("gpu"), cpu=v.get("cpu")))
    df = pd.DataFrame(rows)
    df.to_csv(out_dir("A11") / "manifest_per_run.csv", index=False)
    s = df.groupby(["model", "arm"]).agg(runs=("run", "count"), seconds_mean=("seconds", "mean"), seconds_sum=("seconds", "sum"),
                                         peak_gpu_mb_max=("peak_gpu_mb", "max"), scripts=("script_sha256", "nunique"),
                                         configs=("config_sha256", "nunique")).round(1)
    s.to_csv(out_dir("A11") / "manifest_summary.csv")
    provenance("A11", "presentation", ["runs/final/*/*/metrics.json"], "seconds exclude data loading and window building")
    print("A11 done;", len(df), "metrics files")


ITEMS = {"A1": A1, "A2": A2, "A3": A3, "A4": A4, "A5": A5, "A6": A6, "A7": A7, "A8": A8, "A9": A9, "A10": A10, "A11": A11}

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="all")
    a = ap.parse_args()
    check_names()
    todo = list(ITEMS) if a.only == "all" else [x.strip() for x in a.only.split(",")]
    for k in todo:
        t0 = time.time()
        print(f"--- {k} start {time.strftime('%H:%M:%S')}")
        try:
            ITEMS[k]()
        except Exception as ex:   # one failing item must not stop the others; the error is printed and logged
            print(f"FAILED {k}: {type(ex).__name__}: {ex}")
        print(f"--- {k} end ({time.time() - t0:.0f}s)")
