# Paper 8, amendment: class-conditional (conformal-style) calibration and low-FPR precision/recall (2 Dec 2026)
**Status:** EXPLORATORY, post hoc, Supplement only; no change to protocol v2.1, hypotheses or verdicts. CPU only, on the saved per-window scores `runs/final/<run>/<arm>/scores.npz` (250 runs: 2 models x 5 attacks x 5 seeds x arms base, N, G, P, F2). Written BEFORE the analysis is run.

## E4 class-conditional (Mondrian split-conformal style) thresholds
Unfamiliarity u(x) = -energy(x). For each predicted class c a threshold t_c is set at the level q = min(1, ceil((n_c + 1)(1 - beta)) / n_c) of the calibration scores, beta in {1%, 5%}; a window predicted as c raises an alert if u(x) > t_c. Two calibration sets (validation windows only, never test):
- **conf-true:** validation windows whose TRUE class is c (class-conditional coverage: about 1 - beta of the known windows of class c are kept);
- **conf-pred:** validation windows PREDICTED as c (the binning of the official per-class score, but with class quantiles instead of a mean and SD).
Classes with fewer than 30 calibration windows use the global threshold of all known validation windows (same rule as the official normalization). Reference rows: official raw global threshold (validation Benign) and official per-class z score.
Metrics on the evaluation half: detection rate of the held-out attack; alert rate on Benign test windows; alert rate on all known test windows. Seed-mean per attack and group (floods, other three); 95% seed bootstrap for contrasts conf-true minus z and conf-pred minus z (no verdicts).

## E5 precision and recall at low false-positive rates
Global thresholds on u(x) (raw and per-class z), set at beta in {1%, 5%} on (a) Benign validation windows (the official budget) and (b) ALL known validation windows (false-positive rate over known traffic, "FPR <= 1%").
Recall = share of held-out windows flagged. FPR_known = share of known test windows flagged. Precision (PPV) depends on prevalence: reported at the natural prevalence of the evaluation half and at fixed prevalences pi in {0.5, 0.1, 0.01}: PPV = pi*recall / (pi*recall + (1 - pi)*FPR_known). Seed-mean per attack.

## Checks and uniformity
Self-check: the official raw global-Benign detection and Benign alert rate recomputed here must reproduce results/stage2/final_eval/stage3.csv (max abs diff < 1e-6). All 250 cells must exist; no partial table. Output: results/saved_artifact_analyses_20261201/POSTHOC2/E4_E5/.

## Addendum 2 Dec 2026 (audit D18)
- Class-conditional thresholds now use the exact order statistic (numpy quantile method "higher") at level ceil((n+1)(1-beta))/n. The first run (linear interpolation) is kept in E4_E5/full; the tables use E4_E5/full_higher. Raw-global self-check against stage3.csv: max difference 1e-16.
- Known instability: a class with fewer than 30 validation windows uses the global threshold of all known validation windows; Transformer, Recon-VulScan, seed 46, arm G (97% of validation Benign windows predicted as Ping-Sweep, 6 validation windows) gives a Benign alert rate of 98.8% at 5%.
