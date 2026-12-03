# Protocol amendment H9: per-class distance thresholds on the BiLSTM-DNN (written 3 December 2026, before the test)

Status: added after the main experiments; specified before its test. It is NOT one of the pre-specified hypotheses H1 to H8 and is reported separately.

## Where the hypothesis comes from (what had been seen)
- Exploratory analysis E9 (3 Dec 2026) on the saved TRACE-MoE and Transformer detectors: per-class thresholds on the kNN score raised DoS-UDP detection over one global threshold (+0.65 and +0.35 at a nominal 1% budget, all seeds), did little for MQTT-DDoS-Pub, and lowered detection of the three Benign-absorbed attacks.
- BiLSTM-DNN energy results from lane 11 (energy and per-class normalized energy).
- **Distance scores of the BiLSTM-DNN were already computed in the earlier study** (results_v3_paper3/p4_analyses_20261121/T3): pooled AUROC of kNN-50 was 0.978 (DoS-UDP) and 0.933 (MQTT-DDoS-Pub), FPR at 95% TPR 0.029 and 0.132; Mahalanobis 0.996 and 0.818. These were known before this text was written.
- What had NOT been computed: detection of the BiLSTM-DNN with per-class thresholds on a distance score, or with a global threshold at a Benign validation budget.

## Data and method (fixed)
- 25 saved BiLSTM-DNN detectors (five held-out attacks, seeds 42 to 46), arm base. No training.
- Same sampling as the Tier B extraction (evaluation half: up to 20,000 held-out, absorber and Benign windows and 60,000 known windows; class-balanced bank of at most 200,000 training windows) and as the validation pass (up to 20,000 validation windows per known class).
- Score: distance to the 50th nearest bank embedding (L2-normalized).
- Global threshold: quantile 1 - beta of the validation Benign scores. Per-class threshold: order statistic at level ceil((n+1)(1-beta))/n of the validation windows of the class (fewer than 30 windows: global threshold of all known validation windows), applied by predicted class.
- Quantity: per-seed difference in detection rate, per-class minus global, beta = 1%; percentile bootstrap over seeds (10,000), as in the main paper.

## Hypotheses and decision rules (fixed)
| H | Quantity | Supported | Opposite / not supported | Otherwise |
|---|---|---|---|---|
| H9a | gain on DoS-UDP | mean >= 0.10 and lower bound > 0 | upper bound < 0: opposite; upper bound < 0.10: not supported | inconclusive |
| H9b | gain on MQTT-DDoS-Pub stays small | upper bound < 0.10 | lower bound >= 0.10: not supported | inconclusive |
| H9c | change on the three Benign-absorbed attacks (mean) | upper bound < 0 | lower bound >= 0: not supported | inconclusive |

If the global threshold already detects most of DoS-UDP, H9a cannot be supported; this is reported as it falls and the rule is not changed.

## Reported without verdicts
Mahalanobis and energy scores, the 5% budget, alert rates on Benign and known test windows, and the global-threshold detection itself.
