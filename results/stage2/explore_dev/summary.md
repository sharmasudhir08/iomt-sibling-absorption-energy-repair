# Paper 8 Stage 2 summary (explore, test subset: dev)

## Per arm

| run                                               | model     | attack                  |   seed | arm   |   A_pool_pc |   A_sib_pc |   A_pool_raw |   A_pool_z |   A_sib_raw |   A_sib_z |   A_pool_msp |   FPR95_pool_raw |   known_macro_f1_19 |   absorbed_by_sibling |   heldout_called_attack | absorber               |   absorber_share |   absorber_val_pct |   seconds |
|:--------------------------------------------------|:----------|:------------------------|-------:|:------|------------:|-----------:|-------------:|-----------:|------------:|----------:|-------------:|-----------------:|--------------------:|----------------------:|------------------------:|:-----------------------|-----------------:|-------------------:|----------:|
| trace_moe_loao_T16_ARP_Spoofing_seed42            | trace_moe | ARP_Spoofing            |     42 | base  |      0.9695 |     0.6652 |       0.9027 |     0.7219 |      0.5551 |    0.6360 |       0.9497 |           0.2119 |              0.8353 |                0.5637 |                  0.3484 | Benign                 |           0.5637 |             0.1642 |   30.2000 |
| trace_moe_loao_T16_ARP_Spoofing_seed42            | trace_moe | ARP_Spoofing            |     42 | F2    |      0.9381 |     0.6521 |       0.8293 |     0.5687 |      0.5836 |    0.5459 |       0.8523 |           0.4195 |              0.8484 |                0.5544 |                  0.4097 | Benign                 |           0.5544 |             0.2113 |  221.4000 |
| trace_moe_loao_T16_ARP_Spoofing_seed42            | trace_moe | ARP_Spoofing            |     42 | G     |      0.9657 |     0.3140 |       0.8672 |     0.4991 |      0.2568 |    0.5027 |       0.8716 |           0.2454 |              0.8512 |                0.5706 |                  0.4178 | Benign                 |           0.5706 |             0.0174 |  158.5000 |
| trace_moe_loao_T16_ARP_Spoofing_seed42            | trace_moe | ARP_Spoofing            |     42 | N     |      0.9816 |     0.6153 |       0.9461 |     0.7844 |      0.5315 |    0.7275 |       0.9194 |           0.2625 |              0.8502 |                0.5775 |                  0.3646 | Benign                 |           0.5775 |             0.0384 |  138.0000 |
| trace_moe_loao_T16_ARP_Spoofing_seed42            | trace_moe | ARP_Spoofing            |     42 | P     |      0.9871 |     0.6886 |       0.9854 |     0.8974 |      0.6586 |    0.7956 |       0.8367 |           0.0408 |              0.8520 |                0.5556 |                  0.3785 | Benign                 |           0.5556 |             0.0384 |  156.4000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed42 | trace_moe | MQTT-DDoS-Publish_Flood |     42 | base  |      0.6928 |     0.5646 |       0.4997 |     0.5513 |      0.5646 |    0.5646 |       0.3771 |           0.7452 |              0.8382 |                0.9855 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9855 |             0.5075 |   29.9000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed42 | trace_moe | MQTT-DDoS-Publish_Flood |     42 | F2    |      0.4455 |     0.6086 |       0.4279 |     0.4902 |      0.6086 |    0.6086 |       0.3127 |           0.6614 |              0.8385 |                0.9605 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9605 |             0.6292 |  193.7000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed42 | trace_moe | MQTT-DDoS-Publish_Flood |     42 | G     |      0.4398 |     0.6197 |       0.4363 |     0.5632 |      0.6197 |    0.6197 |       0.2473 |           0.5781 |              0.8418 |                0.9990 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9990 |             0.5477 |  130.6000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed42 | trace_moe | MQTT-DDoS-Publish_Flood |     42 | N     |      0.5491 |     0.5823 |       0.4534 |     0.5883 |      0.5823 |    0.5822 |       0.4244 |           0.7072 |              0.8410 |                0.9910 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9910 |             0.5224 |  123.8000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed42 | trace_moe | MQTT-DDoS-Publish_Flood |     42 | P     |      0.3533 |     0.6152 |       0.3507 |     0.4836 |      0.6152 |    0.6152 |       0.2540 |           0.6639 |              0.8436 |                0.9962 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9962 |             0.6300 |  128.2000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed42     | trace_moe | MQTT-Malformed_Data     |     42 | base  |      0.9867 |     0.8158 |       0.9832 |     0.7888 |      0.6810 |    0.7450 |       0.9816 |           0.0485 |              0.7934 |                0.5173 |                  0.3453 | Benign                 |           0.5173 |             0.0268 |   29.5000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed42     | trace_moe | MQTT-Malformed_Data     |     42 | F2    |      0.9899 |     0.7984 |       0.9875 |     0.7258 |      0.6596 |    0.6640 |       0.9742 |           0.0352 |              0.7890 |                0.5173 |                  0.3995 | Benign                 |           0.5173 |             0.0226 |  197.0000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed42     | trace_moe | MQTT-Malformed_Data     |     42 | G     |      0.9921 |     0.8365 |       0.9902 |     0.7297 |      0.7259 |    0.7035 |       0.9881 |           0.0288 |              0.8051 |                0.5520 |                  0.3753 | Benign                 |           0.5520 |             0.0214 |  128.5000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed42     | trace_moe | MQTT-Malformed_Data     |     42 | N     |      0.9847 |     0.7685 |       0.9814 |     0.7803 |      0.6442 |    0.7013 |       0.9841 |           0.0451 |              0.7956 |                0.5473 |                  0.3672 | Benign                 |           0.5473 |             0.0263 |  125.0000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed42     | trace_moe | MQTT-Malformed_Data     |     42 | P     |      0.9939 |     0.9020 |       0.9947 |     0.8521 |      0.8893 |    0.8059 |       0.9904 |           0.0146 |              0.8158 |                0.5520 |                  0.3857 | Benign                 |           0.5520 |             0.0281 |  128.5000 |
| trace_moe_loao_T16_Recon-VulScan_seed42           | trace_moe | Recon-VulScan           |     42 | base  |      0.9821 |     0.4799 |       0.9747 |     0.6466 |      0.4331 |    0.5667 |       0.9791 |           0.0998 |              0.8545 |                0.4823 |                  0.4547 | Benign                 |           0.4823 |             0.0158 |   31.7000 |
| trace_moe_loao_T16_Recon-VulScan_seed42           | trace_moe | Recon-VulScan           |     42 | F2    |      0.9874 |     0.6795 |       0.9793 |     0.6638 |      0.5402 |    0.6333 |       0.9553 |           0.0915 |              0.8550 |                0.5177 |                  0.4567 | Benign                 |           0.5177 |             0.0203 |  205.1000 |
| trace_moe_loao_T16_Recon-VulScan_seed42           | trace_moe | Recon-VulScan           |     42 | G     |      0.9831 |     0.4495 |       0.9814 |     0.6219 |      0.3122 |    0.5149 |       0.9820 |           0.0311 |              0.8574 |                0.5059 |                  0.4685 | Benign                 |           0.5059 |             0.0155 |  143.2000 |
| trace_moe_loao_T16_Recon-VulScan_seed42           | trace_moe | Recon-VulScan           |     42 | N     |      0.9792 |     0.4464 |       0.9635 |     0.6341 |      0.4051 |    0.5000 |       0.9769 |           0.1563 |              0.8666 |                0.5177 |                  0.4606 | Benign                 |           0.5177 |             0.0178 |  156.9000 |
| trace_moe_loao_T16_Recon-VulScan_seed42           | trace_moe | Recon-VulScan           |     42 | P     |      0.9849 |     0.5848 |       0.9832 |     0.6395 |      0.4574 |    0.4947 |       0.9432 |           0.0363 |              0.8718 |                0.5098 |                  0.4843 | Benign                 |           0.5098 |             0.0186 |  137.0000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed42          | trace_moe | TCP_IP-DoS-UDP          |     42 | base  |      0.1826 |     0.1943 |       0.1988 |     0.2420 |      0.1943 |    0.1943 |       0.5534 |           0.8339 |              0.7859 |                1.0000 |                  1.0000 | TCP_IP-DDoS-UDP        |           1.0000 |             0.4196 |   29.4000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed42          | trace_moe | TCP_IP-DoS-UDP          |     42 | F2    |      0.2495 |     0.5103 |       0.2564 |     0.5104 |      0.5103 |    0.5103 |       0.3643 |           0.8728 |              0.7894 |                1.0000 |                  1.0000 | TCP_IP-DDoS-UDP        |           1.0000 |             0.7208 |  190.4000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed42          | trace_moe | TCP_IP-DoS-UDP          |     42 | G     |      0.3585 |     0.9393 |       0.3664 |     0.9362 |      0.9394 |    0.9395 |       0.4260 |           0.6921 |              0.7857 |                1.0000 |                  1.0000 | TCP_IP-DDoS-UDP        |           1.0000 |             0.7249 |  133.3000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed42          | trace_moe | TCP_IP-DoS-UDP          |     42 | N     |      0.3053 |     0.7319 |       0.3332 |     0.7488 |      0.7319 |    0.7319 |       0.4600 |           0.7241 |              0.7963 |                1.0000 |                  1.0000 | TCP_IP-DDoS-UDP        |           1.0000 |             0.7373 |  126.1000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed42          | trace_moe | TCP_IP-DoS-UDP          |     42 | P     |      0.2654 |     0.5341 |       0.2781 |     0.5605 |      0.5341 |    0.5342 |       0.6381 |           0.8656 |              0.7867 |                1.0000 |                  1.0000 | TCP_IP-DDoS-UDP        |           1.0000 |             0.7140 |  127.8000 |

## Hypotheses H3/H4 (Protocol v2 contrasts)

| hypothesis   | model     | group   | contrast   | metric            |   n_seeds |   seeds_positive |    mean |      lo |      hi | verdict                 |
|:-------------|:----------|:--------|:-----------|:------------------|----------:|-----------------:|--------:|--------:|--------:|:------------------------|
| H3a          | trace_moe | flood   | G - N      | A_sib_raw         |         1 |                1 |  0.1224 |  0.1224 |  0.1224 | single seed: no verdict |
| H3b          | trace_moe | flood   | G - base   | A_sib_raw         |         1 |                1 |  0.4000 |  0.4000 |  0.4000 | single seed: no verdict |
| H3c          | trace_moe | benign  | P - N      | A_sib_raw         |         1 |                1 |  0.1415 |  0.1415 |  0.1415 | single seed: no verdict |
| H3d          | trace_moe | benign  | G - N      | A_sib_raw         |         1 |                0 | -0.0953 | -0.0953 | -0.0953 | single seed: no verdict |
| H3e          | trace_moe | flood   | F2 - G     | A_sib_raw         |         1 |                0 | -0.2200 | -0.2200 | -0.2200 | single seed: no verdict |
| H4a          | trace_moe | all     | G - base   | known_macro_f1_19 |         1 |                1 |  0.0068 |  0.0068 |  0.0068 | single seed: no verdict |
| H4b          | trace_moe | all     | P - base   | known_macro_f1_19 |         1 |                1 |  0.0125 |  0.0125 |  0.0125 | single seed: no verdict |

## Stage 3 (thresholds on Benign validation windows)

| arm   | attack                  |   seed | score_budget   |   heldout_detection |   benign_test_alert_rate |   benign_alerts_per_10k |
|:------|:------------------------|-------:|:---------------|--------------------:|-------------------------:|------------------------:|
| base  | ARP_Spoofing            |     42 | raw_b0.01      |              0.1528 |                   0.0124 |                124.4946 |
| base  | ARP_Spoofing            |     42 | raw_b0.05      |              0.2882 |                   0.1021 |               1020.9619 |
| base  | ARP_Spoofing            |     42 | z_b0.01        |              0.0891 |                   0.0106 |                105.8736 |
| base  | ARP_Spoofing            |     42 | z_b0.05        |              0.1852 |                   0.1003 |               1002.8730 |
| base  | ARP_Spoofing            |     42 | pc_b0.01       |              0.2442 |                   0.0137 |                136.7312 |
| base  | ARP_Spoofing            |     42 | pc_b0.05       |              0.3935 |                   0.1007 |               1007.1292 |
| F2    | ARP_Spoofing            |     42 | raw_b0.01      |              0.2697 |                   0.0520 |                519.7914 |
| F2    | ARP_Spoofing            |     42 | raw_b0.05      |              0.3750 |                   0.1799 |               1799.3190 |
| F2    | ARP_Spoofing            |     42 | z_b0.01        |              0.2060 |                   0.0470 |                469.7808 |
| F2    | ARP_Spoofing            |     42 | z_b0.05        |              0.2882 |                   0.1721 |               1721.1109 |
| F2    | ARP_Spoofing            |     42 | pc_b0.01       |              0.2975 |                   0.0471 |                471.3769 |
| F2    | ARP_Spoofing            |     42 | pc_b0.05       |              0.4271 |                   0.1790 |               1789.7425 |
| G     | ARP_Spoofing            |     42 | raw_b0.01      |              0.0347 |                   0.0073 |                 73.4199 |
| G     | ARP_Spoofing            |     42 | raw_b0.05      |              0.0938 |                   0.0389 |                388.9125 |
| G     | ARP_Spoofing            |     42 | z_b0.01        |              0.0394 |                   0.0073 |                 73.4199 |
| G     | ARP_Spoofing            |     42 | z_b0.05        |              0.1157 |                   0.0380 |                379.8681 |
| G     | ARP_Spoofing            |     42 | pc_b0.01       |              0.0637 |                   0.0093 |                 92.5729 |
| G     | ARP_Spoofing            |     42 | pc_b0.05       |              0.1319 |                   0.0404 |                404.3413 |
| N     | ARP_Spoofing            |     42 | raw_b0.01      |              0.2037 |                   0.0146 |                146.3077 |
| N     | ARP_Spoofing            |     42 | raw_b0.05      |              0.3299 |                   0.1035 |               1034.7946 |
| N     | ARP_Spoofing            |     42 | z_b0.01        |              0.2002 |                   0.0159 |                158.5444 |
| N     | ARP_Spoofing            |     42 | z_b0.05        |              0.3634 |                   0.1024 |               1023.6220 |
| N     | ARP_Spoofing            |     42 | pc_b0.01       |              0.2523 |                   0.0121 |                120.7704 |
| N     | ARP_Spoofing            |     42 | pc_b0.05       |              0.3877 |                   0.1036 |               1036.3907 |
| P     | ARP_Spoofing            |     42 | raw_b0.01      |              0.3113 |                   0.0173 |                172.9091 |
| P     | ARP_Spoofing            |     42 | raw_b0.05      |              0.5868 |                   0.0929 |                929.4531 |
| P     | ARP_Spoofing            |     42 | z_b0.01        |              0.2812 |                   0.0182 |                181.9536 |
| P     | ARP_Spoofing            |     42 | z_b0.05        |              0.5718 |                   0.0923 |                922.5367 |
| P     | ARP_Spoofing            |     42 | pc_b0.01       |              0.3391 |                   0.0181 |                181.4216 |
| P     | ARP_Spoofing            |     42 | pc_b0.05       |              0.6065 |                   0.0896 |                895.9353 |
| base  | MQTT-DDoS-Publish_Flood |     42 | raw_b0.01      |              0.0276 |                   0.0845 |                844.8606 |
| base  | MQTT-DDoS-Publish_Flood |     42 | raw_b0.05      |              0.0321 |                   0.2220 |               2219.6212 |
| base  | MQTT-DDoS-Publish_Flood |     42 | z_b0.01        |              0.0981 |                   0.0601 |                600.6597 |
| base  | MQTT-DDoS-Publish_Flood |     42 | z_b0.05        |              0.1607 |                   0.1596 |               1595.5522 |
| base  | MQTT-DDoS-Publish_Flood |     42 | pc_b0.01       |              0.0312 |                   0.2273 |               2273.3560 |
| base  | MQTT-DDoS-Publish_Flood |     42 | pc_b0.05       |              0.0383 |                   0.2979 |               2978.8253 |
| F2    | MQTT-DDoS-Publish_Flood |     42 | raw_b0.01      |              0.0693 |                   0.0446 |                445.8395 |
| F2    | MQTT-DDoS-Publish_Flood |     42 | raw_b0.05      |              0.0738 |                   0.1407 |               1407.2143 |
| F2    | MQTT-DDoS-Publish_Flood |     42 | z_b0.01        |              0.2021 |                   0.0302 |                302.1920 |
| F2    | MQTT-DDoS-Publish_Flood |     42 | z_b0.05        |              0.2476 |                   0.1310 |               1310.3852 |
| F2    | MQTT-DDoS-Publish_Flood |     42 | pc_b0.01       |              0.0738 |                   0.0983 |                982.6559 |
| F2    | MQTT-DDoS-Publish_Flood |     42 | pc_b0.05       |              0.0829 |                   0.2496 |               2495.7438 |
| G     | MQTT-DDoS-Publish_Flood |     42 | raw_b0.01      |              0.0043 |                   0.0391 |                391.0406 |
| G     | MQTT-DDoS-Publish_Flood |     42 | raw_b0.05      |              0.0043 |                   0.1036 |               1036.3907 |
| G     | MQTT-DDoS-Publish_Flood |     42 | z_b0.01        |              0.1471 |                   0.0380 |                379.8681 |
| G     | MQTT-DDoS-Publish_Flood |     42 | z_b0.05        |              0.2102 |                   0.1079 |               1079.4850 |
| G     | MQTT-DDoS-Publish_Flood |     42 | pc_b0.01       |              0.0048 |                   0.1043 |               1042.7751 |
| G     | MQTT-DDoS-Publish_Flood |     42 | pc_b0.05       |              0.0057 |                   0.2798 |               2797.9357 |
| N     | MQTT-DDoS-Publish_Flood |     42 | raw_b0.01      |              0.0164 |                   0.0783 |                782.6133 |
| N     | MQTT-DDoS-Publish_Flood |     42 | raw_b0.05      |              0.0183 |                   0.1685 |               1685.4650 |
| N     | MQTT-DDoS-Publish_Flood |     42 | z_b0.01        |              0.0957 |                   0.0601 |                601.1917 |
| N     | MQTT-DDoS-Publish_Flood |     42 | z_b0.05        |              0.1512 |                   0.1534 |               1534.3690 |
| N     | MQTT-DDoS-Publish_Flood |     42 | pc_b0.01       |              0.0183 |                   0.1557 |               1556.7142 |
| N     | MQTT-DDoS-Publish_Flood |     42 | pc_b0.05       |              0.0231 |                   0.2814 |               2814.4286 |
| P     | MQTT-DDoS-Publish_Flood |     42 | raw_b0.01      |              0.0050 |                   0.0541 |                540.5405 |
| P     | MQTT-DDoS-Publish_Flood |     42 | raw_b0.05      |              0.0055 |                   0.1562 |               1561.5024 |
| P     | MQTT-DDoS-Publish_Flood |     42 | z_b0.01        |              0.1171 |                   0.0417 |                416.5780 |
| P     | MQTT-DDoS-Publish_Flood |     42 | z_b0.05        |              0.2152 |                   0.1212 |               1211.9600 |
| P     | MQTT-DDoS-Publish_Flood |     42 | pc_b0.01       |              0.0052 |                   0.0677 |                677.2718 |
| P     | MQTT-DDoS-Publish_Flood |     42 | pc_b0.05       |              0.0064 |                   0.2660 |               2659.6084 |
| base  | MQTT-Malformed_Data     |     42 | raw_b0.01      |              0.1293 |                   0.0095 |                 95.2330 |
| base  | MQTT-Malformed_Data     |     42 | raw_b0.05      |              0.3834 |                   0.0737 |                736.8589 |
| base  | MQTT-Malformed_Data     |     42 | z_b0.01        |              0.0612 |                   0.0103 |                103.2134 |
| base  | MQTT-Malformed_Data     |     42 | z_b0.05        |              0.3106 |                   0.0699 |                698.5529 |
| base  | MQTT-Malformed_Data     |     42 | pc_b0.01       |              0.2044 |                   0.0234 |                234.0924 |
| base  | MQTT-Malformed_Data     |     42 | pc_b0.05       |              0.4850 |                   0.1302 |               1302.4048 |
| F2    | MQTT-Malformed_Data     |     42 | raw_b0.01      |              0.0681 |                   0.0329 |                328.7934 |
| F2    | MQTT-Malformed_Data     |     42 | raw_b0.05      |              0.2725 |                   0.1275 |               1275.2713 |
| F2    | MQTT-Malformed_Data     |     42 | z_b0.01        |              0.0404 |                   0.0337 |                337.3058 |
| F2    | MQTT-Malformed_Data     |     42 | z_b0.05        |              0.1986 |                   0.1017 |               1017.2377 |
| F2    | MQTT-Malformed_Data     |     42 | pc_b0.01       |              0.0924 |                   0.0415 |                414.9819 |
| F2    | MQTT-Malformed_Data     |     42 | pc_b0.05       |              0.4630 |                   0.1419 |               1418.9189 |
| G     | MQTT-Malformed_Data     |     42 | raw_b0.01      |              0.2760 |                   0.0364 |                364.4392 |
| G     | MQTT-Malformed_Data     |     42 | raw_b0.05      |              0.5300 |                   0.1974 |               1974.3562 |
| G     | MQTT-Malformed_Data     |     42 | z_b0.01        |              0.2344 |                   0.0439 |                438.9232 |
| G     | MQTT-Malformed_Data     |     42 | z_b0.05        |              0.4746 |                   0.1626 |               1626.4099 |
| G     | MQTT-Malformed_Data     |     42 | pc_b0.01       |              0.2864 |                   0.0444 |                444.2435 |
| G     | MQTT-Malformed_Data     |     42 | pc_b0.05       |              0.6859 |                   0.1842 |               1841.8813 |
| N     | MQTT-Malformed_Data     |     42 | raw_b0.01      |              0.1732 |                   0.0246 |                246.3290 |
| N     | MQTT-Malformed_Data     |     42 | raw_b0.05      |              0.3741 |                   0.1448 |               1448.1805 |
| N     | MQTT-Malformed_Data     |     42 | z_b0.01        |              0.0751 |                   0.0270 |                269.7382 |
| N     | MQTT-Malformed_Data     |     42 | z_b0.05        |              0.3326 |                   0.1340 |               1340.1788 |
| N     | MQTT-Malformed_Data     |     42 | pc_b0.01       |              0.1952 |                   0.0442 |                441.5833 |
| N     | MQTT-Malformed_Data     |     42 | pc_b0.05       |              0.4931 |                   0.1588 |               1588.1039 |
| P     | MQTT-Malformed_Data     |     42 | raw_b0.01      |              0.3303 |                   0.0405 |                404.8734 |
| P     | MQTT-Malformed_Data     |     42 | raw_b0.05      |              0.7136 |                   0.1530 |               1530.1128 |
| P     | MQTT-Malformed_Data     |     42 | z_b0.01        |              0.2125 |                   0.0429 |                428.8146 |
| P     | MQTT-Malformed_Data     |     42 | z_b0.05        |              0.5450 |                   0.1368 |               1368.3763 |
| P     | MQTT-Malformed_Data     |     42 | pc_b0.01       |              0.3291 |                   0.0317 |                317.0887 |
| P     | MQTT-Malformed_Data     |     42 | pc_b0.05       |              0.7402 |                   0.1465 |               1465.2054 |
| base  | Recon-VulScan           |     42 | raw_b0.01      |              0.0492 |                   0.0086 |                 85.6565 |
| base  | Recon-VulScan           |     42 | raw_b0.05      |              0.2106 |                   0.0849 |                849.1168 |
| base  | Recon-VulScan           |     42 | z_b0.01        |              0.0413 |                   0.0066 |                 65.9715 |
| base  | Recon-VulScan           |     42 | z_b0.05        |              0.2343 |                   0.0842 |                842.2005 |
| base  | Recon-VulScan           |     42 | pc_b0.01       |              0.1043 |                   0.0108 |                108.0017 |
| base  | Recon-VulScan           |     42 | pc_b0.05       |              0.2382 |                   0.0727 |                726.7504 |
| F2    | Recon-VulScan           |     42 | raw_b0.01      |              0.0827 |                   0.0080 |                 79.8042 |
| F2    | Recon-VulScan           |     42 | raw_b0.05      |              0.1772 |                   0.0436 |                436.2630 |
| F2    | Recon-VulScan           |     42 | z_b0.01        |              0.0768 |                   0.0067 |                 66.5035 |
| F2    | Recon-VulScan           |     42 | z_b0.05        |              0.1870 |                   0.0425 |                425.0904 |
| F2    | Recon-VulScan           |     42 | pc_b0.01       |              0.0610 |                   0.0175 |                175.0372 |
| F2    | Recon-VulScan           |     42 | pc_b0.05       |              0.3130 |                   0.0876 |                876.2503 |
| G     | Recon-VulScan           |     42 | raw_b0.01      |              0.0650 |                   0.0219 |                219.1956 |
| G     | Recon-VulScan           |     42 | raw_b0.05      |              0.1181 |                   0.0940 |                939.5616 |
| G     | Recon-VulScan           |     42 | z_b0.01        |              0.0630 |                   0.0288 |                287.8272 |
| G     | Recon-VulScan           |     42 | z_b0.05        |              0.1496 |                   0.1311 |               1311.4492 |
| G     | Recon-VulScan           |     42 | pc_b0.01       |              0.0886 |                   0.0552 |                552.2452 |
| G     | Recon-VulScan           |     42 | pc_b0.05       |              0.2067 |                   0.1426 |               1425.8353 |
| N     | Recon-VulScan           |     42 | raw_b0.01      |              0.0984 |                   0.0383 |                382.5282 |
| N     | Recon-VulScan           |     42 | raw_b0.05      |              0.2244 |                   0.1742 |               1742.3920 |
| N     | Recon-VulScan           |     42 | z_b0.01        |              0.0846 |                   0.0320 |                319.7489 |
| N     | Recon-VulScan           |     42 | z_b0.05        |              0.2362 |                   0.1797 |               1796.6589 |
| N     | Recon-VulScan           |     42 | pc_b0.01       |              0.0689 |                   0.0360 |                360.1830 |
| N     | Recon-VulScan           |     42 | pc_b0.05       |              0.1890 |                   0.1506 |               1505.6395 |
| P     | Recon-VulScan           |     42 | raw_b0.01      |              0.0138 |                   0.0102 |                101.6174 |
| P     | Recon-VulScan           |     42 | raw_b0.05      |              0.1516 |                   0.1472 |               1471.5897 |
| P     | Recon-VulScan           |     42 | z_b0.01        |              0.0295 |                   0.0311 |                311.2364 |
| P     | Recon-VulScan           |     42 | z_b0.05        |              0.1437 |                   0.1436 |               1436.4758 |
| P     | Recon-VulScan           |     42 | pc_b0.01       |              0.0098 |                   0.0124 |                123.9625 |
| P     | Recon-VulScan           |     42 | pc_b0.05       |              0.3681 |                   0.1466 |               1465.7374 |
| base  | TCP_IP-DoS-UDP          |     42 | raw_b0.01      |              0.0001 |                   0.0173 |                172.9091 |
| base  | TCP_IP-DoS-UDP          |     42 | raw_b0.05      |              0.0001 |                   0.0761 |                761.3322 |
| base  | TCP_IP-DoS-UDP          |     42 | z_b0.01        |              0.0000 |                   0.0154 |                153.7561 |
| base  | TCP_IP-DoS-UDP          |     42 | z_b0.05        |              0.0002 |                   0.0885 |                885.2947 |
| base  | TCP_IP-DoS-UDP          |     42 | pc_b0.01       |              0.0000 |                   0.0343 |                343.1581 |
| base  | TCP_IP-DoS-UDP          |     42 | pc_b0.05       |              0.0000 |                   0.1291 |               1290.7001 |
| F2    | TCP_IP-DoS-UDP          |     42 | raw_b0.01      |              0.0000 |                   0.0244 |                244.2009 |
| F2    | TCP_IP-DoS-UDP          |     42 | raw_b0.05      |              0.0000 |                   0.0957 |                956.5865 |
| F2    | TCP_IP-DoS-UDP          |     42 | z_b0.01        |              0.0551 |                   0.0218 |                217.5995 |
| F2    | TCP_IP-DoS-UDP          |     42 | z_b0.05        |              0.1371 |                   0.0916 |                916.1524 |
| F2    | TCP_IP-DoS-UDP          |     42 | pc_b0.01       |              0.0000 |                   0.0675 |                674.6116 |
| F2    | TCP_IP-DoS-UDP          |     42 | pc_b0.05       |              0.0000 |                   0.1664 |               1663.6518 |
| G     | TCP_IP-DoS-UDP          |     42 | raw_b0.01      |              0.0000 |                   0.0074 |                 74.4839 |
| G     | TCP_IP-DoS-UDP          |     42 | raw_b0.05      |              0.0000 |                   0.0485 |                485.2096 |
| G     | TCP_IP-DoS-UDP          |     42 | z_b0.01        |              0.4337 |                   0.0069 |                 69.1637 |
| G     | TCP_IP-DoS-UDP          |     42 | z_b0.05        |              0.7890 |                   0.0484 |                484.1456 |
| G     | TCP_IP-DoS-UDP          |     42 | pc_b0.01       |              0.0000 |                   0.0561 |                561.2896 |
| G     | TCP_IP-DoS-UDP          |     42 | pc_b0.05       |              0.0000 |                   0.2244 |               2244.0945 |
| N     | TCP_IP-DoS-UDP          |     42 | raw_b0.01      |              0.0000 |                   0.0477 |                476.6972 |
| N     | TCP_IP-DoS-UDP          |     42 | raw_b0.05      |              0.0000 |                   0.1467 |               1467.3335 |
| N     | TCP_IP-DoS-UDP          |     42 | z_b0.01        |              0.0000 |                   0.0453 |                453.2879 |
| N     | TCP_IP-DoS-UDP          |     42 | z_b0.05        |              0.0078 |                   0.1499 |               1498.7231 |
| N     | TCP_IP-DoS-UDP          |     42 | pc_b0.01       |              0.0000 |                   0.0533 |                533.0921 |
| N     | TCP_IP-DoS-UDP          |     42 | pc_b0.05       |              0.0000 |                   0.1808 |               1807.8315 |
| P     | TCP_IP-DoS-UDP          |     42 | raw_b0.01      |              0.0000 |                   0.0722 |                721.9621 |
| P     | TCP_IP-DoS-UDP          |     42 | raw_b0.05      |              0.0000 |                   0.2062 |               2062.1409 |
| P     | TCP_IP-DoS-UDP          |     42 | z_b0.01        |              0.0000 |                   0.0391 |                390.5086 |
| P     | TCP_IP-DoS-UDP          |     42 | z_b0.05        |              0.0255 |                   0.1350 |               1349.7553 |
| P     | TCP_IP-DoS-UDP          |     42 | pc_b0.01       |              0.0000 |                   0.1186 |               1186.4226 |
| P     | TCP_IP-DoS-UDP          |     42 | pc_b0.05       |              0.0000 |                   0.2670 |               2669.7170 |

## H5 / H6 (plan v7)

- H5: {'n_runs': 10, 'spearman': -0.7575757575757575, 'lo': -1.0, 'hi': -0.11111111111111109, 'verdict': 'INCONCLUSIVE'}
- H6: {'arm': 'G', 'n_seeds': 1, 'mean': 0.24133661762048098, 'lo': 0.24133661762048098, 'hi': 0.24133661762048098, 'benign_test_alert_rate': 0.022451585443711425, 'alert_within_2x_budget': False, 'verdict': 'single seed: no verdict (but Benign alert rate above 2x budget)'}
