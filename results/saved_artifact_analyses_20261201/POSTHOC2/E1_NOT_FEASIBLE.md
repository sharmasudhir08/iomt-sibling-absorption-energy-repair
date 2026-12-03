# E1 (seed ensembling of the saved detectors): not feasible from saved artifacts (2 Dec 2026)
Question: would averaging the detectors of the five seeds reduce the within-sibling variance?
Checked on runs/final/trace_moe_loao_T16_TCP_IP-DoS-UDP_seed42 and seed43 (arm N): the test arrays have different lengths (1,584,400 and 1,584,902 windows),
the per-class window counts differ (for example class 11: 342,527 vs 342,922), the first 200,000 labels differ, and scores.npz stores no window identifiers.
Windows therefore cannot be aligned across seeds from the saved artifacts. An ensemble would need re-scoring all windows with every detector (a new GPU pass);
this is outside the saved-artifact analyses and is listed as future work.
