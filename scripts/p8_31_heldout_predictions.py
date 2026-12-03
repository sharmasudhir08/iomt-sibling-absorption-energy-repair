"""p8_31 Share of KNOWN test windows (evaluation half) and of validation windows that each saved run assigns to the held-out class, whose
output of the 19-class head had no training windows. CPU only, read-only on runs/*/*/*/scores.npz. EXPLORATORY, post hoc.
The held-out class of a run is the one class that occurs in the test labels but not in the validation labels.
  python -I scripts\\p8_31_heldout_predictions.py
Output: results/saved_artifact_analyses_20261201/HELDOUT_PRED_20261203/known_called_heldout_per_run.csv (kept if it exists;
a second run writes known_called_heldout_per_run_check.csv and compares the two)."""
from pathlib import Path

import numpy as np
import pandas as pd

P8 = Path(__file__).resolve().parents[1]
OUT = P8 / "results" / "saved_artifact_analyses_20261201" / "HELDOUT_PRED_20261203"
TAGS = ("final", "d1_lam0.05", "d1_lam0.2", "d1_ep3", "d2", "bilstm_ft")


def main():
    rows = []
    for tag in TAGS:
        for sc in sorted((P8 / "runs" / tag).glob("*/*/scores.npz")):
            arm, run = sc.parent.name, sc.parent.parent.name
            z = np.load(sc)
            if "test_y" not in z or "test_pred" not in z or "val_y" not in z:
                continue
            y, p = z["test_y"].astype(int), z["test_pred"].astype(int)
            hid = sorted(set(np.unique(y)) - set(np.unique(z["val_y"])))
            if len(hid) != 1:
                continue
            hid = hid[0]
            rows.append((tag, run.split("_loao_")[0], arm, run, hid, float((p[y != hid] == hid).mean()), float((z["val_pred"] == hid).mean())))
    if not rows:
        raise SystemExit("no scores.npz found under runs/ (they are not part of the public repository)")
    d = pd.DataFrame(rows, columns=["tag", "model", "arm", "run", "hid", "known_test_called_heldout", "val_called_heldout"])
    OUT.mkdir(parents=True, exist_ok=True)
    f = OUT / "known_called_heldout_per_run.csv"
    if f.exists():
        old = pd.read_csv(f)
        d.to_csv(OUT / "known_called_heldout_per_run_check.csv", index=False)
        new = pd.read_csv(OUT / "known_called_heldout_per_run_check.csv")
        pd.testing.assert_frame_equal(old, new, check_exact=False, atol=1e-12)
        print(f"{len(d)} runs; identical to {f.name}")
    else:
        d.to_csv(f, index=False)
        print(f"{len(d)} runs written")
    print(d.groupby(["tag", "model", "arm"]).known_test_called_heldout.agg(["mean", "max", "count"]).to_string())


if __name__ == "__main__":
    main()
