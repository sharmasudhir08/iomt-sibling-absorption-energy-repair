"""p8_18 NNGuide-style energy x neighbor score. EXPLORATORY, CPU only, reads the archive
P8_full_arrays (Tier B arrays saved by p8_12_embeddings.py --save-full-only) and the saved models' final 19-class layer. No training, no GPU.
  python -I scripts\\p8_18_nnguide.py --threads 4 [--only trace_moe_loao_T16_TCP_IP-DoS-UDP_seed42] [--out-name test]
Output: results/saved_artifact_analyses_20261201/POSTHOC2/E3_nnguide/<out-name>/per_cell.csv, summary.csv, selfcheck.csv.   Runs the full set only if all 250 cells exist."""
import argparse, sys, time
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _p8  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
ARCH = Path(r"P8_full_arrays")
CFG = _p8.load_config()
P8 = _p8.P8_ROOT
ARMS = ["base", "N", "G", "P", "F2"]
MODELS = ["trace_moe", "transformer"]
ATT = ["TCP_IP-DoS-UDP", "MQTT-DDoS-Publish_Flood", "ARP_Spoofing", "Recon-VulScan", "MQTT-Malformed_Data"]
SEEDS = [42, 43, 44, 45, 46]
BANK_FRAC, RNG = 0.10, 42


def auroc(pos_scores, neg_scores):
    from sklearn.metrics import roc_auc_score
    y = np.r_[np.ones(len(pos_scores)), np.zeros(len(neg_scores))]
    return float(roc_auc_score(y, np.r_[pos_scores, neg_scores]))


def head_params(name, arm):
    import torch
    base = CFG["_bases"] / name / "model.pt"
    mp = base if arm == "base" else P8 / "runs" / "final" / name / arm / "model.pt"
    sd = torch.load(mp, map_location="cpu", weights_only=True)
    return sd["heads.heads.label19.weight"].float(), sd["heads.heads.label19.bias"].float()


def energy_from_h(H, W, b, chunk=50000):
    import torch
    out = []
    for i in range(0, len(H), chunk):
        out.append(torch.logsumexp(torch.as_tensor(H[i:i + chunk]).float() @ W.T + b, dim=1))
    return torch.cat(out).numpy().astype(np.float64)


def guidance(Q, Zb, Sb, k, chunk=2048):
    """G(x) = mean over the k bank windows with the largest S_i * cos(z_i, z) of that product (Algorithm 1 of the paper)."""
    import torch
    Qn = torch.nn.functional.normalize(torch.as_tensor(Q).float(), dim=1)
    Zn = torch.nn.functional.normalize(torch.as_tensor(Zb).float(), dim=1) * torch.as_tensor(Sb).float()[:, None]
    g = []
    for i in range(0, len(Qn), chunk):
        g.append((Qn[i:i + chunk] @ Zn.T).topk(k, dim=1).values.mean(1))
    return torch.cat(g).numpy().astype(np.float64)


def run_cell(name, arm, k_list):
    z = np.load(ARCH / f"{name}_{arm}.npz", allow_pickle=True)
    Ht, Et, Hv, Ev, Hb = z["H_test"], z["E_test"].astype(np.float64), z["H_val"], z["E_val"].astype(np.float64), z["H_bank"]
    n1, n2, n3, nq = [int(x) for x in z["group_bounds"]]
    W, b = head_params(name, arm)
    Et_re, Ev_re, Sb = energy_from_h(Ht, W, b), energy_from_h(Hv, W, b), energy_from_h(Hb, W, b)
    sel = np.sort(np.random.default_rng(RNG).choice(len(Hb), int(BANK_FRAC * len(Hb)), replace=False))
    Zb, Sbs = Hb[sel], Sb[sel]
    chk = {"med_abs_dE_test": float(np.median(np.abs(Et_re - Et))), "p99_abs_dE_test": float(np.percentile(np.abs(Et_re - Et), 99)),
           "frac_bank_S_le_0": float((Sbs <= 0).mean()), "frac_test_S_le_0": float((Et <= 0).mean())}
    sel_k = np.r_[np.arange(n1), np.arange(n3, nq)]
    sel_s = np.arange(n2)
    scores = {"energy": (-Et, -Ev), "knn50": (z["knn_test"].astype(np.float64), z["knn_val"].astype(np.float64)),
              "maha": (z["maha_test"].astype(np.float64), z["maha_val"].astype(np.float64))}
    for k in k_list:
        Gt, Gv = guidance(Ht, Zb, Sbs, k), guidance(Hv, Zb, Sbs, k)
        scores[f"nnguide_k{k}"] = (-(Et * Gt), -(Ev * Gv))     # unfamiliarity = -S_NNGuide, S_base from the SAVED energy (float32 as in Tier B)
    rows = []
    for sname, (st, sv) in scores.items():
        r = {"cell": f"{name}|{arm}", "score": sname,
             "A_pool": auroc(st[:n1], st[sel_k][n1:]) if False else auroc(st[:n1], st[n3:nq]),
             "A_sib": auroc(st[:n1], st[n1:n2])}
        for bud in (0.01, 0.05):
            thr = float(np.quantile(sv, 1 - bud))
            r[f"DR_b{bud}"] = float((st[:n1] > thr).mean()); r[f"AR_b{bud}"] = float((st[n2:n3] > thr).mean())
        rows.append(r)
    return rows, chk


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--threads", type=int, default=4)
    ap.add_argument("--only", default=None, help="run name, e.g. trace_moe_loao_T16_TCP_IP-DoS-UDP_seed42 (test mode)")
    ap.add_argument("--out-name", default="full")
    a = ap.parse_args()
    import torch
    torch.set_num_threads(a.threads)
    out = P8 / "results" / "saved_artifact_analyses_20261201" / "POSTHOC2" / "E3_nnguide" / a.out_name
    out.mkdir(parents=True, exist_ok=True)
    names = [a.only] if a.only else [_p8.run_name(m, t, s, CFG["T"]) for m in MODELS for t in ATT for s in SEEDS]
    miss = [f"{n}_{arm}" for n in names for arm in ARMS if not (ARCH / f"{n}_{arm}.npz").exists()]
    if miss:
        raise SystemExit(f"STOP: {len(miss)} archive cells missing (uniform design: no partial run), e.g. {miss[:3]}")
    rows, chks, t0 = [], [], time.time()
    for n in names:
        for arm in ARMS:
            r, c = run_cell(n, arm, (10, 50))
            m = n.split("_loao")[0]; att = n.split("T16_")[1].rsplit("_seed", 1)[0]; seed = int(n.rsplit("seed", 1)[1])
            for x in r:
                rows.append({"model": m, "attack": att, "seed": seed, "arm": arm, **x})
            chks.append({"model": m, "attack": att, "seed": seed, "arm": arm, **c})
        print(f"{n} done {time.time() - t0:.0f}s", flush=True)
    d = pd.DataFrame(rows); d.to_csv(out / "per_cell.csv", index=False)
    pd.DataFrame(chks).to_csv(out / "selfcheck.csv", index=False)
    d.groupby(["model", "attack", "score"])[["A_pool", "A_sib", "DR_b0.01", "AR_b0.01", "DR_b0.05", "AR_b0.05"]].mean().round(4).to_csv(out / "summary.csv")
    print(d.groupby(["model", "score"])[["A_pool", "A_sib", "DR_b0.01", "DR_b0.05"]].mean().round(3).to_string())
    print(pd.DataFrame(chks)[["med_abs_dE_test", "p99_abs_dE_test", "frac_bank_S_le_0"]].describe().round(5).to_string())


main()
