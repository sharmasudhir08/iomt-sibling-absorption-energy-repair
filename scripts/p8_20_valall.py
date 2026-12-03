"""p8_20 Validation pass over ALL classes (2 Dec 2026; for per-class thresholds on feature-space scores).
New GPU inference, no training. For one (model, attack, seed) and every arm it saves, for up to 20,000 validation windows of EVERY known class:
embedding (float16), energy, kNN-50 distance and Mahalanobis score, computed against EXACTLY the Tier B bank (same window starts, re-embedded with the same model and arm,
float32) so that the scores are comparable with the archived test scores. Everything is archived.
  python -I scripts\\p8_20_valall.py --model trace_moe --attack TCP_IP-DoS-UDP --seed 42 --execute [--out-dir P8_full_arrays\\valall]
Self-check: the energies of the validation Benign windows shared with the Tier B archive must agree (median abs diff < 1e-3); a self-check file is written per unit."""
import argparse, gc, json, sys, time
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _p8  # noqa: E402
import p8_12_embeddings as T  # noqa: E402   (embed, knn_and_share, maha_fit, mahalanobis; its main is guarded)

ARCH = Path(r"P8_full_arrays")
ARMS = ["base", "N", "G", "P", "F2"]
CAP = 20000


def run(a):
    import torch
    cfg = _p8.load_config()
    name = _p8.run_name(a.model, a.attack, a.seed, cfg["T"])
    out_dir = Path(a.out_dir) if a.out_dir else ARCH / "valall"
    todo = [arm for arm in ARMS if not (out_dir / f"{name}_{arm}.npz").exists()]
    if not todo:
        print(f"{name}: done already"); return
    print(f"{name}: to do {todo}")
    if not a.execute:
        return
    out_dir.mkdir(parents=True, exist_ok=True)
    log = _p8.get_logger(f"p8_20_{a.model}_{a.attack}_s{a.seed}")
    from trace_iomt.experiment import load_prepared, build_run_windows
    from trace_iomt.models.factory import build_model
    from trace_iomt.utils import resolve_device
    device = resolve_device("auto")
    bdir = _p8.check_base_dir(cfg["_bases"] / name)
    rc = _p8.load_json(bdir / "config.json")
    holder = [load_prepared(rc)]
    wd = build_run_windows(holder, rc, "loao", a.seed, None, log)
    del holder; gc.collect()
    names = wd.hierarchy.classes["label19"]
    hid = wd.hierarchy.index["label19"][a.attack]
    st_val = wd.starts["val"]
    yv = wd.y["label19"][st_val + wd.T - 1].astype(np.int64)
    rng = np.random.default_rng(42)
    sel = np.sort(np.concatenate([rng.choice(np.where(yv == c)[0], min(CAP, int((yv == c).sum())), replace=False) for c in np.unique(yv)]))
    log.info(f"validation windows: {len(yv)} total, {len(sel)} sampled over {len(np.unique(yv))} classes")
    res = {}
    for arm in todo:
        t1 = time.time()
        arch = np.load(ARCH / f"{name}_{arm}.npz", allow_pickle=True)           # Tier B archive of this unit
        bank_starts, bank_lab = arch["bank_window_start"], arch["bank_label"].astype(np.int64)
        absorber = names.index(str(arch["absorber_class"]))
        model = build_model(rc["model"]["name"], len(wd.features), wd.hierarchy, rc["model"])
        mp = bdir / "model.pt" if arm == "base" else _p8.P8_ROOT / "runs" / "final" / name / arm / "model.pt"
        model.load_state_dict(torch.load(mp, map_location="cpu", weights_only=True), strict=True)
        model = model.to(device)
        Hb, _ = T.embed(model, wd, bank_starts, device)
        Hv, Ev = T.embed(model, wd, st_val[sel], device)
        r_lab = torch.as_tensor(bank_lab)
        knn, _ = T.knn_and_share(Hv.to(device), Hb.to(device), r_lab.to(device), 50, absorber)
        maha = T.mahalanobis(Hv, fit=T.maha_fit(Hb, bank_lab))
        # self-check against the Tier B archive: validation Benign windows shared by window start
        common, ia, ib = np.intersect1d(st_val[sel], arch["val_window_start"], return_indices=True)
        d_e = np.abs(Ev[ia] - arch["E_val"][ib].astype(np.float64)) if len(common) else np.array([np.nan])
        d_k = np.abs(knn[ia] - arch["knn_val"][ib]) if len(common) else np.array([np.nan])
        np.savez_compressed(out_dir / f"{name}_{arm}.npz", H_val_all=Hv.numpy().astype(np.float16), E_val_all=Ev.astype(np.float32),
                            knn_val_all=np.asarray(knn, np.float32), maha_val_all=np.asarray(maha, np.float32),
                            val_y=yv[sel].astype(np.int8), val_window_start=st_val[sel].astype(np.int64), absorber_class=np.array(str(arch["absorber_class"])))
        res[arm] = {"n_common_benign": int(len(common)), "med_abs_dE": float(np.nanmedian(d_e)), "med_abs_dKNN": float(np.nanmedian(d_k)), "seconds": round(time.time() - t1, 1)}
        log.info(f"[{arm}] {res[arm]}")
        del model, Hb, Hv; torch.cuda.empty_cache()
    (out_dir / f"{name}_valall_selfcheck.json").write_text(json.dumps(res, indent=1), encoding="utf-8")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--model"); ap.add_argument("--attack"); ap.add_argument("--seed", type=int)
    ap.add_argument("--out-dir", default=None); ap.add_argument("--execute", action="store_true")
    run(ap.parse_args())
