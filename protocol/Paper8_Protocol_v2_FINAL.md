# Paper 8 protocol, version 2: FINAL design (30 Nov 2026)

**Status:** final design. It supersedes Protocol v1 and its amendments 1–4, which remain as the development record. Locked by SHA-256 in `Paper8_Protocol_v2_LOCK.txt` **before any final run**. Every later revision is dated and gives a reason.

## 1. Evidence the design is based on (`results/` and `runs/`, studied 30 Nov 2026)

| Source | What it showed |
|---|---|
| `results/stage1` (75 saved the earlier study runs) | Floods are absorbed by their sibling (DoS-UDP → DDoS-UDP 1.000; MQTT-DDoS publish → MQTT-DoS publish 0.985); ARP, VulScan and Malformed are absorbed by Benign. H1: per-class normalisation helps floods (TRACE-MoE +0.31) but hurts Benign-absorbed attacks (−0.14 to −0.39). H2 mixed |
| `results/stage1_exploratory` (E1) | Absorber energy percentile vs AUROC: Spearman −0.85 (75 runs), −0.76 to −0.77 per architecture |
| `results/stage2/smoke` (DoS-UDP, seed 42, 1 epoch, full test set) | Within-sibling AUROC: base 0.188; N 0.841; **G 0.941**; P 0.624; F2 0.523; F3 0.255; F 0.008. Known-class F1 within ±0.01 of base for all arms |
| | Per-class (z) score at Benign budgets: **G detects 0.679 (1%) and 0.882 (5%) at Benign test alert rates of 0.005 and 0.049**. base 0.000; N 0.000 / 0.255; P 0.000 / 0.117; F2 0.000 / 0.000 |
| | The raw energy score detects 0.000 at Benign budgets in every arm (floods have more energy than Benign) |
| `results/stage2/gpucheck` (TRACE-MoE and Transformer) | All arms run on CUDA (peak about 230 MB per process); per-epoch checkpoints written; Windows rename lock handled |
| Launch attempt of 30 Nov, 22:26 | Bug: comma lists passed as one string under `powershell -File`. Fixed and tested; no training had started |

## 2. Final design

- **Scope:** the 5 the earlier study held-out attacks and their saved models. No other model family or attack is part of this study.
- **Models:** TRACE-MoE (primary), Transformer (replication), BiLSTM-DNN (Stage 1 diagnosis only).
- **Seeds:** 42–46, all five.
- **Arms:**

| Arm | Role |
|---|---|
| base | Saved the earlier study model, re-scored in float32 |
| N | Plain fine-tuning: controls for extra training |
| **G** | **Primary repair:** energy-margin fine-tuning with generic virtual outliers (VOS-style) |
| P | Non-parametric generic outliers (NPOS-style) |
| F2 | Family-aware outliers (far extrapolation, flood classes only) |
| odin | Reference (saved models) |

- **Training:** 5 epochs; **epoch 5 is the primary result** (per-epoch checkpoints are descriptive only); λ = 0.1; per-class margins; settings in `config/paper8.yaml`.
- **Primary test subset: the eval half** (second half, in time order, of each test file).
  - Reason: the dev half and the full test set of DoS-UDP seed 42 were seen in the smoke tests.
  - The full set and the dev half are reported as secondary.

## 3. Hypotheses (final)

All verdicts: bootstrap over seeds (10,000, rng 42), attacks of a seed kept together, four-tier rule, no p-values. TRACE-MoE is primary; the Transformer gets the same verdicts as replication.

| H | Contrast | Metric | Rule | Question answered |
|---|---|---|---|---|
| **H3a** | G − N | within-sibling AUROC | ≥ 0.02, lower bound > 0 | Does outlier energy training add beyond plain fine-tuning? |
| **H3b** | G − base | within-sibling AUROC | ≥ 0.05, lower bound > 0 | Does the repair fix the saved the earlier study model? |
| H3c | F2 − G | within-sibling AUROC | ≥ 0.02, lower bound > 0 | Does family knowledge add beyond generic outliers? (Smoke suggests not; reported honestly) |
| H3d | P − G | within-sibling AUROC | ≥ 0.02, lower bound > 0 | Does a non-parametric generic outlier help over parametric? |
| **H4a** | G − base | known-class 19-class macro-F1 | lower bound > −0.01 | Is known-class accuracy kept? (gates H3a and H3b) |
| H4b | F2 − base | known-class F1 | lower bound > −0.01 | Same for F2 |
| **H5** | all fine-tuned arms (N, G, P, F2) × 2 models | Spearman(absorber validation-energy percentile, pooled AUROC) | < 0 with upper bound < −0.30 | Does the E1 relation hold on new models? |
| **H6** | G − base | held-out flood detection at a 1% Benign validation budget, **per-class (z) score** | ≥ 0.10, lower bound > 0, and Benign test alert rate ≤ 2 × budget | Is the repair deployable at an operator's budget? |
| H7, H8 | Stage 1b (prior-corrected energy) | as in Protocol v1 | as in Protocol v1 | Is the energy-level problem caused by the logit-adjusted prior? |

**Descriptive:**
- every score (raw, z, prior-corrected, MSP, ODIN);
- per-epoch curves;
- Benign validation-to-test alert gap;
- seed-to-seed spread;
- cost of energy vs kNN.

## 4. Claims

- **May claim:** the absorber-energy diagnosis (E1, H5); the effect of outlier energy training (H3a, H3b, H4a); deployability with per-class thresholds (H6); the mechanism (H7, H8). Family-aware synthesis is claimed only if H3c holds; otherwise it is reported as a tested idea that did not beat generic outliers.
- **May not claim:** that absorption is new (Cruz 2017; Souza 2025).

## 5. Runs (`run_p8_lane.ps1`, tag `final`)

| Lane | Content | Estimated GPU time |
|---|---|---|
| A | TRACE-MoE, seeds 42, 43, 44 × 5 attacks × arms base, N, G, P, F2 + ODIN | about 12 h |
| B | TRACE-MoE, seeds 45, 46 | about 8 h |
| C (after lane A or B ends) | Transformer, seeds 42–46 | about 10 h |

Two lanes in parallel (about 230 MB GPU each; about 5 GB RAM each while building windows). Stage 1b runs on the CPU when RAM allows.

## 6. After the runs

1. `p8_04 --tag final --subset eval` (primary) and `--subset full`.
2. Stage 1b.
3. Cost measurement.
4. Figures and tables from the result files.
5. Claim-to-evidence table.
6. Write-up.

## 7. Pre-run exploration (30 Nov 2026; smoke category, never reported)

- **Run:** tag `explore`; TRACE-MoE; base seed 42; all 5 attacks; arms base, N, G, P, F2; a shortened schedule (2 epochs × 1,500 steps) that differs from the final 5 full epochs.
- **Use:** read on the **dev half only**. Smoke category; never reported.
- **Possible outcome:** the final design may be revised once (v2.1) before any final run. Such a revision will be dated, with its reason and new hashes.
- **Final hypotheses:** they use the **eval half**, which no exploration or smoke decision reads.

## 8. Version 2.1 (30 Nov 2026, 23:40): design fixed from the 5-attack half run (dev half only)

**Half-run evidence** (TRACE-MoE, seed 42, 1 epoch, dev half; `results/stage2/explore_dev_table.csv`). Within-sibling AUROC:

| Attack (absorber) | base | N | G | P | F2 |
|---|---|---|---|---|---|
| DoS-UDP (flood sibling) | 0.19 | 0.73 | **0.94** | 0.53 | 0.51 |
| MQTT-DDoS-Pub (flood sibling) | 0.57 | 0.58 | **0.62** | 0.62 | 0.61 |
| ARP (Benign) | 0.56 | 0.53 | 0.26 | **0.66** | 0.58 |
| Malformed (Benign) | 0.68 | 0.64 | 0.73 | **0.89** | 0.66 |
| VulScan (Benign) | 0.43 | 0.41 | 0.31 | 0.46 | **0.54** |

- Known-class F1: every arm ≥ base (+0.003 to +0.013).
- At a 1% Benign budget with per-class thresholds, only G makes the floods detectable (DoS-UDP 0.43 vs 0.00).
- Benign test alert rates are about 2–3.6% at a nominal 1%.

**Decisions (v2.1):**
1. **Hypotheses grouped by absorber type**, as the absorber-energy diagnosis predicts. Flood group: DoS-UDP, MQTT-DDoS-Pub. Benign group: ARP, VulScan, Malformed.
   - H3a: G − N, floods.
   - H3b: G − base, floods.
   - H3c: P − N, Benign group.
   - H3d: G − N, Benign group (double edge; expected opposite).
   - H3e: F2 − G, floods.
   - H4a, H4b: G and P non-inferior.
   - H5 and H6 as in v2 (H6 on floods, G, per-class score).
2. **Primary repair is absorber-specific:** G for high-energy flood absorption, P for Benign absorption. F2 is kept as a tested comparator.
3. **Training schedule: 1 epoch** (final runs = the half-run schedule), so the design is tested on the schedule it was explored with. Seeds 42–46; eval half primary.
4. **Limitation stated in the paper:** the absorber of an unseen attack is unknown before it appears. Choosing G or P per absorber is therefore a diagnostic result, not yet a deployable selection rule. A combined outlier source is future work.
