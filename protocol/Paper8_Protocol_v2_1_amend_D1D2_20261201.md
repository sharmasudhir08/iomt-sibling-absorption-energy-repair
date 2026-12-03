# Paper 8, Protocol v2.1 amendment D1/D2 (1 Dec 2026, written BEFORE any D1/D2 run)

**Status:** design fixed here; implementation and runs next session, AFTER Tier B (GPU) has finished.
**Label:** all D1/D2 results are EXPLORATORY (post hoc, added after the main results). They go to the Supplementary Material, are
reported in full whatever their direction, and never change the pre-specified verdicts H1 to H8.

## D1: sensitivity of the repair to its training settings
Question: are the inconclusive flood results caused by the fixed settings (lambda = 0.1, one epoch)?
- Model: TRACE-MoE. Arm: G (the H3a/H3b/H6 arm). Seeds 42 to 46.
- Attacks: TCP_IP-DoS-UDP (flood) and ARP_Spoofing (absorbed by Benign in every seed, per analysis B1).
- Settings: lambda in {0.05, 0.2} with one epoch; and three epochs with lambda = 0.1 (last epoch evaluated).
  The existing final runs give lambda = 0.1, one epoch. Everything else as Protocol v2.1.
- Runs: 2 lambda x 2 attacks x 5 seeds = 20; 3 epochs: 2 attacks x 5 seeds = 10. About 3 GPU hours.
- Report: within-sibling and pooled AUROC (evaluation half), known-class macro-F1, mean over seeds with 95% seed bootstrap
  interval, against the final runs of the same seeds. No verdict tiers (descriptive).

## D2: class-energy-aware repair arms (both verified on 1 Dec 2026)
1. **BE (balanced energy regularization;** Choi, Jeong and Choi, CVPR 2023, arXiv 2306.10485): the outlier term of the
   energy-margin loss is weighted per class by a class-specific prior, so classes that attract more outliers are
   regularized more strongly. Adaptation: our outliers are synthetic (arm G's virtual outliers), so the weight uses the
   class an outlier is generated from. Exact weighting formula to be taken from the paper before implementation.
2. **DNE (dual-normalized energy;** Miao, Pang, Zheng and Bai, NeurIPS 2024, arXiv 2410.20807, "AdaptOD"): energy
   normalized class-wise and sample-wise in the training loss. Only the training-time loss is adapted; the test-time
   dynamic outlier adaptation is NOT used, because it adapts on test windows. Exact formula from the paper first.
- Model: TRACE-MoE. All five attacks (needed for the flood and Benign-group contrasts). Seeds 42 to 46. One epoch,
  lambda = 0.1, margins and outlier counts as arm G.
- Runs: 2 arms x 5 attacks x 5 seeds = 50. About 3 GPU hours.
- Report: the same quantities as Table III and Table II contrasts (BE - N, DNE - N, BE - G, DNE - G; floods and Benign
  group, fixed sibling and per-seed absorber), descriptive, in the Supplementary Material.

## Before running (next session)
1. Read both papers in full (PDFs to the knowledge base); write the exact loss formulas into this file.
2. Implement arms BE and DNE in scripts/p8_02_finetune.py (new ARM_CODE entries; arms N, G, P, F2 unchanged).
3. Smoke test on one unit (TRACE-MoE, DoS-UDP, seed 42), labelled SMOKE, not reported.
4. Then the full D1 and D2 runs (about 6 GPU hours in total).

## Implementation (1 Dec 2026, 16:05; before any D1/D2 result exists)
Code: scripts/p8_02_finetune.py (arms BE, DNE; option --lambda-energy for D1 tags only; lambda now recorded in metrics.json)
and scripts/_p8.py (balanced_energy_loss, dual_normalized_energy_loss). Backups *.bak_pre_D2_20261201.
Formulas as below.
- Outliers for BE and DNE: the virtual outliers of arm G (same pool, 64 per batch), so only the loss differs from G.
- BE (Choi et al., Eq. 7), our sign convention S = logsumexp (higher = known):
  L = mean relu(m_in[y] - S_in)^2 + mean z * relu(S_out - (m_out[c] - alpha_c * z))^2, lambda = 0.1 (paper default).
  z = Z_gamma = sum_j softmax_j(outlier) * L1norm(prior_j^gamma), detached (the paper does not say; we detach).
  prior = share of 8,192 virtual outliers predicted as each class by the starting (saved) model, +1 smoothing, computed once.
  gamma = 0.75 (paper default for long-tailed data); alpha_c = beta * K * (m_in_c - m_out_c), beta = 0.05 (paper appendix).
- DNE (Miao et al., Eqs. 6-10), training loss only (test-time DODA not used: it adapts on test windows):
  joint batch of 256 known windows and 64 virtual outliers; L = L_S + L_C with margins 1/0 (class-wise) and k/b_in / 0
  (sample-wise) as in the paper; weight 1 as in the paper (lambda_dne = 1).
- D1 tags d1_lam0.05, d1_lam0.2, d1_ep3; D2 tag d2. Never written to runs/final.
- Smoke test (one unit, 150 steps, 20,000 evaluation windows, tag smoke, never reported): logs/smoke_D2_20261201.txt.
- Tonight: run_p8_tonight_lane1.ps1 (Tier B, then D2 seeds 45-46) and run_p8_tonight_lane2.ps1 (D1, then D2 seeds 42-44).
