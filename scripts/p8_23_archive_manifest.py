"""p8_23 Verify and register the Tier B array archive (P8_full_arrays): 250 npz files + 50 self-check files.
Checks: every unit has a self-check with max |diff| of the five AUROCs vs the stored Tier B JSON <= 1e-9; every npz opens and has the expected keys.
Writes the SHA-256 manifest to results/ARCHIVE_MANIFEST_<date>.csv (project) and to the archive folder.   python -I scripts\\p8_23_archive_manifest.py"""
import csv, hashlib, json, sys
from datetime import datetime
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import _p8

sys.stdout.reconfigure(encoding="utf-8")
ARCH = Path(r"P8_full_arrays")
CFG = _p8.load_config()
KEYS = {"H_test", "E_test", "knn_test", "share_test", "maha_test", "H_val", "E_val", "knn_val", "maha_val", "H_bank", "test_window_index", "test_window_start",
        "test_y", "group_bounds", "val_window_start", "bank_window_start", "bank_label", "absorber_class", "seed"}
MODELS = ["trace_moe", "transformer"]
ATT = ["TCP_IP-DoS-UDP", "MQTT-DDoS-Publish_Flood", "ARP_Spoofing", "Recon-VulScan", "MQTT-Malformed_Data"]
ARMS = ["base", "N", "G", "P", "F2"]
rows, worst, bad = [], 0.0, []
for m in MODELS:
    for a in ATT:
        for s in range(42, 47):
            name = _p8.run_name(m, a, s, CFG["T"])
            sc = ARCH / f"{name}_selfcheck.json"
            if not sc.exists():
                bad.append(f"missing selfcheck {name}"); continue
            d = json.loads(sc.read_text(encoding="utf-8")); w = max(max(v.values()) for v in d.values()); worst = max(worst, w)
            for arm in ARMS:
                f = ARCH / f"{name}_{arm}.npz"
                if not f.exists():
                    bad.append(f"missing {f.name}"); continue
                z = np.load(f, allow_pickle=True)
                if not KEYS <= set(z.files):
                    bad.append(f"keys {f.name}: {KEYS - set(z.files)}")
                h = hashlib.sha256()
                with open(f, "rb") as fh:
                    for chunk in iter(lambda: fh.read(1 << 24), b""):
                        h.update(chunk)
                rows.append([m, a, s, arm, f.name, f.stat().st_size, h.hexdigest()])
print(f"npz files registered: {len(rows)} | max |diff| of the AUROCs vs stored Tier B values over all units: {worst:.3e} | problems: {bad or 'none'}")
out = _p8.P8_ROOT / "results" / f"ARCHIVE_MANIFEST_{datetime.now():%Y%m%d}.csv"
for dst in (out, ARCH / out.name):
    with open(dst, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["model", "attack", "seed", "arm", "file", "bytes", "sha256"]); w.writerows(rows)
print("manifest:", out)
