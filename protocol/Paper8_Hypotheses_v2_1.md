# Paper 8: all hypotheses and decision criteria (Protocol v2.1, 30 Nov 2026)

Source of truth: `Paper8_Protocol_v2_FINAL.md` (sections 3 and 8) and `config/paper8.yaml` (`final.contrasts`, `stage1`, `stage2.h5`, `stage2.h6`). TRACE-MoE is primary; the Transformer gets the same verdicts as replication. BiLSTM-DNN appears in Stage 1 and E1 only.

## Common rules

- **Unit and interval:** the seed. Mean over seeds 42–46; 95% percentile bootstrap over seeds (10,000 resamples, rng seed 42). The attacks of a group are averaged within each seed before resampling. No p-values.
- **Test data:** **eval half**, i.e. the second half in time of each test file (primary). The full test set is secondary.
- **Group definitions:**
  - **flood**: TCP/IP DoS-UDP and MQTT-DDoS publish flood, absorbed by a high-energy flood sibling;
  - **Benign**: ARP spoofing, Recon-VulScan and MQTT-Malformed, absorbed by Benign.
- **Within-sibling AUROC:** held-out attack windows against the test windows of the sibling class only (sibling fixed in `results/stage1/siblings.json`).
- **Four-tier rule for an expected increase with margin δ:**
  - **SUPPORTED:** mean ≥ δ and lower bound > 0;
  - **NOT SUPPORTED (equivalent):** the whole interval lies within [−δ, +δ];
  - **NOT SUPPORTED (opposite):** upper bound < 0;
  - **INCONCLUSIVE:** otherwise.
- **Non-inferiority rule with margin δ:** SUPPORTED if the lower bound > −δ, otherwise NOT SUPPORTED.

## Stage 1: diagnosis (already completed before the protocol on the 75 saved the earlier study runs; reported as such)

| H | Statement | Quantity | Decision criterion | Result |
|---|---|---|---|---|
| H1 | Per-class normalisation raises flood AUROC | A_pool_z − A_pool_raw, floods | Four-tier, δ = 0.05 | TRACE-MoE SUPPORTED (+0.314 [0.155, 0.488]); Transformer INCONCLUSIVE; BiLSTM-DNN SUPPORTED |
| H2 | Sibling absorption remains | A_sib_raw, floods | SUPPORTED if mean < 0.60 and upper bound < 0.70; NOT SUPPORTED if lower bound ≥ 0.70; else INCONCLUSIVE | TRACE-MoE INCONCLUSIVE (0.627); Transformer SUPPORTED (0.423); BiLSTM-DNN NOT SUPPORTED (0.800) |
| E1 | Absorber energy level predicts detection (exploratory, post hoc) | Spearman(absorber validation-energy percentile, pooled AUROC) | Descriptive | −0.850 [−0.908, −0.749] over 75 runs |

## Stage 1b: mechanism (saved scores, CPU; pre-specified)

| H | Statement | Quantity | Decision criterion |
|---|---|---|---|
| H7 | Prior-corrected energy raises flood AUROC | A_pool_pc − A_pool_raw, floods, per model | Four-tier, δ = 0.05 |
| H8 | Prior correction does not hurt Benign-absorbed attacks | A_pool_pc − A_pool_raw, Benign group | SUPPORTED if lower bound > −0.05 |
| E1b | E1 recomputed with prior-corrected energy | Spearman | Descriptive |

## Stage 2: repair (final runs, eval half; pre-specified in v2.1)

| H | Statement | Contrast | Metric | Group | Decision criterion |
|---|---|---|---|---|---|
| **H3a** | VOS outliers repair flood absorption beyond plain fine-tuning | G − N | within-sibling AUROC | flood | Four-tier, δ = 0.02 |
| **H3b** | The repair improves on the saved the earlier study model | G − base | within-sibling AUROC | flood | Four-tier, δ = 0.05 |
| **H3c** | NPOS outliers repair Benign absorption beyond plain fine-tuning | P − N | within-sibling AUROC | Benign | Four-tier, δ = 0.02 |
| **H3d** | Double edge: VOS outliers do not help Benign absorption (expected **opposite**) | G − N | within-sibling AUROC | Benign | Four-tier, δ = 0.02 (the opposite or equivalent tier confirms the double edge) |
| H3e | Family-aware outliers beat generic VOS outliers on floods (expected not supported) | F2 − G | within-sibling AUROC | flood | Four-tier, δ = 0.02 |
| **H4a** | G keeps known-class accuracy | G − base | known-class 19-class macro-F1 | all | Non-inferiority, δ = 0.01 (1 point); gates H3a and H3b |
| **H4b** | P keeps known-class accuracy | P − base | known-class macro-F1 | all | Non-inferiority, δ = 0.01; gates H3c |
| **H5** | E1 holds prospectively on new models | Spearman(absorber percentile, pooled AUROC) over arms N, G, P, F2 × 2 models × 5 attacks × 5 seeds | — | all | SUPPORTED if ρ < 0 and bootstrap upper bound < −0.30; NOT SUPPORTED if lower bound > 0; else INCONCLUSIVE |

## Stage 3: deployment (pre-specified)

| H | Statement | Quantity | Decision criterion |
|---|---|---|---|
| **H6** | G makes floods detectable at an operator budget | Held-out flood detection at a 1% Benign validation budget with the **per-class (z) score**, G − base, TRACE-MoE | Four-tier, δ = 0.10, **and** a mean Benign test alert rate of G ≤ 2 × budget (≤ 2%); otherwise the verdict carries "(Benign alert rate above 2× budget)" |
| — | Benign validation-to-test alert gap | Benign test alert rate at 1% and 5% budgets per arm | Descriptive |
| — | Cost | Energy vs kNN: memory and CPU ms per window | Descriptive |
| — | ODIN, MSP, per-epoch curves, seed spread | — | Descriptive |

## Claims allowed by the outcomes

- **Absorber-specific repair:** claimed if H3a and H3c are supported, with H4a and H4b supported.
- **Double edge of the generic repair:** H3d opposite or equivalent.
- **Family-aware synthesis:** claimed only if H3e is supported; otherwise reported as tested and not better.
- **Diagnosis confirmed:** H5.
- **Deployable on floods:** H6.
- **Mechanism (training prior):** H7 and H8.
