# Protocol v2.1, amendment ODIN-wide (1 Dec 2026)


**Status:** ODIN is a reference score with no hypothesis, so no verdict changes.

## Problem found
In all 50 final ODIN runs (`runs/final/*/odin`), the chosen perturbation ε was the largest value in the grid (0.02). Mean validation MSP of known windows rose monotonically with ε (mean over runs: 0.053737 at ε = 0 up to 0.053807 at ε = 0.02). The input perturbation raises the maximum softmax by construction, so this selection rule, which uses no outlier data, may never reach an interior maximum.

## Pre-specified change (fixed before running)
- **New arm:** `odin_wide`, written to `runs/final/<run>/odin_wide/`. The original `odin` results are kept unchanged.
- **Grid:** ε ∈ {0, 0.0005, 0.001, 0.002, 0.005, 0.01, 0.02, 0.04, 0.08, 0.16, 0.32, 0.64, 1.28}. Temperature 1000; 20,000 known validation windows; the same selection rule (maximum mean MSP).
- **Test AUROC and FPR95** are computed at the chosen ε, at ε = 0 if the choice is at the edge, and at ε = 0.02 for continuity.
- **Decision rule:**
  - if the chosen ε is inside the grid in a run, report it;
  - if it is still the last value (1.28), report that the rule does not saturate and give AUROC at 0 and at the edge as the range;
  - report the share of runs at the edge.
- **Scope:** TRACE-MoE and Transformer, 5 attacks × 5 seeds = 50 runs. Inference only, on the saved the earlier study models.

## Code changes (backups `*.bak_pre_odinwide_20261201`)
- `config/paper8.yaml`: new `odin_wide` block.
- `scripts/p8_02_finetune.py`: arm `odin_wide`; the ODIN branch reads `cfg[arm]`; extra ε values via `also_score`. The base-folder guard (`_p8.check_base_dir`) refuses 1-epoch or non-canonical bases.
- `scripts/p8_04_stage2_summary.py`: treats `odin_wide` like `odin` (written to `odin.csv`).
- `scripts/_p8.py`: `check_base_dir`.
- **Hashes:** script, helper and config SHA-256 values change. They are recorded in each `odin_wide` `metrics.json`. The earlier 300 runs keep their recorded hashes.
