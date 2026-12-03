"""p8_28 H9 (amendment Paper8_Protocol_v2_1_amend_H9_20261203.md): distance scores of the saved BiLSTM-DNN detectors with global and per-class thresholds.
GPU INFERENCE ONLY, no training. Extraction (one unit = one attack and seed, arm base):
  python -I scripts\\p8_28_h9_bilstm.py --attack TCP_IP-DoS-UDP --seed 42 --execute
Analysis and verdicts (only if all 25 units exist; CPU):
  python -I scripts\\p8_28_h9_bilstm.py --summarize
Sampling follows p8_12 (test sample, bank; same RNG and order) and p8_20 (validation windows of all classes). Everything is archived in P8_full_arrays\\bilstm_h9.
Finished units are never overwritten. Output of the analysis: results/saved_artifact_analyses_20261201/POSTHOC2/H9_bilstm/."""
import argparse, gc, json, sys, time
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _p8  # noqa: E402
import p8_12_embeddings as T  # noqa: E402   (embed, knn_and_share, maha_fit, mahalanobis; its main is guarded)

ARCH = Path(r"P8_full_arrays\bilstm_h9")
MODEL, RNG, CAP, MIN_N, BUDGETS = "bilstm_dnn", 20261201, 20000, 30, (0.01, 0.05)
ATT = ["TCP_IP-DoS-UDP", "MQTT-DDoS-Publish_Flood", "ARP_Spoofing", "Recon-VulScan", "MQTT-Malformed_Data"]
FLOODS = ATT[:2]
SEEDS = [42, 43, 44, 45, 46]
OUT = _p8.P8_ROOT / "results" / "saved_artifact_analyses_20261201" / "POSTHOC2" / "H9_bilstm"


def base_dir(name):
    return _p8.P8_ROOT / "runs" / "bilstm_ft" / name / "base"


def run(a):
    import torch
    cfg = _p8.load_config()
    name = _p8.run_name(MODEL, a.attack, a.seed, cfg["T"])
    out = ARCH / f"{name}_base.npz"
    if out.exists():
        print(f"SKIP {name}: result exists"); return
    sc = np.load(base_dir(name) / "scores.npz")
    print(f"{name}: to do; out {out}")
    if not a.execute:
        return
    ARCH.mkdir(parents=True, exist_ok=True)
    log = _p8.get_logger(f"p8_28_{a.attack}_s{a.seed}")
    from trace_iomt.experiment import load_prepared, build_run_windows
    from trace_iomt.models.factory import build_model
    from trace_iomt.utils import resolve_device
    device = resolve_device("auto")
    t0 = time.time()
    bdir = _p8.check_base_dir(cfg["_bases"] / name)
    rc, bm = _p8.load_json(bdir / "config.json"), _p8.load_json(bdir / "metrics.json")
    holder = [load_prepared(rc)]
    wd = build_run_windows(holder, rc, "loao", a.seed, None, log)
    del holder; gc.collect()
    assert wd.report["n_windows_test"] == bm["data_report"]["n_windows_test"], "test windows differ from the earlier study"
    names = wd.hierarchy.classes["label19"]
    hid = wd.hierarchy.index["label19"][a.attack]
    benign = names.index("Benign")
    st_test = wd.starts["test"]
    y = wd.y["label19"][st_test + wd.T - 1].astype(np.int64)
    half = sc["test_half"]
    assert len(half) == len(st_test) and np.array_equal(sc["test_y"].astype(np.int64), y), "scores.npz order differs"
    absorber_name = _p8.load_json(base_dir(name) / "metrics.json")["halves"]["eval"]["absorber"]
    absorber = names.index(absorber_name)
    rng = np.random.default_rng(RNG)
    ev = half == 1
    pick = lambda m, n: np.sort(rng.choice(np.where(m)[0], min(n, int(m.sum())), replace=False))  # noqa: E731
    i_unk = pick(ev & (y == hid), 20000)
    i_abs = pick(ev & (y == absorber), 20000)
    i_ben = pick(ev & (y == benign), 20000)
    i_kn = pick(ev & (y != hid), 60000)
    q_idx = np.concatenate([i_unk, i_abs, i_ben, i_kn])
    tl = wd.labels("train", "label19")
    cap = 200_000 // (len(names) - 1)
    b_idx = np.sort(np.concatenate([rng.choice(np.where(tl == c)[0], min(cap, int((tl == c).sum())), replace=False)
                                    for c in np.unique(tl) if c != hid]))
    st_val = wd.starts["val"]
    yv = wd.y["label19"][st_val + wd.T - 1].astype(np.int64)
    rv = np.random.default_rng(42)
    sel = np.sort(np.concatenate([rv.choice(np.where(yv == c)[0], min(CAP, int((yv == c).sum())), replace=False) for c in np.unique(yv)]))
    log.info(f"windows built in {time.time() - t0:.0f}s | held-out {len(i_unk)} absorber {absorber_name} | bank {len(b_idx)} | val {len(sel)}")
    model = build_model(rc["model"]["name"], len(wd.features), wd.hierarchy, rc["model"])
    model.load_state_dict(torch.load(bdir / "model.pt", map_location="cpu", weights_only=True), strict=True)
    model = model.to(device)
    Hq, Eq = T.embed(model, wd, st_test[q_idx], device)
    Hb, _ = T.embed(model, wd, wd.starts["train"][b_idx], device)
    Hv, Ev = T.embed(model, wd, st_val[sel], device)
    de = np.abs(Eq - sc["test_energy"][q_idx].astype(np.float64))
    assert np.median(de) < 1e-2, f"energy self-check failed: median |dE| {np.median(de)}"
    r_lab = torch.as_tensor(tl[b_idx].astype(np.int64))
    knn, _ = T.knn_and_share(Hq.to(device), Hb.to(device), r_lab.to(device), 50, absorber)
    knn_v, _ = T.knn_and_share(Hv.to(device), Hb.to(device), r_lab.to(device), 50, absorber)
    fit = T.maha_fit(Hb, r_lab.numpy())
    maha, maha_v = T.mahalanobis(Hq, fit=fit), T.mahalanobis(Hv, fit=fit)
    tmp = ARCH / f"{name}_base.tmp.npz"
    np.savez_compressed(tmp, H_test=Hq.numpy().astype(np.float16), E_test=Eq.astype(np.float32), knn_test=np.asarray(knn, np.float32), maha_test=np.asarray(maha, np.float32),
                        test_window_index=q_idx.astype(np.int64), test_window_start=st_test[q_idx].astype(np.int64), test_y=y[q_idx].astype(np.int8),
                        group_bounds=np.array([len(i_unk), len(i_unk) + len(i_abs), len(i_unk) + len(i_abs) + len(i_ben), len(q_idx)]),
                        H_val_all=Hv.numpy().astype(np.float16), E_val_all=Ev.astype(np.float32), knn_val_all=np.asarray(knn_v, np.float32), maha_val_all=np.asarray(maha_v, np.float32),
                        val_y=yv[sel].astype(np.int8), val_window_start=st_val[sel].astype(np.int64), H_bank=Hb.numpy().astype(np.float16),
                        bank_window_start=wd.starts["train"][b_idx].astype(np.int64), bank_label=tl[b_idx].astype(np.int8), absorber_class=np.array(absorber_name),
                        label_names=np.array(names), selfcheck_median_abs_dE=np.array(float(np.median(de))))
    tmp.replace(out)
    log.info(f"written {out} | self-check median |dE| {np.median(de):.2e} | {time.time() - t0:.0f}s")


def cthr(cal, beta):
    n = len(cal)
    return float(np.quantile(cal, min(1.0, np.ceil((n + 1) * (1 - beta)) / n), method="higher"))


def summarize():
    import pandas as pd
    cfg = _p8.load_config()
    names_of = {(a, s): _p8.run_name(MODEL, a, s, cfg["T"]) for a in ATT for s in SEEDS}
    miss = [n for n in names_of.values() if not (ARCH / f"{n}_base.npz").exists()]
    if miss:
        raise SystemExit(f"STOP: {len(miss)} units missing (uniform design), e.g. {miss[:2]}")
    rows = []
    for (a, s), name in names_of.items():
        z = np.load(ARCH / f"{name}_base.npz", allow_pickle=True)
        names = [str(x) for x in z["label_names"]]
        ben, hid = names.index("Benign"), names.index(a)
        pred = np.load(base_dir(name) / "scores.npz")["test_pred"][z["test_window_index"]].astype(int)
        n1, n2, n3, nq = [int(x) for x in z["group_bounds"]]
        y = z["test_y"].astype(int)
        unk, tb, kn = np.arange(nq) < n1, y == ben, y != hid
        vy = z["val_y"].astype(int); vk = vy != hid
        for sname, ut, uv in (("energy", -z["E_test"].astype(float), -z["E_val_all"].astype(float)), ("knn50", z["knn_test"].astype(float), z["knn_val_all"].astype(float)),
                              ("maha", z["maha_test"].astype(float), z["maha_val_all"].astype(float))):
            for b in BUDGETS:
                tg = cthr(uv[vk], b)
                tc = np.array([cthr(uv[(vy == c) & vk], b) if ((vy == c) & vk).sum() >= MIN_N else tg for c in range(len(names))])
                for rule, al in (("global_benign", ut > np.quantile(uv[vy == ben], 1 - b)), ("perclass_true", ut > tc[pred])):
                    rows.append({"attack": a, "seed": s, "score": sname, "budget": b, "rule": rule, "DR": float(al[unk].mean()), "AR_benign": float(al[tb].mean()), "AR_known": float(al[kn].mean())})
    d = pd.DataFrame(rows)
    OUT.mkdir(parents=True, exist_ok=True)
    d.to_csv(OUT / "per_cell.csv", index=False)
    d.groupby(["score", "budget", "rule", "attack"])[["DR", "AR_benign", "AR_known"]].mean().to_csv(OUT / "means.csv")
    bs = cfg["bootstrap"]
    k = d[(d.score == "knn50") & (d.budget == 0.01)]
    ver = []
    for h, atts in (("H9a", FLOODS[:1]), ("H9b", FLOODS[1:]), ("H9c", ATT[2:])):
        w = k[k.attack.isin(atts)].groupby(["seed", "rule"]).DR.mean().unstack()
        x = (w["perclass_true"] - w["global_benign"]).to_numpy()
        mu, lo, hi = _p8.bootstrap_seed_mean(x, bs["n"], bs["rng_seed"], bs["ci"])
        if h == "H9a":
            v = "Supported" if (mu >= 0.10 and lo > 0) else "Opposite" if hi < 0 else "Not supported" if hi < 0.10 else "Inconclusive"
        elif h == "H9b":
            v = "Supported" if hi < 0.10 else "Not supported" if lo >= 0.10 else "Inconclusive"
        else:
            v = "Supported" if hi < 0 else "Not supported" if lo >= 0 else "Inconclusive"
        ver.append({"H": h, "mean": mu, "lo": lo, "hi": hi, "seeds_positive": int((x > 0).sum()), "global_DR": float(w["global_benign"].mean()), "perclass_DR": float(w["perclass_true"].mean()), "verdict": v})
    pd.DataFrame(ver).to_csv(OUT / "verdicts.csv", index=False)
    print(pd.DataFrame(ver).round(3).to_string(index=False))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--attack"); ap.add_argument("--seed", type=int); ap.add_argument("--execute", action="store_true"); ap.add_argument("--summarize", action="store_true")
    a = ap.parse_args()
    summarize() if a.summarize else run(a)
