# Sibling absorption and energy-based unseen-attack detection in IoMT intrusion detection

Code, protocol and result files for *Why Energy Scores Miss Unseen Flood Attacks in Internet of Medical Things Intrusion Detection:
Sibling Absorption, Outlier Fine-Tuning and Alert Budgets* (S. K. Sharma and S. Vasishth).

An unseen flood attack is absorbed by a known sibling flood with a high energy level, so an energy-based confidence score ranks it as
more familiar than benign traffic. This repository holds the leave-one-attack-out analysis on CICIoMT2024 (five held-out attacks,
seeds 42 to 46, official file-level split), the outlier fine-tuning experiments, the alert-budget evaluation and the exploratory checks.

## File integrity

```
sha256sum -c SHA256SUMS.txt
```

## Folder map

| Path | Content |
|---|---|
| `scripts/` | analysis and training scripts; `_p8.py` holds the shared functions |
| `protocol/` | protocol, hypotheses, decision rules, lock files and dated amendments |
| `results/` | result tables and summaries (CSV, JSON, Markdown) |
| `runs/` | `metrics.json` of every fine-tuning run |

Analyses added after the main experiments are exploratory; the amendments in `protocol/` cover some of them.
Local paths and wording about internal process were removed from the released copies, and some files
were extended after the locks were written, so not every checksum in the lock files matches a released file.

## Full rerun

The dataset is public: https://www.unb.ca/cic/datasets/iomt-dataset-2024.html (Wi-Fi and MQTT part, official file-level split).
The scripts that load windows or models build on the code and the 75 saved detectors of the authors' earlier study, which are not part of
this repository. The study configuration file read by the scripts is not part of this release, so they do not run from this repository alone. Model checkpoints and per-window score arrays (folder
`P8_full_arrays/` in the scripts) are not included because of their size; they are available from the authors on reasonable request.
Training and inference were run on one laptop GPU (NVIDIA RTX 3050, 4 GB).

Order:

1. `p8_01_stage1_decompose.py`, `p8_05_absorber_energy.py`, `p8_06_stage1b_prior.py` : diagnosis of the saved detectors
2. `p8_02_finetune.py` : fine-tuning arms on one detector, attack and seed (`--help` lists the options); `p8_03_odin.py`
3. `p8_04_stage2_summary.py` : hypothesis tests; `p8_07_cost.py` : scoring cost
4. `p8_12_embeddings.py`, `p8_20_valall.py` : embeddings and validation scores
5. `p8_10`, `p8_13`, `p8_14`, `p8_17` to `p8_19`, `p8_21` to `p8_28`, `p8_30`, `p8_31` : robustness and exploratory analyses
6. `p8_23_archive_manifest.py`, `p8_29_integrity_check.py` : integrity checks

Mixed-precision GPU training is not bit-reproducible; reruns give close but not identical numbers.

## License and citation

The code is released under the MIT License (see `LICENSE`). The CICIoMT2024 dataset is not part of this repository and keeps its own terms. Please cite the paper.
