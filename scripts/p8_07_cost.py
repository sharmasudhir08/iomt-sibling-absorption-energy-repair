"""p8_07 Stage 3 cost (Protocol v2): what the repaired energy score costs at the gateway compared with a kNN feature-space
score. CPU only, single thread (the gateway setting of the earlier study), on one saved run.

Measured per window (median of repeated timings): forward pass + energy; forward pass + kNN distance (k = 50) against an
embedding bank of the training windows (bank size as in the earlier study's kNN score: at most 200,000 known-class windows), and the
extra memory each score needs (energy: none; kNN: bank size x embedding dim x 4 bytes).
  python scripts\\p8_07_cost.py --model trace_moe --attack TCP_IP-DoS-UDP --seed 42
"""
import argparse
import gc
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _p8  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="trace_moe")
    ap.add_argument("--attack", default="TCP_IP-DoS-UDP")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--bank", type=int, default=200_000)
    ap.add_argument("--k", type=int, default=50)
    ap.add_argument("--n-windows", type=int, default=2048)
    ap.add_argument("--batch", type=int, default=1024)
    ap.add_argument("--repeats", type=int, default=5)
    ap.add_argument("--force", action="store_true", help="re-measure even if the result file exists")
    a = ap.parse_args()
    cfg = _p8.load_config()
    import torch
    torch.set_num_threads(1)
    from trace_iomt.experiment import load_prepared, build_run_windows
    from trace_iomt.models.factory import build_model
    name = _p8.run_name(a.model, a.attack, a.seed, cfg["T"])
    bdir = cfg["_bases"] / name
    _done = _p8.P8_ROOT / "results" / "stage3_cost" / f"cost_{name}.json"
    if _done.exists() and not a.force:   # 2 Dec 2026: finished units are never overwritten
        print(f"SKIP {name}: result exists"); return
    rc = _p8.load_json(bdir / "config.json")
    holder = [load_prepared(rc)]
    wd = build_run_windows(holder, rc, "loao", a.seed, None, None)
    del holder
    gc.collect()
    model = build_model(rc["model"]["name"], len(wd.features), wd.hierarchy, rc["model"])
    model.load_state_dict(torch.load(bdir / "model.pt", map_location="cpu", weights_only=True), strict=True)
    model.eval()
    rng = np.random.default_rng(0)
    tr = wd.starts["train"]
    bank_st = np.sort(rng.choice(tr, min(a.bank, len(tr)), replace=False))
    te = np.sort(rng.choice(wd.starts["test"], a.n_windows, replace=False))
    from trace_iomt.train import iterate
    with torch.no_grad():
        B = torch.cat([torch.nn.functional.normalize(model(x.float(), p)[1].float(), dim=1)
                       for x, p, _ in iterate(wd, bank_st, 4096, torch.device("cpu"))])
    batches = [(x.float(), p) for x, p, _ in iterate(wd, te, a.batch, torch.device("cpu"))]

    def run(score):
        t0 = time.perf_counter()
        with torch.no_grad():
            for x, p in batches:
                logits, h = model(x, p)
                if score == "energy":
                    torch.logsumexp(logits["label19"].float(), -1)
                else:
                    hn = torch.nn.functional.normalize(h.float(), dim=1)
                    torch.cdist(hn, B).topk(a.k, dim=1, largest=False)
        return (time.perf_counter() - t0) / a.n_windows * 1e3

    res = {}
    for s in ("energy", "knn"):
        run(s)  # warm-up
        t = [run(s) for _ in range(a.repeats)]
        res[s] = {"ms_per_window_median": float(np.median(t)), "ms_per_window_all": t}
    res["knn_bank_windows"] = int(len(B))
    res["embedding_dim"] = int(B.shape[1])
    res["knn_extra_memory_mb"] = float(B.numel() * 4 / 2 ** 20)
    res["energy_extra_memory_mb"] = 0.0
    res.update({"run": name, "threads": 1, "batch": a.batch, "k": a.k, "versions": _p8.versions(),
                "script_sha256": _p8.file_sha256(__file__)})
    out = _p8.P8_ROOT / "results" / "stage3_cost"
    out.mkdir(parents=True, exist_ok=True)
    _p8.save_json(res, out / f"cost_{name}.json")
    print(json.dumps({k: v for k, v in res.items() if k != "versions"}, indent=1))


if __name__ == "__main__":
    main()
