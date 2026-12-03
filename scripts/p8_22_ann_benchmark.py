"""p8_22 ANN index versus exact kNN-50 on the ARCHIVED embeddings (CPU, one thread; needs the package faiss-cpu).
Per (model, attack, seed), arm 'base': bank = H_bank (L2-normalized), queries = the archived test-sample embeddings (held-out, absorber, Benign, known).
Exact: faiss IndexFlatL2. ANN: IndexHNSWFlat (M = 16, efConstruction = 100) with efSearch in {32, 64, 128}. Reports: index build time, memory (bank x dim x 4 bytes for the flat index; HNSW graph estimated by faiss), query time per window (median of repeats, one thread),
recall@50 of the neighbor sets, relative error of the 50th-neighbor distance, Spearman correlation of the kNN score with the exact one, and pooled and within-sibling AUROC with exact and approximate scores.
EXPLORATORY. Writes results/saved_artifact_analyses_20261201/POSTHOC2/E7_ann/.   python -I scripts\\p8_22_ann_benchmark.py [--limit-cells N]"""
import argparse, sys, time
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _p8  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
try:
    import faiss
except ImportError:
    raise SystemExit("STOP: the package faiss-cpu is not installed. Install it in the project environment (author action), then rerun.")
from scipy.stats import spearmanr
from sklearn.metrics import roc_auc_score

ARCH = Path(r"P8_full_arrays")
CFG = _p8.load_config()
OUT = _p8.P8_ROOT / "results" / "saved_artifact_analyses_20261201" / "POSTHOC2" / "E7_ann"
MODELS = ["trace_moe", "transformer"]
ATT = ["TCP_IP-DoS-UDP", "MQTT-DDoS-Publish_Flood", "ARP_Spoofing", "Recon-VulScan", "MQTT-Malformed_Data"]
SEEDS = [42, 43, 44, 45, 46]
K, NQ = 50, 5000


def nrm(x):
    x = x.astype(np.float32)
    return x / np.maximum(np.linalg.norm(x, axis=1, keepdims=True), 1e-12)


def timed(fn, repeats=3):
    ts = []
    for _ in range(repeats):
        t = time.perf_counter(); r = fn(); ts.append(time.perf_counter() - t)
    return r, float(np.median(ts))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--limit-cells", type=int, default=0); a = ap.parse_args()
    faiss.omp_set_num_threads(1)
    OUT.mkdir(parents=True, exist_ok=True)
    cells = [(m, t, s) for m in MODELS for t in ATT for s in SEEDS]
    if a.limit_cells:
        cells = cells[:a.limit_cells]
    rows = []
    for m, t, s in cells:
        name = _p8.run_name(m, t, s, CFG["T"])
        f = ARCH / f"{name}_base.npz"
        if not f.exists():
            raise SystemExit(f"STOP: archive cell missing: {f.name}")
        z = np.load(f, allow_pickle=True)
        bank, H = nrm(z["H_bank"]), nrm(z["H_test"])
        n1, n2, n3, nq = [int(x) for x in z["group_bounds"]]
        rng = np.random.default_rng(42)
        qi = np.sort(np.r_[rng.choice(n1, min(NQ // 5, n1), replace=False), n1 + rng.choice(n2 - n1, min(NQ // 5, n2 - n1), replace=False),
                           n2 + rng.choice(n3 - n2, min(NQ // 5, n3 - n2), replace=False), n3 + rng.choice(nq - n3, min(2 * NQ // 5, nq - n3), replace=False)])
        Q = H[qi]
        grp = np.where(qi < n1, 0, np.where(qi < n2, 1, np.where(qi < n3, 2, 3)))
        unk, sib, kn = grp == 0, grp == 1, grp != 0
        flat = faiss.IndexFlatL2(bank.shape[1]); flat.add(bank)
        (De, Ie), t_exact = timed(lambda: flat.search(Q, K))
        s_exact = np.sqrt(np.maximum(De[:, -1], 0))
        base_row = {"model": m, "attack": t, "seed": s, "n_bank": len(bank), "n_query": len(Q),
                    "exact_ms_per_window": 1000 * t_exact / len(Q), "exact_mem_MB": bank.nbytes / 1e6,
                    "A_pool_exact": float(roc_auc_score(unk[kn | unk], s_exact[kn | unk])), "A_sib_exact": float(roc_auc_score(unk[unk | sib], s_exact[unk | sib]))}
        for ef in (32, 64, 128):
            t0 = time.perf_counter()
            idx = faiss.IndexHNSWFlat(bank.shape[1], 16); idx.hnsw.efConstruction = 100; idx.add(bank)
            build = time.perf_counter() - t0
            idx.hnsw.efSearch = ef
            (Da, Ia), t_ann = timed(lambda: idx.search(Q, K))
            s_ann = np.sqrt(np.maximum(Da[:, -1], 0))
            recall = float(np.mean([len(set(Ie[i]) & set(Ia[i])) / K for i in range(len(Q))]))
            rows.append({**base_row, "index": f"hnsw_ef{ef}", "build_s": build, "ann_ms_per_window": 1000 * t_ann / len(Q),
                         "ann_mem_MB_est": (bank.nbytes + len(bank) * 16 * 2 * 4) / 1e6, "recall_at_50": recall,
                         "rel_err_d50": float(np.mean(np.abs(s_ann - s_exact) / np.maximum(s_exact, 1e-9))),
                         "spearman_score": float(spearmanr(s_ann, s_exact)[0]),
                         "A_pool_ann": float(roc_auc_score(unk[kn | unk], s_ann[kn | unk])), "A_sib_ann": float(roc_auc_score(unk[unk | sib], s_ann[unk | sib]))})
        print(name, "done", flush=True)
    d = pd.DataFrame(rows); d.to_csv(OUT / "per_cell.csv", index=False)
    g = d.groupby(["model", "index"])[["exact_ms_per_window", "ann_ms_per_window", "recall_at_50", "rel_err_d50", "spearman_score", "A_pool_exact", "A_pool_ann", "A_sib_exact", "A_sib_ann"]].mean().round(4)
    g.to_csv(OUT / "summary.csv"); print(g.to_string())


main()
