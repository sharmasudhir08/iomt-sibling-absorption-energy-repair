# Stage 1b: prior-corrected energy (protocol v1)

| hypothesis   | model       |   mean |      lo |     hi |   seeds_positive | verdict                          |
|:-------------|:------------|-------:|--------:|-------:|-----------------:|:---------------------------------|
| H7           | trace_moe   | 0.0448 |  0.0174 | 0.0706 |                5 | INCONCLUSIVE                     |
| H8           | trace_moe   | 0.0134 |  0.0068 | 0.0207 |                5 | SUPPORTED (no loss beyond -0.05) |
| H7           | transformer | 0.1032 |  0.0334 | 0.1770 |                4 | SUPPORTED                        |
| H8           | transformer | 0.0086 |  0.0067 | 0.0103 |                5 | SUPPORTED (no loss beyond -0.05) |
| H7           | bilstm_dnn  | 0.0053 | -0.0300 | 0.0503 |                2 | INCONCLUSIVE                     |
| H8           | bilstm_dnn  | 0.1283 |  0.1067 | 0.1498 |                5 | SUPPORTED (no loss beyond -0.05) |

E1b (descriptive): Spearman absorber percentile vs AUROC raw -0.850, prior-corrected -0.811 (75 runs)

|                                            |   A_pool_raw |   A_pool_pc |   A_sib_raw |   A_sib_pc |
|:-------------------------------------------|-------------:|------------:|------------:|-----------:|
| ('bilstm_dnn', 'ARP_Spoofing')             |       0.8574 |      0.9813 |      0.5472 |     0.7272 |
| ('bilstm_dnn', 'MQTT-DDoS-Publish_Flood')  |       0.3342 |      0.4447 |      0.6197 |     0.6187 |
| ('bilstm_dnn', 'MQTT-Malformed_Data')      |       0.9058 |      0.9684 |      0.676  |     0.7858 |
| ('bilstm_dnn', 'Recon-VulScan')            |       0.7278 |      0.9261 |      0.5074 |     0.6065 |
| ('bilstm_dnn', 'TCP_IP-DoS-UDP')           |       0.6649 |      0.565  |      0.9809 |     0.981  |
| ('trace_moe', 'ARP_Spoofing')              |       0.9658 |      0.9841 |      0.6196 |     0.7197 |
| ('trace_moe', 'MQTT-DDoS-Publish_Flood')   |       0.3257 |      0.4285 |      0.5989 |     0.5989 |
| ('trace_moe', 'MQTT-Malformed_Data')       |       0.981  |      0.989  |      0.7098 |     0.8354 |
| ('trace_moe', 'Recon-VulScan')             |       0.9692 |      0.9831 |      0.4896 |     0.6169 |
| ('trace_moe', 'TCP_IP-DoS-UDP')            |       0.3139 |      0.3007 |      0.6548 |     0.6548 |
| ('transformer', 'ARP_Spoofing')            |       0.9821 |      0.989  |      0.7905 |     0.9092 |
| ('transformer', 'MQTT-DDoS-Publish_Flood') |       0.1159 |      0.4719 |      0.591  |     0.5908 |
| ('transformer', 'MQTT-Malformed_Data')     |       0.9816 |      0.9894 |      0.5885 |     0.8073 |
| ('transformer', 'Recon-VulScan')           |       0.9743 |      0.9853 |      0.4943 |     0.7563 |
| ('transformer', 'TCP_IP-DoS-UDP')          |       0.6673 |      0.5178 |      0.2547 |     0.255  |