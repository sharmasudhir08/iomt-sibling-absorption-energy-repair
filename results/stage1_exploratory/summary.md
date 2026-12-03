# EXPLORATORY (post hoc): absorber energy level vs energy-score AUROC

Pattern noticed after Stage 1; not a pre-specified test. Bootstrap over runs (runs are not independent: 5 seeds x 5 attacks x 3 models), so intervals are optimistic.

| group       |   n_runs |   spearman |     lo |     hi |
|:------------|---------:|-----------:|-------:|-------:|
| all         |       75 |     -0.850 | -0.908 | -0.749 |
| bilstm_dnn  |       25 |     -0.756 | -0.913 | -0.491 |
| trace_moe   |       25 |     -0.759 | -0.902 | -0.453 |
| transformer |       25 |     -0.768 | -0.931 | -0.439 |

|                                            |   absorber_val_pct |   A_pool_raw |   absorbed_share |
|:-------------------------------------------|-------------------:|-------------:|-----------------:|
| ('bilstm_dnn', 'ARP_Spoofing')             |              0.091 |        0.857 |            0.42  |
| ('bilstm_dnn', 'MQTT-DDoS-Publish_Flood')  |              0.809 |        0.334 |            0.877 |
| ('bilstm_dnn', 'MQTT-Malformed_Data')      |              0.128 |        0.906 |            0.436 |
| ('bilstm_dnn', 'Recon-VulScan')            |              0.357 |        0.728 |            0.3   |
| ('bilstm_dnn', 'TCP_IP-DoS-UDP')           |              0.705 |        0.665 |            0.982 |
| ('trace_moe', 'ARP_Spoofing')              |              0.05  |        0.966 |            0.59  |
| ('trace_moe', 'MQTT-DDoS-Publish_Flood')   |              0.756 |        0.326 |            0.985 |
| ('trace_moe', 'MQTT-Malformed_Data')       |              0.035 |        0.981 |            0.483 |
| ('trace_moe', 'Recon-VulScan')             |              0.02  |        0.969 |            0.381 |
| ('trace_moe', 'TCP_IP-DoS-UDP')            |              0.67  |        0.314 |            1     |
| ('transformer', 'ARP_Spoofing')            |              0.022 |        0.982 |            0.592 |
| ('transformer', 'MQTT-DDoS-Publish_Flood') |              0.946 |        0.116 |            0.984 |
| ('transformer', 'MQTT-Malformed_Data')     |              0.025 |        0.982 |            0.495 |
| ('transformer', 'Recon-VulScan')           |              0.024 |        0.974 |            0.332 |
| ('transformer', 'TCP_IP-DoS-UDP')          |              0.249 |        0.667 |            1     |