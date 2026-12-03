# Sibling absorption and energy-based unseen-attack detection in IoMT intrusion detection

Code, protocol and result files for *Why Energy Scores Miss Unseen Flood Attacks in Internet of Medical Things Intrusion Detection:
Sibling Absorption, Outlier Fine-Tuning and Alert Budgets* (S. K. Sharma and S. Vasishth).

An unseen flood attack is absorbed by a known sibling flood with a high energy level, so an energy-based confidence score ranks it as
more familiar than benign traffic. This repository holds the leave-one-attack-out analysis on CICIoMT2024 (five held-out attacks,
seeds 42 to 46, official file-level split), the outlier fine-tuning experiments, the alert-budget evaluation and the exploratory checks.

## Verifying the results

Every table and data figure of the paper can be traced to a result file in this repository. No dataset, model or GPU is needed.

### Step 1: get the files and check them

```
git clone https://github.com/sharmasudhir08/iomt-sibling-absorption-energy-repair.git
cd iomt-sibling-absorption-energy-repair
sha256sum -c SHA256SUMS.txt
```

On Windows, run the last command in Git Bash.

### Step 2: recompute the main result tables

Install pandas (`pip install pandas`), save the code below as `verify.py` in the repository folder and run `python verify.py`.

```python
import json
import pandas as pd

R = "results/"
show = lambda title, x: print("\n== " + title + "\n" + x.to_string())

# Table II, hypothesis tests: mean, 95% interval (lo, hi) and verdict
for f in ["stage1/hypotheses.csv", "stage1b/hypotheses.csv", "stage2/final_eval/verdicts.csv"]:
    t = pd.read_csv(R + f)
    keep = [c for c in ["hypothesis", "model", "group", "contrast", "mean", "lo", "hi", "verdict"] if c in t]
    show("Table II: " + f, t[keep].round(3))
print("\n== Table II: H5 and H6\n" + open(R + "stage2/final_eval/h5_h6.json").read())

arms = ["base", "N", "G", "P", "F2"]

# Table III, within-sibling AUROC: mean (lowest, highest seed)
a = pd.read_csv(R + "stage2/final_eval/per_arm.csv")
g = a[a.arm.isin(arms)].groupby(["model", "attack", "arm"]).A_sib_raw
t = g.agg(lambda v: f"{v.mean():.2f} ({v.min():.2f}-{v.max():.2f})").unstack()[arms]
show("Table III", t)

# Table IV, flood detection at a 1% Benign budget (raw and normalized score) and Benign test alert rate
s = pd.read_csv(R + "stage2/final_eval/stage3.csv")
s = s[s.attack.isin(["TCP_IP-DoS-UDP", "MQTT-DDoS-Publish_Flood"]) & s.arm.isin(arms)]
s = s[s.score_budget.isin(["raw_b0.01", "z_b0.01"])]
d = s.groupby(["model", "arm", "attack", "score_budget"]).heldout_detection.mean().unstack(["attack", "score_budget"])
show("Table IV: detection", d.round(3))
ar = s[s.score_budget == "z_b0.01"].groupby(["model", "arm"]).benign_test_alert_rate.mean() * 100
show("Table IV: Benign alert rate (%)", ar.round(2))

# H9, later test on the BiLSTM-DNN
show("H9", pd.read_csv(R + "saved_artifact_analyses_20261201/POSTHOC2/H9_bilstm/verdicts.csv"))
```

### Step 3: find the file behind any table or figure

Paths are under `results/`; `SA/` stands for `saved_artifact_analyses_20261201/`.

| Main paper | Result files | Script |
|---|---|---|
| Table II (H1, H2) | `stage1/hypotheses.csv` | `p8_01` |
| Table II (H7, H8) | `stage1b/hypotheses.csv` | `p8_06` |
| Table II (H3 to H6) | `stage2/final_eval/verdicts.csv`, `stage2/final_eval/h5_h6.json` | `p8_04` |
| Table III | `stage2/final_eval/per_arm.csv`, column `A_sib_raw` | `p8_04` |
| Table IV | `stage2/final_eval/stage3.csv`, rows `raw_b0.01` and `z_b0.01` | `p8_04` |
| Fig. 2 (decomposition) | `stage1/per_model_attack.csv` | `p8_01` |
| Fig. 3 (absorber energy) | `stage1_exploratory/absorber_energy_per_run.csv`, `stage2/final_eval/per_arm.csv` | `p8_05`, `p8_04` |
| Scoring cost | `stage3_cost/` | `p8_07` |

Table I compares this work with other studies and Fig. 1 is a diagram of the study; neither has a result file.

| Supplement | Result files | Script |
|---|---|---|
| Table S1 | `SA/ODIN_WIDE/` | `p8_02`, `p8_10` |
| Table S2 | comparison with other studies, no result file | none |
| Table S3 | `SA/A7/` | `p8_10` |
| Table S4 | `stage2/final_eval/verdicts.csv`, `stage2/final/verdicts.csv`, `SA/A2/` | `p8_04`, `p8_10` |
| Table S5 | `SA/A8/` | `p8_10` |
| Table S6 | `SA/A9/` | `p8_10` |
| Table S7 | `SA/A11/` | `p8_10` |
| Table S8 | `SA/POSTHOC_B/B1/` | `p8_13` |
| Table S9 | `SA/POSTHOC_B/B4/` | `p8_13` |
| Tables S10, S11, S20 | `SA/B1B2/` | `p8_12` |
| Tables S12, S13, S27, S30 | `stage2/d1d2_5x5/` | `p8_14` |
| Table S14 | summary of answers drawn from the other tables | none |
| Table S15 | `SA/POSTHOC_B/B2/` | `p8_13` |
| Table S16 | `SA/POSTHOC_B/B3/` | `p8_13` |
| Table S17 | `SA/POSTHOC_B/B5/` | `p8_13` |
| Table S18 | `SA/POSTHOC_B/B6/` | `p8_13` |
| Table S19 | `SA/POSTHOC2/E2/` | `p8_17` |
| Tables S21, S22 | `SA/POSTHOC2/E4_E5/full_higher/` | `p8_19` |
| Table S23 | `SA/POSTHOC2/E6_ensemble/` | `p8_21` |
| Table S24 | `SA/POSTHOC2/E8_cluster/` | `p8_24` |
| Table S25 | `SA/POSTHOC2/E3_nnguide/` | `p8_18` |
| Table S26 | `SA/POSTHOC2/E7_ann/` | `p8_22` |
| Table S28 | `SA/POSTHOC2/E9_perclass_feature/` | `p8_25`, `p8_27` |
| Table S29 | `stage2/bilstm_ft_summary/` | `p8_26` |
| Fig. S1 | `stage2/final_eval/per_arm.csv` | `p8_04` |
| Fig. S2 | `stage2/final_eval/stage3.csv` | `p8_04` |
| Fig. S3 | `SA/A1/` | `p8_10` |
| Fig. S4 | `SA/A5/` | `p8_10` |
| Fig. S5 | `SA/B1B2/emb/` | `p8_12` |
| Per-class distance thresholds on the BiLSTM-DNN (H9) | `SA/POSTHOC2/H9_bilstm/` | `p8_28` |
| Held-out output after longer fine-tuning | `SA/HELDOUT_PRED_20261203/`, `SA/HELDOUT_LOGIT_20261203/` | `p8_31`, `p8_30` |

### Step 4: check the method

- `protocol/` holds the protocol, the hypotheses with their decision rules and margins, and the dated amendments.
- `scripts/` holds the code that computes each result (see the tables above).
- `runs/` holds the `metrics.json` of every fine-tuning run, with seed, settings, software versions and SHA-256 values of the code and base model.

These steps check that the reported numbers follow from the released result files. Recomputing the result files themselves needs the items listed under *Full rerun*.

## Folder map

```
.
|-- README.md, LICENSE, requirements.txt, SHA256SUMS.txt
|-- protocol/     protocol, hypotheses, decision rules, lock files, amendments
|-- scripts/      analysis and training code
|-- results/      result tables and summaries
|   |-- stage1/, stage1_exploratory/, stage1b/
|   |-- stage2/
|   |-- stage3_cost/
|   `-- saved_artifact_analyses_20261201/
`-- runs/         metrics.json of every fine-tuning run
```

Arms: `base` saved detector, `N` plain fine-tuning, `G` generic virtual outliers, `P` non-parametric outliers, `F2` attack-family-aware outliers,
`BE` balanced energy, `DNE` dual-normalized energy, `odin` and `odin_wide` ODIN scores of the saved detector.
Models in file names: `trace_moe` (TRACE-MoE), `transformer`, `bilstm_dnn` (BiLSTM-DNN).

### `protocol/`

| File | Content |
|---|---|
| `Paper8_Protocol_v2_FINAL.md` | study design fixed before the final runs |
| `Paper8_Hypotheses_v2_1.md` | hypotheses, decision rules and margins |
| `Paper8_Protocol_v2_LOCK.txt`, `Paper8_Protocol_v2_1_LOCK.txt` | SHA-256 values recorded at locking |
| `Paper8_Protocol_v2_1_amend_ODIN_20261201.md` | ODIN with a wider perturbation grid |
| `Paper8_Protocol_v2_1_amend_D1D2_20261201.md` | loss weight, epochs and two further losses (exploratory) |
| `Paper8_Protocol_v2_1_amend_CalibPrecision_20261202.md` | class-conditional thresholds and precision (exploratory) |
| `Paper8_Protocol_v2_1_amend_H9_20261203.md` | later test of per-class distance thresholds on the BiLSTM-DNN |

### `results/`

| Folder or file | Content |
|---|---|
| `stage1/` | decomposition of the energy-score failure of the 75 saved detectors; H1 and H2 |
| `stage1_exploratory/` | energy level of the absorbing class; nearest-neighbor score against the absorbing class |
| `stage1b/` | prior-corrected energy; H7 and H8; training class counts |
| `stage2/final_eval/` | main results on the evaluation half: values per arm, detection at the budgets, verdicts for H3 to H6 |
| `stage2/final/` | the same results on the full test set |
| `stage2/d1d2_5x5/` | loss weight, epochs and the two further losses |
| `stage2/bilstm_ft_summary/` | fine-tuning of the BiLSTM-DNN |
| `stage2/explore_dev/`, `stage2/explore_dev_table.csv`, `stage2/lambda_rule.json` | exploration on the development half before the final runs, and the loss-weight rule; not results of the paper |
| `stage3_cost/` | scoring time and memory, one file per model, attack and seed |
| `ARCHIVE_MANIFEST_20261202.csv` | file sizes and SHA-256 values of the archived per-window arrays (arrays not included) |

### `results/saved_artifact_analyses_20261201/`

Analyses of saved scores, embeddings and metrics.

| Folder | Content |
|---|---|
| `A1/`, `A3/` | values per seed; dependence of an arm on the saved detector of the same seed |
| `A2/` | verdicts on the evaluation half against the full test set |
| `A4/` | classes that the held-out windows are predicted as |
| `A5/` | energy quantiles of the window groups |
| `A6/` | Benign alert rate from validation to test |
| `A7/` | change in known-class F1 |
| `A8/` | leave-one-seed-out and leave-one-attack-out checks |
| `A9/` | prior correction per arm |
| `A10/` | exploration against final runs on the development half |
| `A11/` | compute record of the runs |
| `B1B2/` | feature-space scores, embedding geometry and projections |
| `ODIN_WIDE/` | ODIN with the wider perturbation grid |
| `POSTHOC_B/B1/` to `B6/` | fixed sibling against own absorbing class; detection per attack; normalization settings; alert rate by capture half; hybrid threshold; strength of the prior correction |
| `POSTHOC2/E2/` | thresholds set on the first half of the captures |
| `POSTHOC2/E3_nnguide/` | neighbor-guided energy |
| `POSTHOC2/E4_E5/` | class-conditional thresholds; precision and recall at low false-positive rates |
| `POSTHOC2/E6_ensemble/` | scores averaged over the seeds |
| `POSTHOC2/E7_ann/` | approximate against exact nearest-neighbor search |
| `POSTHOC2/E8_cluster/` | clusters among alerted windows |
| `POSTHOC2/E9_perclass_feature/` | per-class thresholds on distance scores |
| `POSTHOC2/H9_bilstm/` | per-class distance thresholds on the BiLSTM-DNN (H9) |
| `HELDOUT_PRED_20261203/`, `HELDOUT_LOGIT_20261203/` | predictions of known windows to the held-out output; energy recomputed without that output |

`POSTHOC2/E1_NOT_FEASIBLE.md` records a planned analysis that could not be run.

### `runs/`

Each folder is `<group>/<model>_loao_T16_<held-out attack>_seed<seed>/<arm>/metrics.json`.

| Group | Models | Arms | Files |
|---|---|---|---|
| `final/` | TRACE-MoE, Transformer | base, N, G, P, F2, odin, odin_wide | 350 |
| `d1_lam0.05/`, `d1_lam0.2/` | TRACE-MoE, Transformer | G with another loss weight | 50 each |
| `d1_ep3/` | TRACE-MoE, Transformer | G with three epochs | 50 |
| `d2/` | TRACE-MoE, Transformer | BE, DNE | 100 |
| `bilstm_ft/` | BiLSTM-DNN | base, N, G, P, F2 | 125 |
| `explore/` | TRACE-MoE, seed 42 | base, N, G, P, F2 (exploration; not results of the paper) | 25 |

### `scripts/`

| Script | Purpose |
|---|---|
| `_p8.py` | shared helpers: scores, metrics, decision rules |
| `p8_00_test.py` | unit tests of the helpers |
| `p8_01_stage1_decompose.py` | decomposition of the energy-score failure |
| `p8_02_finetune.py`, `p8_03_odin.py` | fine-tuning arms and rescoring; ODIN |
| `p8_04_stage2_summary.py` | summaries and verdicts of the fine-tuning runs |
| `p8_05_absorber_energy.py` | energy level of the absorbing class |
| `p8_06_stage1b_prior.py` | prior-corrected energy |
| `p8_07_cost.py` | scoring cost |
| `p8_10_saved_analyses.py` | analyses `A1` to `A11` |
| `p8_12_embeddings.py`, `p8_20_valall.py` | embeddings and validation scores |
| `p8_13_posthoc_analyses.py` | analyses `B1` to `B6` |
| `p8_14_d1d2_summary.py` | loss weight, epochs and the two further losses |
| `p8_17_posthoc2_analyses.py` | thresholds from the first half of the captures |
| `p8_18_nnguide.py` | neighbor-guided energy |
| `p8_19_calib_precision.py` | class-conditional thresholds and precision |
| `p8_21_ensemble_archive.py` | scores averaged over the seeds |
| `p8_22_ann_benchmark.py` | approximate nearest-neighbor search |
| `p8_23_archive_manifest.py`, `p8_29_integrity_check.py` | archive manifest and run integrity checks |
| `p8_24_cluster_inspect.py` | clusters among alerted windows |
| `p8_25_perclass_feature_thresholds.py`, `p8_27_pcfeat_intervals.py` | per-class thresholds on distance scores and their intervals |
| `p8_26_bilstm_summary.py` | BiLSTM-DNN fine-tuning summary |
| `p8_28_h9_bilstm.py` | H9 |
| `p8_30_heldout_logit.py`, `p8_31_heldout_predictions.py` | held-out output checks |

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
