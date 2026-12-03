# Paper 8 Stage 2 summary (final, test subset: full)

## Per arm

| run                                                 | model       | attack                  |   seed | arm   |   A_pool_pc |   A_sib_pc |   A_pool_raw |   A_pool_z |   A_sib_raw |   A_sib_z |   A_pool_msp |   FPR95_pool_raw |   known_macro_f1_19 |   absorbed_by_sibling |   heldout_called_attack | absorber               |   absorber_share |   absorber_val_pct |   seconds |
|:----------------------------------------------------|:------------|:------------------------|-------:|:------|------------:|-----------:|-------------:|-----------:|------------:|----------:|-------------:|-----------------:|--------------------:|----------------------:|------------------------:|:-----------------------|-----------------:|-------------------:|----------:|
| trace_moe_loao_T16_ARP_Spoofing_seed42              | trace_moe   | ARP_Spoofing            |     42 | base  |      0.9728 |     0.7444 |       0.9096 |     0.7474 |      0.6480 |    0.7333 |       0.9572 |           0.2119 |              0.8408 |                0.6027 |                  0.3036 | Benign                 |           0.6027 |             0.1642 |   63.6000 |
| trace_moe_loao_T16_ARP_Spoofing_seed42              | trace_moe   | ARP_Spoofing            |     42 | F2    |      0.9241 |     0.6980 |       0.8198 |     0.6198 |      0.6401 |    0.6604 |       0.8789 |           0.4201 |              0.8501 |                0.6032 |                  0.3569 | Benign                 |           0.6032 |             0.2883 |  357.6000 |
| trace_moe_loao_T16_ARP_Spoofing_seed42              | trace_moe   | ARP_Spoofing            |     42 | G     |      0.9794 |     0.4036 |       0.9435 |     0.5146 |      0.3395 |    0.5153 |       0.7903 |           0.2393 |              0.8511 |                0.6102 |                  0.3470 | Benign                 |           0.6102 |             0.0194 |  293.4000 |
| trace_moe_loao_T16_ARP_Spoofing_seed42              | trace_moe   | ARP_Spoofing            |     42 | N     |      0.9826 |     0.6899 |       0.9611 |     0.7716 |      0.6081 |    0.7742 |       0.9340 |           0.1006 |              0.8498 |                0.6275 |                  0.3123 | Benign                 |           0.6275 |             0.0483 |  250.3000 |
| trace_moe_loao_T16_ARP_Spoofing_seed42              | trace_moe   | ARP_Spoofing            |     42 | P     |      0.9884 |     0.7488 |       0.9866 |     0.9041 |      0.7142 |    0.8745 |       0.8599 |           0.0408 |              0.8527 |                0.5830 |                  0.3453 | Benign                 |           0.5830 |             0.0384 |  239.6000 |
| trace_moe_loao_T16_ARP_Spoofing_seed43              | trace_moe   | ARP_Spoofing            |     43 | base  |      0.9815 |     0.4133 |       0.9780 |     0.5819 |      0.2862 |    0.5132 |       0.9766 |           0.0319 |              0.8528 |                0.6258 |                  0.3279 | Benign                 |           0.6258 |             0.0164 |   54.4000 |
| trace_moe_loao_T16_ARP_Spoofing_seed43              | trace_moe   | ARP_Spoofing            |     43 | F2    |      0.9775 |     0.3168 |       0.9766 |     0.4382 |      0.2898 |    0.4635 |       0.9761 |           0.0359 |              0.8524 |                0.6264 |                  0.3250 | Benign                 |           0.6264 |             0.0159 |  384.4000 |
| trace_moe_loao_T16_ARP_Spoofing_seed43              | trace_moe   | ARP_Spoofing            |     43 | G     |      0.9795 |     0.2823 |       0.9791 |     0.4404 |      0.2033 |    0.4545 |       0.9658 |           0.0279 |              0.8539 |                0.6414 |                  0.3557 | Benign                 |           0.6414 |             0.0162 |  238.7000 |
| trace_moe_loao_T16_ARP_Spoofing_seed43              | trace_moe   | ARP_Spoofing            |     43 | N     |      0.9853 |     0.5256 |       0.9791 |     0.6241 |      0.3670 |    0.5921 |       0.9768 |           0.0282 |              0.8528 |                0.6489 |                  0.3245 | Benign                 |           0.6489 |             0.0173 |  287.6000 |
| trace_moe_loao_T16_ARP_Spoofing_seed43              | trace_moe   | ARP_Spoofing            |     43 | P     |      0.9898 |     0.6998 |       0.9903 |     0.9408 |      0.6828 |    0.9103 |       0.8572 |           0.0283 |              0.8529 |                0.6588 |                  0.3210 | Benign                 |           0.6588 |             0.0171 |  256.3000 |
| trace_moe_loao_T16_ARP_Spoofing_seed44              | trace_moe   | ARP_Spoofing            |     44 | base  |      0.9948 |     0.9276 |       0.9863 |     0.9341 |      0.8558 |    0.8875 |       0.9832 |           0.0221 |              0.8497 |                0.5789 |                  0.3447 | Benign                 |           0.5789 |             0.0204 |   31.0000 |
| trace_moe_loao_T16_ARP_Spoofing_seed44              | trace_moe   | ARP_Spoofing            |     44 | F2    |      0.9917 |     0.8981 |       0.9910 |     0.8732 |      0.8778 |    0.8967 |       0.9833 |           0.0203 |              0.8548 |                0.5726 |                  0.3574 | Benign                 |           0.5726 |             0.0238 |  231.0000 |
| trace_moe_loao_T16_ARP_Spoofing_seed44              | trace_moe   | ARP_Spoofing            |     44 | G     |      0.9860 |     0.6255 |       0.9858 |     0.7507 |      0.5702 |    0.7254 |       0.9607 |           0.0357 |              0.8523 |                0.5234 |                  0.3696 | Benign                 |           0.5234 |             0.0181 |  143.9000 |
| trace_moe_loao_T16_ARP_Spoofing_seed44              | trace_moe   | ARP_Spoofing            |     44 | N     |      0.9930 |     0.9475 |       0.9893 |     0.9428 |      0.9263 |    0.9305 |       0.9884 |           0.0209 |              0.8549 |                0.6136 |                  0.3459 | Benign                 |           0.6136 |             0.0496 |  142.6000 |
| trace_moe_loao_T16_ARP_Spoofing_seed44              | trace_moe   | ARP_Spoofing            |     44 | P     |      0.9886 |     0.7066 |       0.9873 |     0.7613 |      0.6120 |    0.7719 |       0.9628 |           0.0338 |              0.8553 |                0.5986 |                  0.3412 | Benign                 |           0.5986 |             0.0175 |  148.3000 |
| trace_moe_loao_T16_ARP_Spoofing_seed45              | trace_moe   | ARP_Spoofing            |     45 | base  |      0.9815 |     0.6303 |       0.9671 |     0.7271 |      0.4980 |    0.6771 |       0.9396 |           0.0570 |              0.8447 |                0.4980 |                  0.4089 | Benign                 |           0.4980 |             0.0272 |   30.1000 |
| trace_moe_loao_T16_ARP_Spoofing_seed45              | trace_moe   | ARP_Spoofing            |     45 | F2    |      0.9799 |     0.5248 |       0.9688 |     0.6415 |      0.4300 |    0.6001 |       0.9549 |           0.1031 |              0.8364 |                0.5448 |                  0.3574 | Benign                 |           0.5448 |             0.0177 |  214.3000 |
| trace_moe_loao_T16_ARP_Spoofing_seed45              | trace_moe   | ARP_Spoofing            |     45 | G     |      0.9908 |     0.8031 |       0.9895 |     0.8638 |      0.6712 |    0.8365 |       0.9480 |           0.0330 |              0.8536 |                0.5865 |                  0.3447 | Benign                 |           0.5865 |             0.0179 |  142.1000 |
| trace_moe_loao_T16_ARP_Spoofing_seed45              | trace_moe   | ARP_Spoofing            |     45 | N     |      0.9678 |     0.6976 |       0.9317 |     0.7575 |      0.5930 |    0.7265 |       0.9368 |           0.2058 |              0.8536 |                0.5697 |                  0.3621 | Benign                 |           0.5697 |             0.0577 |  137.7000 |
| trace_moe_loao_T16_ARP_Spoofing_seed45              | trace_moe   | ARP_Spoofing            |     45 | P     |      0.9929 |     0.9173 |       0.9920 |     0.8370 |      0.8383 |    0.8288 |       0.8539 |           0.0327 |              0.8529 |                0.5552 |                  0.3840 | Benign                 |           0.5552 |             0.0286 |  141.4000 |
| trace_moe_loao_T16_ARP_Spoofing_seed46              | trace_moe   | ARP_Spoofing            |     46 | base  |      0.9897 |     0.8834 |       0.9883 |     0.8351 |      0.8098 |    0.8588 |       0.9860 |           0.0403 |              0.8547 |                0.6443 |                  0.2794 | Benign                 |           0.6443 |             0.0215 |   32.6000 |
| trace_moe_loao_T16_ARP_Spoofing_seed46              | trace_moe   | ARP_Spoofing            |     46 | F2    |      0.9845 |     0.6942 |       0.9785 |     0.8072 |      0.6466 |    0.8838 |       0.9510 |           0.1048 |              0.8559 |                0.6142 |                  0.3395 | Benign                 |           0.6142 |             0.0177 |  210.6000 |
| trace_moe_loao_T16_ARP_Spoofing_seed46              | trace_moe   | ARP_Spoofing            |     46 | G     |      0.9849 |     0.5360 |       0.9836 |     0.6669 |      0.4268 |    0.6541 |       0.9892 |           0.0328 |              0.8553 |                0.5870 |                  0.3632 | Benign                 |           0.5870 |             0.0163 |  140.1000 |
| trace_moe_loao_T16_ARP_Spoofing_seed46              | trace_moe   | ARP_Spoofing            |     46 | N     |      0.9833 |     0.6796 |       0.9765 |     0.7148 |      0.6438 |    0.7459 |       0.9621 |           0.1079 |              0.8563 |                0.6177 |                  0.3383 | Benign                 |           0.6177 |             0.0175 |  146.6000 |
| trace_moe_loao_T16_ARP_Spoofing_seed46              | trace_moe   | ARP_Spoofing            |     46 | P     |      0.9864 |     0.6815 |       0.9847 |     0.8192 |      0.6380 |    0.8094 |       0.9294 |           0.0644 |              0.8558 |                0.6160 |                  0.3233 | Benign                 |           0.6160 |             0.0181 |  143.9000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed42   | trace_moe   | MQTT-DDoS-Publish_Flood |     42 | base  |      0.6888 |     0.5663 |       0.4886 |     0.5442 |      0.5663 |    0.5663 |       0.3628 |           0.7422 |              0.8536 |                0.9927 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9927 |             0.5075 |   49.0000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed42   | trace_moe   | MQTT-DDoS-Publish_Flood |     42 | F2    |      0.4789 |     0.5905 |       0.4642 |     0.5089 |      0.5905 |    0.5905 |       0.3002 |           0.5883 |              0.8512 |                0.9819 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9819 |             0.5940 |  372.3000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed42   | trace_moe   | MQTT-DDoS-Publish_Flood |     42 | G     |      0.4345 |     0.5981 |       0.4324 |     0.5516 |      0.5981 |    0.5981 |       0.2446 |           0.5771 |              0.8558 |                0.9995 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9995 |             0.5459 |  255.2000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed42   | trace_moe   | MQTT-DDoS-Publish_Flood |     42 | N     |      0.6028 |     0.5120 |       0.4626 |     0.5056 |      0.5120 |    0.5120 |       0.3266 |           0.7663 |              0.8559 |                0.9961 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9961 |             0.4547 |  249.7000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed42   | trace_moe   | MQTT-DDoS-Publish_Flood |     42 | P     |      0.3520 |     0.5420 |       0.3496 |     0.4263 |      0.5420 |    0.5420 |       0.3776 |           0.6616 |              0.8549 |                0.9982 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9982 |             0.6292 |  272.7000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed43   | trace_moe   | MQTT-DDoS-Publish_Flood |     43 | base  |      0.2717 |     0.6009 |       0.1571 |     0.5937 |      0.6009 |    0.6009 |       0.4459 |           0.9994 |              0.8628 |                0.9990 |                  0.9990 | MQTT-DoS-Publish_Flood |           0.9990 |             0.9943 |   56.5000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed43   | trace_moe   | MQTT-DDoS-Publish_Flood |     43 | F2    |      0.3671 |     0.6060 |       0.3397 |     0.5347 |      0.6060 |    0.6060 |       0.4749 |           0.7711 |              0.8690 |                0.9943 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9943 |             0.6387 |  398.4000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed43   | trace_moe   | MQTT-DDoS-Publish_Flood |     43 | G     |      0.5616 |     0.5901 |       0.5606 |     0.6322 |      0.5901 |    0.5901 |       0.2968 |           0.4444 |              0.8712 |                1.0000 |                  1.0000 | MQTT-DoS-Publish_Flood |           1.0000 |             0.4418 |  257.9000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed43   | trace_moe   | MQTT-DDoS-Publish_Flood |     43 | N     |      0.6318 |     0.4247 |       0.5189 |     0.4909 |      0.4247 |    0.4247 |       0.4590 |           0.9947 |              0.8661 |                0.9995 |                  0.9999 | MQTT-DoS-Publish_Flood |           0.9995 |             0.4214 |  262.1000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed43   | trace_moe   | MQTT-DDoS-Publish_Flood |     43 | P     |      0.5618 |     0.6429 |       0.5610 |     0.6767 |      0.6429 |    0.6429 |       0.4033 |           0.4444 |              0.8698 |                0.9999 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9999 |             0.4421 |  251.7000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed44   | trace_moe   | MQTT-DDoS-Publish_Flood |     44 | base  |      0.2338 |     0.6067 |       0.2254 |     0.4192 |      0.6067 |    0.6067 |       0.3510 |           0.7946 |              0.8706 |                0.9988 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9988 |             0.7650 |   73.3000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed44   | trace_moe   | MQTT-DDoS-Publish_Flood |     44 | F2    |      0.2815 |     0.6598 |       0.2778 |     0.6160 |      0.6598 |    0.6598 |       0.4011 |           0.7697 |              0.8769 |                0.9851 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9851 |             0.7360 |  398.5000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed44   | trace_moe   | MQTT-DDoS-Publish_Flood |     44 | G     |      0.2737 |     0.6997 |       0.2571 |     0.7248 |      0.6997 |    0.6997 |       0.3260 |           0.7692 |              0.8769 |                1.0000 |                  1.0000 | MQTT-DoS-Publish_Flood |           1.0000 |             0.7359 |  267.8000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed44   | trace_moe   | MQTT-DDoS-Publish_Flood |     44 | N     |      0.2373 |     0.6059 |       0.2072 |     0.4671 |      0.6059 |    0.6059 |       0.3547 |           0.8174 |              0.8709 |                0.9989 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9989 |             0.7767 |  262.5000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed44   | trace_moe   | MQTT-DDoS-Publish_Flood |     44 | P     |      0.2341 |     0.6810 |       0.2339 |     0.7092 |      0.6810 |    0.6810 |       0.4109 |           0.7694 |              0.8803 |                1.0000 |                  1.0000 | MQTT-DoS-Publish_Flood |           1.0000 |             0.7359 |  289.4000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed45   | trace_moe   | MQTT-DDoS-Publish_Flood |     45 | base  |      0.4426 |     0.5980 |       0.3339 |     0.6066 |      0.5980 |    0.5980 |       0.4548 |           0.8369 |              0.8747 |                0.9473 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9473 |             0.8982 |   31.7000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed45   | trace_moe   | MQTT-DDoS-Publish_Flood |     45 | F2    |      0.4743 |     0.6062 |       0.3878 |     0.5747 |      0.6062 |    0.6061 |       0.4836 |           0.7696 |              0.8756 |                0.9308 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9308 |             0.6475 |  214.2000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed45   | trace_moe   | MQTT-DDoS-Publish_Flood |     45 | G     |      0.3720 |     0.6009 |       0.3584 |     0.6041 |      0.6009 |    0.6009 |       0.2768 |           0.6761 |              0.8811 |                0.9902 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9902 |             0.7038 |  140.5000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed45   | trace_moe   | MQTT-DDoS-Publish_Flood |     45 | N     |      0.2154 |     0.6124 |       0.1232 |     0.6802 |      0.6124 |    0.6124 |       0.5013 |           0.9997 |              0.8768 |                0.9351 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9351 |             0.9957 |  138.6000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed45   | trace_moe   | MQTT-DDoS-Publish_Flood |     45 | P     |      0.4462 |     0.4926 |       0.3164 |     0.5404 |      0.4926 |    0.4926 |       0.2670 |           0.7778 |              0.8796 |                0.9920 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9920 |             0.7603 |  143.0000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed46   | trace_moe   | MQTT-DDoS-Publish_Flood |     46 | base  |      0.5113 |     0.6180 |       0.4292 |     0.7615 |      0.6180 |    0.6180 |       0.2797 |           0.7588 |              0.8587 |                0.9882 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9882 |             0.6113 |   30.3000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed46   | trace_moe   | MQTT-DDoS-Publish_Flood |     46 | F2    |      0.3929 |     0.6285 |       0.3851 |     0.7188 |      0.6285 |    0.6284 |       0.2731 |           0.6822 |              0.8670 |                0.9658 |                  0.9999 | MQTT-DoS-Publish_Flood |           0.9658 |             0.6302 |  233.5000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed46   | trace_moe   | MQTT-DDoS-Publish_Flood |     46 | G     |      0.3290 |     0.6881 |       0.3062 |     0.7567 |      0.6881 |    0.6881 |       0.3537 |           0.7814 |              0.8668 |                0.9940 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9940 |             0.7383 |  157.1000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed46   | trace_moe   | MQTT-DDoS-Publish_Flood |     46 | N     |      0.4690 |     0.6416 |       0.3766 |     0.7138 |      0.6416 |    0.6416 |       0.3637 |           0.7990 |              0.8636 |                0.9868 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9868 |             0.7224 |  138.1000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed46   | trace_moe   | MQTT-DDoS-Publish_Flood |     46 | P     |      0.3775 |     0.6359 |       0.3664 |     0.7127 |      0.6359 |    0.6359 |       0.3146 |           0.7696 |              0.8625 |                0.9917 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9917 |             0.6316 |  146.5000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed42       | trace_moe   | MQTT-Malformed_Data     |     42 | base  |      0.9905 |     0.9092 |       0.9870 |     0.7952 |      0.7652 |    0.8159 |       0.9856 |           0.0440 |              0.8042 |                0.4579 |                  0.4111 | Benign                 |           0.4579 |             0.0268 |   58.5000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed42       | trace_moe   | MQTT-Malformed_Data     |     42 | F2    |      0.9933 |     0.8970 |       0.9913 |     0.7529 |      0.7812 |    0.8011 |       0.9811 |           0.0336 |              0.8090 |                0.4486 |                  0.4711 | Benign                 |           0.4486 |             0.0220 |  393.3000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed42       | trace_moe   | MQTT-Malformed_Data     |     42 | G     |      0.9938 |     0.8974 |       0.9933 |     0.7803 |      0.8381 |    0.8103 |       0.9899 |           0.0266 |              0.8127 |                0.5121 |                  0.4215 | Benign                 |           0.5121 |             0.0214 |  272.4000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed42       | trace_moe   | MQTT-Malformed_Data     |     42 | N     |      0.9889 |     0.8646 |       0.9842 |     0.7738 |      0.7171 |    0.7830 |       0.9850 |           0.0434 |              0.8067 |                0.4746 |                  0.4475 | Benign                 |           0.4746 |             0.0264 |  242.0000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed42       | trace_moe   | MQTT-Malformed_Data     |     42 | P     |      0.9944 |     0.9342 |       0.9953 |     0.8146 |      0.9280 |    0.8459 |       0.9931 |           0.0145 |              0.8189 |                0.5225 |                  0.4290 | Benign                 |           0.5225 |             0.0282 |  258.1000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed43       | trace_moe   | MQTT-Malformed_Data     |     43 | base  |      0.9919 |     0.8953 |       0.9809 |     0.8659 |      0.8239 |    0.8306 |       0.9875 |           0.0566 |              0.7980 |                0.4988 |                  0.2454 | Benign                 |           0.4988 |             0.0549 |   55.2000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed43       | trace_moe   | MQTT-Malformed_Data     |     43 | F2    |      0.9532 |     0.8430 |       0.8463 |     0.7784 |      0.7866 |    0.7974 |       0.9684 |           0.2428 |              0.8103 |                0.5566 |                  0.3031 | Benign                 |           0.5566 |             0.1822 |  413.8000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed43       | trace_moe   | MQTT-Malformed_Data     |     43 | G     |      0.9929 |     0.8265 |       0.9934 |     0.7620 |      0.7864 |    0.7589 |       0.9916 |           0.0217 |              0.8185 |                0.5779 |                  0.3147 | Benign                 |           0.5779 |             0.0200 |  257.2000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed43       | trace_moe   | MQTT-Malformed_Data     |     43 | N     |      0.9882 |     0.8658 |       0.9482 |     0.8320 |      0.8077 |    0.8222 |       0.9682 |           0.2547 |              0.8110 |                0.6068 |                  0.2494 | Benign                 |           0.6068 |             0.1757 |  270.1000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed43       | trace_moe   | MQTT-Malformed_Data     |     43 | P     |      0.9913 |     0.8708 |       0.9842 |     0.7792 |      0.8630 |    0.8180 |       0.9919 |           0.0801 |              0.8155 |                0.6357 |                  0.2973 | Benign                 |           0.6357 |             0.0490 |  258.0000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed44       | trace_moe   | MQTT-Malformed_Data     |     44 | base  |      0.9889 |     0.7950 |       0.9828 |     0.8295 |      0.6854 |    0.7371 |       0.9761 |           0.0500 |              0.8038 |                0.5150 |                  0.3089 | Benign                 |           0.5150 |             0.0236 |   29.9000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed44       | trace_moe   | MQTT-Malformed_Data     |     44 | F2    |      0.9888 |     0.7701 |       0.9824 |     0.7690 |      0.6682 |    0.7483 |       0.9800 |           0.0800 |              0.8117 |                0.5254 |                  0.3528 | Benign                 |           0.5254 |             0.0183 |  201.4000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed44       | trace_moe   | MQTT-Malformed_Data     |     44 | G     |      0.9922 |     0.8298 |       0.9911 |     0.7783 |      0.7503 |    0.7166 |       0.9865 |           0.0316 |              0.8163 |                0.5681 |                  0.3528 | Benign                 |           0.5681 |             0.0191 |  136.9000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed44       | trace_moe   | MQTT-Malformed_Data     |     44 | N     |      0.9814 |     0.7602 |       0.9743 |     0.7564 |      0.6553 |    0.7100 |       0.9724 |           0.0581 |              0.8128 |                0.5543 |                  0.3551 | Benign                 |           0.5543 |             0.0229 |  134.6000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed44       | trace_moe   | MQTT-Malformed_Data     |     44 | P     |      0.9932 |     0.8993 |       0.9944 |     0.8266 |      0.8843 |    0.8300 |       0.9899 |           0.0160 |              0.8177 |                0.5970 |                  0.3476 | Benign                 |           0.5970 |             0.0276 |  139.1000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed45       | trace_moe   | MQTT-Malformed_Data     |     45 | base  |      0.9853 |     0.7411 |       0.9688 |     0.7021 |      0.5938 |    0.6782 |       0.9795 |           0.1015 |              0.8108 |                0.4636 |                  0.4232 | Benign                 |           0.4636 |             0.0435 |   30.9000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed45       | trace_moe   | MQTT-Malformed_Data     |     45 | F2    |      0.9684 |     0.7799 |       0.8543 |     0.6983 |      0.6232 |    0.7176 |       0.9512 |           0.2697 |              0.8150 |                0.5485 |                  0.3643 | Benign                 |           0.5485 |             0.1634 |  207.7000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed45       | trace_moe   | MQTT-Malformed_Data     |     45 | G     |      0.9883 |     0.7305 |       0.9849 |     0.5918 |      0.5885 |    0.6319 |       0.9411 |           0.0312 |              0.8104 |                0.5583 |                  0.3441 | Benign                 |           0.5583 |             0.0192 |  145.3000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed45       | trace_moe   | MQTT-Malformed_Data     |     45 | N     |      0.9863 |     0.8368 |       0.9730 |     0.7583 |      0.7266 |    0.7658 |       0.9842 |           0.1257 |              0.8200 |                0.6033 |                  0.3204 | Benign                 |           0.6033 |             0.0382 |  134.4000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed45       | trace_moe   | MQTT-Malformed_Data     |     45 | P     |      0.9873 |     0.8800 |       0.9878 |     0.7948 |      0.8767 |    0.7693 |       0.9273 |           0.0488 |              0.8174 |                0.5831 |                  0.3637 | Benign                 |           0.5831 |             0.0589 |  139.0000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed46       | trace_moe   | MQTT-Malformed_Data     |     46 | base  |      0.9886 |     0.8363 |       0.9857 |     0.7523 |      0.6808 |    0.7509 |       0.9795 |           0.0425 |              0.8130 |                0.4815 |                  0.4047 | Benign                 |           0.4815 |             0.0271 |   30.7000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed46       | trace_moe   | MQTT-Malformed_Data     |     46 | F2    |      0.9938 |     0.8931 |       0.9916 |     0.7283 |      0.7778 |    0.8133 |       0.9791 |           0.0354 |              0.8155 |                0.5693 |                  0.3308 | Benign                 |           0.5693 |             0.0223 |  280.5000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed46       | trace_moe   | MQTT-Malformed_Data     |     46 | G     |      0.9936 |     0.8518 |       0.9916 |     0.8028 |      0.7174 |    0.8017 |       0.9886 |           0.0299 |              0.8192 |                0.5756 |                  0.3857 | Benign                 |           0.5756 |             0.0171 |  142.5000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed46       | trace_moe   | MQTT-Malformed_Data     |     46 | N     |      0.9877 |     0.8447 |       0.9761 |     0.6981 |      0.7258 |    0.7585 |       0.9646 |           0.1439 |              0.8209 |                0.5335 |                  0.4059 | Benign                 |           0.5335 |             0.0280 |  137.5000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed46       | trace_moe   | MQTT-Malformed_Data     |     46 | P     |      0.9929 |     0.8624 |       0.9931 |     0.7867 |      0.8327 |    0.8184 |       0.9582 |           0.0313 |              0.8205 |                0.5826 |                  0.3730 | Benign                 |           0.5826 |             0.0227 |  144.4000 |
| trace_moe_loao_T16_Recon-VulScan_seed42             | trace_moe   | Recon-VulScan           |     42 | base  |      0.9807 |     0.4792 |       0.9684 |     0.5800 |      0.3859 |    0.5918 |       0.9716 |           0.1047 |              0.8468 |                0.3642 |                  0.5600 | Benign                 |           0.3642 |             0.0158 |   57.1000 |
| trace_moe_loao_T16_Recon-VulScan_seed42             | trace_moe   | Recon-VulScan           |     42 | F2    |      0.9885 |     0.7413 |       0.9778 |     0.5948 |      0.5413 |    0.6891 |       0.9398 |           0.0977 |              0.8504 |                0.4124 |                  0.5423 | Benign                 |           0.4124 |             0.0202 |  401.8000 |
| trace_moe_loao_T16_Recon-VulScan_seed42             | trace_moe   | Recon-VulScan           |     42 | G     |      0.9844 |     0.5204 |       0.9790 |     0.5950 |      0.2652 |    0.5338 |       0.9825 |           0.0346 |              0.8553 |                0.3652 |                  0.5896 | Benign                 |           0.3652 |             0.0155 |  273.0000 |
| trace_moe_loao_T16_Recon-VulScan_seed42             | trace_moe   | Recon-VulScan           |     42 | N     |      0.9797 |     0.4920 |       0.9463 |     0.5843 |      0.4074 |    0.5688 |       0.9637 |           0.2790 |              0.8564 |                0.3947 |                  0.5778 | Benign                 |           0.3947 |             0.0176 |  246.2000 |
| trace_moe_loao_T16_Recon-VulScan_seed42             | trace_moe   | Recon-VulScan           |     42 | P     |      0.9880 |     0.6890 |       0.9843 |     0.6366 |      0.5007 |    0.6237 |       0.9204 |           0.0337 |              0.8587 |                0.3730 |                  0.5984 | Benign                 |           0.3730 |             0.0188 |  257.1000 |
| trace_moe_loao_T16_Recon-VulScan_seed43             | trace_moe   | Recon-VulScan           |     43 | base  |      0.9835 |     0.5602 |       0.9451 |     0.6377 |      0.4520 |    0.6507 |       0.9558 |           0.2029 |              0.8481 |                0.3652 |                  0.5650 | Benign                 |           0.3652 |             0.0169 |   54.2000 |
| trace_moe_loao_T16_Recon-VulScan_seed43             | trace_moe   | Recon-VulScan           |     43 | F2    |      0.9837 |     0.5405 |       0.9675 |     0.6215 |      0.4477 |    0.6698 |       0.9333 |           0.1392 |              0.8427 |                0.3898 |                  0.5600 | Benign                 |           0.3898 |             0.0172 |  400.0000 |
| trace_moe_loao_T16_Recon-VulScan_seed43             | trace_moe   | Recon-VulScan           |     43 | G     |      0.9845 |     0.7212 |       0.9760 |     0.4299 |      0.3478 |    0.4866 |       0.9629 |           0.0412 |              0.8429 |                0.3947 |                  0.5482 | Benign                 |           0.3947 |             0.0185 |  253.2000 |
| trace_moe_loao_T16_Recon-VulScan_seed43             | trace_moe   | Recon-VulScan           |     43 | N     |      0.9766 |     0.5197 |       0.9328 |     0.5828 |      0.4366 |    0.6034 |       0.9539 |           0.1684 |              0.8487 |                0.4154 |                  0.5463 | Benign                 |           0.4154 |             0.0172 |  275.4000 |
| trace_moe_loao_T16_Recon-VulScan_seed43             | trace_moe   | Recon-VulScan           |     43 | P     |      0.9886 |     0.7093 |       0.9883 |     0.6831 |      0.6647 |    0.6584 |       0.8744 |           0.0368 |              0.8437 |                0.4144 |                  0.5433 | Benign                 |           0.4144 |             0.0190 |  254.9000 |
| trace_moe_loao_T16_Recon-VulScan_seed44             | trace_moe   | Recon-VulScan           |     44 | base  |      0.9817 |     0.7450 |       0.9711 |     0.6274 |      0.6008 |    0.6099 |       0.9759 |           0.1134 |              0.8423 |                0.3839 |                  0.5728 | Benign                 |           0.3839 |             0.0285 |   31.5000 |
| trace_moe_loao_T16_Recon-VulScan_seed44             | trace_moe   | Recon-VulScan           |     44 | F2    |      0.9829 |     0.6260 |       0.9808 |     0.6047 |      0.5451 |    0.6055 |       0.9524 |           0.0493 |              0.8516 |                0.4272 |                  0.5374 | Benign                 |           0.4272 |             0.0219 |  213.2000 |
| trace_moe_loao_T16_Recon-VulScan_seed44             | trace_moe   | Recon-VulScan           |     44 | G     |      0.9877 |     0.7250 |       0.9871 |     0.6097 |      0.6597 |    0.6576 |       0.9465 |           0.0363 |              0.8556 |                0.4478 |                  0.5049 | Benign                 |           0.4478 |             0.0205 |  140.1000 |
| trace_moe_loao_T16_Recon-VulScan_seed44             | trace_moe   | Recon-VulScan           |     44 | N     |      0.9758 |     0.7792 |       0.9450 |     0.6647 |      0.7327 |    0.6705 |       0.9729 |           0.2868 |              0.8502 |                0.3996 |                  0.5699 | Benign                 |           0.3996 |             0.0366 |  140.1000 |
| trace_moe_loao_T16_Recon-VulScan_seed44             | trace_moe   | Recon-VulScan           |     44 | P     |      0.9882 |     0.7003 |       0.9882 |     0.6825 |      0.6855 |    0.6944 |       0.9714 |           0.0355 |              0.8557 |                0.4222 |                  0.5305 | Benign                 |           0.4222 |             0.0210 |  147.2000 |
| trace_moe_loao_T16_Recon-VulScan_seed45             | trace_moe   | Recon-VulScan           |     45 | base  |      0.9861 |     0.6963 |       0.9804 |     0.7552 |      0.5105 |    0.7073 |       0.9732 |           0.0483 |              0.8467 |                0.3661 |                  0.5837 | Benign                 |           0.3661 |             0.0178 |   30.8000 |
| trace_moe_loao_T16_Recon-VulScan_seed45             | trace_moe   | Recon-VulScan           |     45 | F2    |      0.9838 |     0.6128 |       0.9813 |     0.6091 |      0.5196 |    0.6356 |       0.9262 |           0.0455 |              0.8475 |                0.3858 |                  0.5807 | Benign                 |           0.3858 |             0.0181 |  214.1000 |
| trace_moe_loao_T16_Recon-VulScan_seed45             | trace_moe   | Recon-VulScan           |     45 | G     |      0.9860 |     0.6334 |       0.9815 |     0.5120 |      0.4015 |    0.5618 |       0.9773 |           0.0418 |              0.8477 |                0.3927 |                  0.5797 | Benign                 |           0.3927 |             0.0163 |  140.7000 |
| trace_moe_loao_T16_Recon-VulScan_seed45             | trace_moe   | Recon-VulScan           |     45 | N     |      0.9850 |     0.7103 |       0.9785 |     0.7424 |      0.5305 |    0.6996 |       0.9642 |           0.0534 |              0.8488 |                0.4085 |                  0.5689 | Benign                 |           0.4085 |             0.0191 |  139.7000 |
| trace_moe_loao_T16_Recon-VulScan_seed45             | trace_moe   | Recon-VulScan           |     45 | P     |      0.9845 |     0.5450 |       0.9830 |     0.6182 |      0.4845 |    0.6325 |       0.9767 |           0.0394 |              0.8492 |                0.4085 |                  0.5748 | Benign                 |           0.4085 |             0.0166 |  143.9000 |
| trace_moe_loao_T16_Recon-VulScan_seed46             | trace_moe   | Recon-VulScan           |     46 | base  |      0.9835 |     0.6037 |       0.9793 |     0.6899 |      0.4981 |    0.6481 |       0.9802 |           0.0518 |              0.8478 |                0.4242 |                  0.5217 | Benign                 |           0.4242 |             0.0201 |   29.8000 |
| trace_moe_loao_T16_Recon-VulScan_seed46             | trace_moe   | Recon-VulScan           |     46 | F2    |      0.9838 |     0.5493 |       0.9816 |     0.6361 |      0.4538 |    0.6720 |       0.9838 |           0.0426 |              0.8519 |                0.4154 |                  0.5413 | Benign                 |           0.4154 |             0.0166 |  204.7000 |
| trace_moe_loao_T16_Recon-VulScan_seed46             | trace_moe   | Recon-VulScan           |     46 | G     |      0.9905 |     0.7868 |       0.9899 |     0.5444 |      0.7239 |    0.7473 |       0.9824 |           0.0349 |              0.8574 |                0.4518 |                  0.5177 | Benign                 |           0.4518 |             0.0187 |  141.6000 |
| trace_moe_loao_T16_Recon-VulScan_seed46             | trace_moe   | Recon-VulScan           |     46 | N     |      0.9862 |     0.6555 |       0.9745 |     0.7562 |      0.5513 |    0.6998 |       0.9686 |           0.1257 |              0.8593 |                0.4409 |                  0.5276 | Benign                 |           0.4409 |             0.0192 |  136.5000 |
| trace_moe_loao_T16_Recon-VulScan_seed46             | trace_moe   | Recon-VulScan           |     46 | P     |      0.9883 |     0.7409 |       0.9885 |     0.6408 |      0.7234 |    0.6504 |       0.9499 |           0.0359 |              0.8567 |                0.4764 |                  0.5197 | Benign                 |           0.4764 |             0.0227 |  140.6000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed42            | trace_moe   | TCP_IP-DoS-UDP          |     42 | base  |      0.1818 |     0.1878 |       0.1980 |     0.2395 |      0.1878 |    0.1878 |       0.5495 |           0.8339 |              0.7907 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.4196 |   34.5000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed42            | trace_moe   | TCP_IP-DoS-UDP          |     42 | F2    |      0.2012 |     0.3195 |       0.2050 |     0.3011 |      0.3195 |    0.3195 |       0.2872 |           0.8765 |              0.7977 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.7236 |  369.8000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed42            | trace_moe   | TCP_IP-DoS-UDP          |     42 | G     |      0.2656 |     0.5596 |       0.2760 |     0.5213 |      0.5597 |    0.5598 |       0.4156 |           0.8796 |              0.7920 |                1.0000 |                  1.0000 | TCP_IP-DDoS-UDP        |           1.0000 |             0.7155 |  256.8000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed42            | trace_moe   | TCP_IP-DoS-UDP          |     42 | N     |      0.2992 |     0.7923 |       0.3027 |     0.7691 |      0.7923 |    0.7923 |       0.4452 |           0.7060 |              0.7999 |                1.0000 |                  1.0000 | TCP_IP-DDoS-UDP        |           1.0000 |             0.7406 |  255.5000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed42            | trace_moe   | TCP_IP-DoS-UDP          |     42 | P     |      0.1531 |     0.1366 |       0.1537 |     0.1289 |      0.1366 |    0.1367 |       0.1578 |           0.8741 |              0.7954 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.7180 |  280.8000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed43            | trace_moe   | TCP_IP-DoS-UDP          |     43 | base  |      0.2464 |     0.9829 |       0.2465 |     0.9865 |      0.9829 |    0.9831 |       0.3176 |           0.7650 |              0.7920 |                1.0000 |                  1.0000 | TCP_IP-DDoS-UDP        |           1.0000 |             0.8579 |   56.4000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed43            | trace_moe   | TCP_IP-DoS-UDP          |     43 | F2    |      0.2532 |     0.9991 |       0.2535 |     0.9988 |      0.9991 |    0.9992 |       0.3807 |           0.7503 |              0.8019 |                1.0000 |                  1.0000 | TCP_IP-DDoS-UDP        |           1.0000 |             0.8578 |  381.3000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed43            | trace_moe   | TCP_IP-DoS-UDP          |     43 | G     |      0.2496 |     0.9978 |       0.2496 |     0.9983 |      0.9978 |    0.9979 |       0.3071 |           0.7513 |              0.8051 |                1.0000 |                  1.0000 | TCP_IP-DDoS-UDP        |           1.0000 |             0.8578 |  273.6000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed43            | trace_moe   | TCP_IP-DoS-UDP          |     43 | N     |      0.3470 |     0.9837 |       0.3517 |     0.9861 |      0.9837 |    0.9838 |       0.3481 |           0.7550 |              0.7994 |                1.0000 |                  1.0000 | TCP_IP-DDoS-UDP        |           1.0000 |             0.8579 |  247.3000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed43            | trace_moe   | TCP_IP-DoS-UDP          |     43 | P     |      0.2371 |     0.9477 |       0.2371 |     0.9145 |      0.9477 |    0.9477 |       0.3910 |           0.8008 |              0.8021 |                1.0000 |                  1.0000 | TCP_IP-DDoS-UDP        |           1.0000 |             0.8578 |  253.8000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed44            | trace_moe   | TCP_IP-DoS-UDP          |     44 | base  |      0.0595 |     0.2191 |       0.0630 |     0.2889 |      0.2191 |    0.2192 |       0.1804 |           0.9985 |              0.8104 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.8576 |   59.4000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed44            | trace_moe   | TCP_IP-DoS-UDP          |     44 | F2    |      0.4778 |     0.9996 |       0.5119 |     0.9997 |      0.9996 |    0.9998 |       0.4850 |           0.6774 |              0.8047 |                0.9997 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9997 |             0.8570 |  392.7000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed44            | trace_moe   | TCP_IP-DoS-UDP          |     44 | G     |      0.2496 |     0.9978 |       0.2496 |     0.9986 |      0.9978 |    0.9978 |       0.1630 |           0.7512 |              0.8066 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.8576 |  262.7000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed44            | trace_moe   | TCP_IP-DoS-UDP          |     44 | N     |      0.0738 |     0.2827 |       0.0738 |     0.3298 |      0.2827 |    0.2828 |       0.1988 |           0.9988 |              0.8127 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.8576 |  279.9000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed44            | trace_moe   | TCP_IP-DoS-UDP          |     44 | P     |      0.2488 |     0.9946 |       0.2488 |     0.9959 |      0.9946 |    0.9946 |       0.1907 |           0.7526 |              0.8099 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.8576 |  281.5000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed45            | trace_moe   | TCP_IP-DoS-UDP          |     45 | base  |      0.3369 |     0.9657 |       0.3416 |     0.9832 |      0.9657 |    0.9658 |       0.2916 |           0.6598 |              0.8065 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.7478 |   32.4000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed45            | trace_moe   | TCP_IP-DoS-UDP          |     45 | F2    |      0.2518 |     0.9900 |       0.2528 |     0.9606 |      0.9900 |    0.9901 |       0.2519 |           0.7588 |              0.8017 |                0.9996 |                  0.9999 | TCP_IP-DDoS-UDP        |           0.9996 |             0.8578 |  216.8000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed45            | trace_moe   | TCP_IP-DoS-UDP          |     45 | G     |      0.2498 |     0.9982 |       0.2498 |     0.9822 |      0.9982 |    0.9982 |       0.3384 |           0.7508 |              0.8077 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.8578 |  139.0000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed45            | trace_moe   | TCP_IP-DoS-UDP          |     45 | N     |      0.2428 |     0.8789 |       0.2498 |     0.9409 |      0.8789 |    0.8789 |       0.2285 |           0.7582 |              0.8038 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.8122 |  140.7000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed45            | trace_moe   | TCP_IP-DoS-UDP          |     45 | P     |      0.1690 |     0.6756 |       0.1690 |     0.6806 |      0.6756 |    0.6756 |       0.4099 |           0.9706 |              0.8088 |                1.0000 |                  1.0000 | TCP_IP-DDoS-UDP        |           1.0000 |             0.8578 |  145.2000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed46            | trace_moe   | TCP_IP-DoS-UDP          |     46 | base  |      0.6899 |     0.9374 |       0.7313 |     0.9196 |      0.9374 |    0.9374 |       0.8733 |           0.4884 |              0.7935 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.4563 |   31.3000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed46            | trace_moe   | TCP_IP-DoS-UDP          |     46 | F2    |      0.3736 |     0.9582 |       0.3774 |     0.7915 |      0.9582 |    0.9582 |       0.8311 |           0.6496 |              0.8021 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.7322 |  214.9000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed46            | trace_moe   | TCP_IP-DoS-UDP          |     46 | G     |      0.3225 |     0.2928 |       0.3818 |     0.2251 |      0.2928 |    0.2928 |       0.8208 |           0.7070 |              0.7992 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.5285 |  141.2000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed46            | trace_moe   | TCP_IP-DoS-UDP          |     46 | N     |      0.2558 |     0.8611 |       0.2672 |     0.5165 |      0.8611 |    0.8611 |       0.3657 |           0.7976 |              0.8044 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.8572 |  137.9000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed46            | trace_moe   | TCP_IP-DoS-UDP          |     46 | P     |      0.4013 |     0.6108 |       0.4028 |     0.4853 |      0.6108 |    0.6108 |       0.6766 |           0.7449 |              0.8039 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.5973 |  140.2000 |
| transformer_loao_T16_ARP_Spoofing_seed42            | transformer | ARP_Spoofing            |     42 | base  |      0.9930 |     0.9319 |       0.9852 |     0.8950 |      0.7778 |    0.8839 |       0.9777 |           0.0394 |              0.8203 |                0.5593 |                  0.1897 | Benign                 |           0.5593 |             0.0167 |   22.4000 |
| transformer_loao_T16_ARP_Spoofing_seed42            | transformer | ARP_Spoofing            |     42 | F2    |      0.9927 |     0.8974 |       0.9904 |     0.8267 |      0.7503 |    0.8825 |       0.9831 |           0.0296 |              0.8265 |                0.6056 |                  0.2597 | Benign                 |           0.6056 |             0.0162 |  145.6000 |
| transformer_loao_T16_ARP_Spoofing_seed42            | transformer | ARP_Spoofing            |     42 | G     |      0.9894 |     0.7514 |       0.9891 |     0.7938 |      0.6303 |    0.8605 |       0.7659 |           0.0301 |              0.8178 |                0.5946 |                  0.2996 | Benign                 |           0.5946 |             0.0157 |  118.3000 |
| transformer_loao_T16_ARP_Spoofing_seed42            | transformer | ARP_Spoofing            |     42 | N     |      0.9901 |     0.9011 |       0.9808 |     0.7936 |      0.7458 |    0.7878 |       0.9712 |           0.0325 |              0.8320 |                0.5830 |                  0.3245 | Benign                 |           0.5830 |             0.0204 |  112.3000 |
| transformer_loao_T16_ARP_Spoofing_seed42            | transformer | ARP_Spoofing            |     42 | P     |      0.9910 |     0.9074 |       0.9928 |     0.7992 |      0.8179 |    0.8594 |       0.7249 |           0.0195 |              0.8275 |                0.6061 |                  0.3094 | Benign                 |           0.6061 |             0.0201 |  126.6000 |
| transformer_loao_T16_ARP_Spoofing_seed43            | transformer | ARP_Spoofing            |     43 | base  |      0.9894 |     0.8360 |       0.9767 |     0.7863 |      0.6122 |    0.7635 |       0.9409 |           0.0714 |              0.8251 |                0.5124 |                  0.3488 | Benign                 |           0.5124 |             0.0177 |   35.2000 |
| transformer_loao_T16_ARP_Spoofing_seed43            | transformer | ARP_Spoofing            |     43 | F2    |      0.9894 |     0.7689 |       0.9862 |     0.7217 |      0.6216 |    0.7961 |       0.9776 |           0.0333 |              0.8213 |                0.5853 |                  0.3268 | Benign                 |           0.5853 |             0.0171 |  137.2000 |
| transformer_loao_T16_ARP_Spoofing_seed43            | transformer | ARP_Spoofing            |     43 | G     |      0.9879 |     0.7451 |       0.9846 |     0.7539 |      0.5267 |    0.7777 |       0.9532 |           0.0405 |              0.8283 |                0.5616 |                  0.3488 | Benign                 |           0.5616 |             0.0161 |  123.6000 |
| transformer_loao_T16_ARP_Spoofing_seed43            | transformer | ARP_Spoofing            |     43 | N     |      0.9898 |     0.8589 |       0.9837 |     0.8044 |      0.6879 |    0.7754 |       0.9676 |           0.0317 |              0.8308 |                0.5697 |                  0.3545 | Benign                 |           0.5697 |             0.0192 |  104.6000 |
| transformer_loao_T16_ARP_Spoofing_seed43            | transformer | ARP_Spoofing            |     43 | P     |      0.9887 |     0.8339 |       0.9867 |     0.8099 |      0.6433 |    0.8193 |       0.9549 |           0.0410 |              0.8296 |                0.5737 |                  0.3632 | Benign                 |           0.5737 |             0.0189 |  112.5000 |
| transformer_loao_T16_ARP_Spoofing_seed44            | transformer | ARP_Spoofing            |     44 | base  |      0.9913 |     0.9195 |       0.9850 |     0.8027 |      0.7752 |    0.8343 |       0.9609 |           0.0412 |              0.8304 |                0.5437 |                  0.3412 | Benign                 |           0.5437 |             0.0208 |   33.4000 |
| transformer_loao_T16_ARP_Spoofing_seed44            | transformer | ARP_Spoofing            |     44 | F2    |      0.9918 |     0.8389 |       0.9885 |     0.8067 |      0.6458 |    0.8305 |       0.9768 |           0.0307 |              0.8300 |                0.5333 |                  0.3592 | Benign                 |           0.5333 |             0.0178 |  144.8000 |
| transformer_loao_T16_ARP_Spoofing_seed44            | transformer | ARP_Spoofing            |     44 | G     |      0.9865 |     0.7112 |       0.9846 |     0.7257 |      0.4953 |    0.7637 |       0.7781 |           0.0420 |              0.8331 |                0.5651 |                  0.3586 | Benign                 |           0.5651 |             0.0170 |  151.7000 |
| transformer_loao_T16_ARP_Spoofing_seed44            | transformer | ARP_Spoofing            |     44 | N     |      0.9899 |     0.9434 |       0.9774 |     0.7706 |      0.8345 |    0.7991 |       0.9543 |           0.0417 |              0.8280 |                0.5385 |                  0.3794 | Benign                 |           0.5385 |             0.0307 |  127.5000 |
| transformer_loao_T16_ARP_Spoofing_seed44            | transformer | ARP_Spoofing            |     44 | P     |      0.9896 |     0.8344 |       0.9875 |     0.8282 |      0.6348 |    0.7936 |       0.9316 |           0.0421 |              0.8310 |                0.5749 |                  0.3586 | Benign                 |           0.5749 |             0.0192 |  117.7000 |
| transformer_loao_T16_ARP_Spoofing_seed45            | transformer | ARP_Spoofing            |     45 | base  |      0.9845 |     0.9284 |       0.9741 |     0.7610 |      0.9044 |    0.7644 |       0.9460 |           0.0426 |              0.8404 |                0.5789 |                  0.3730 | Benign                 |           0.5789 |             0.0319 |   35.2000 |
| transformer_loao_T16_ARP_Spoofing_seed45            | transformer | ARP_Spoofing            |     45 | F2    |      0.9855 |     0.9271 |       0.9822 |     0.6818 |      0.9054 |    0.7896 |       0.9425 |           0.0418 |              0.8373 |                0.5818 |                  0.3759 | Benign                 |           0.5818 |             0.0311 |  150.5000 |
| transformer_loao_T16_ARP_Spoofing_seed45            | transformer | ARP_Spoofing            |     45 | G     |      0.9828 |     0.9147 |       0.9836 |     0.6789 |      0.8883 |    0.7295 |       0.9569 |           0.0416 |              0.8287 |                0.5870 |                  0.3401 | Benign                 |           0.5870 |             0.0311 |  127.0000 |
| transformer_loao_T16_ARP_Spoofing_seed45            | transformer | ARP_Spoofing            |     45 | N     |      0.9846 |     0.9469 |       0.9775 |     0.7664 |      0.9245 |    0.7824 |       0.9520 |           0.0234 |              0.8422 |                0.6003 |                  0.3650 | Benign                 |           0.6003 |             0.0320 |  104.9000 |
| transformer_loao_T16_ARP_Spoofing_seed45            | transformer | ARP_Spoofing            |     45 | P     |      0.9833 |     0.9047 |       0.9841 |     0.6672 |      0.8841 |    0.7320 |       0.9532 |           0.0415 |              0.8369 |                0.5899 |                  0.3493 | Benign                 |           0.5899 |             0.0313 |  116.6000 |
| transformer_loao_T16_ARP_Spoofing_seed46            | transformer | ARP_Spoofing            |     46 | base  |      0.9867 |     0.9300 |       0.9894 |     0.8652 |      0.8828 |    0.8901 |       0.9817 |           0.0232 |              0.8394 |                0.7640 |                  0.0995 | Benign                 |           0.7640 |             0.0253 |   33.9000 |
| transformer_loao_T16_ARP_Spoofing_seed46            | transformer | ARP_Spoofing            |     46 | F2    |      0.9905 |     0.9254 |       0.9873 |     0.6572 |      0.7049 |    0.7613 |       0.9781 |           0.0417 |              0.8383 |                0.5477 |                  0.3597 | Benign                 |           0.5477 |             0.0221 |  181.1000 |
| transformer_loao_T16_ARP_Spoofing_seed46            | transformer | ARP_Spoofing            |     46 | G     |      0.9870 |     0.9237 |       0.9885 |     0.6590 |      0.8377 |    0.7748 |       0.9547 |           0.0414 |              0.8374 |                0.5200 |                  0.3499 | Benign                 |           0.5200 |             0.0308 |  116.3000 |
| transformer_loao_T16_ARP_Spoofing_seed46            | transformer | ARP_Spoofing            |     46 | N     |      0.9879 |     0.9373 |       0.9866 |     0.8032 |      0.8769 |    0.8403 |       0.9601 |           0.0235 |              0.8321 |                0.5737 |                  0.3707 | Benign                 |           0.5737 |             0.0315 |  102.7000 |
| transformer_loao_T16_ARP_Spoofing_seed46            | transformer | ARP_Spoofing            |     46 | P     |      0.9882 |     0.9511 |       0.9910 |     0.7422 |      0.8973 |    0.8290 |       0.9227 |           0.0292 |              0.8384 |                0.5755 |                  0.3516 | Benign                 |           0.5755 |             0.0316 |  138.1000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed42 | transformer | MQTT-DDoS-Publish_Flood |     42 | base  |      0.5139 |     0.5263 |       0.0880 |     0.4374 |      0.5263 |    0.5261 |       0.1561 |           0.9997 |              0.8390 |                0.9950 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9950 |             0.9965 |   36.9000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed42 | transformer | MQTT-DDoS-Publish_Flood |     42 | F2    |      0.7443 |     0.5902 |       0.3161 |     0.4980 |      0.5902 |    0.5902 |       0.1437 |           0.9998 |              0.8502 |                0.9988 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9988 |             0.7839 |  167.3000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed42 | transformer | MQTT-DDoS-Publish_Flood |     42 | G     |      0.6099 |     0.5709 |       0.0813 |     0.5222 |      0.5709 |    0.5709 |       0.0444 |           0.9998 |              0.8499 |                0.9956 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9956 |             0.9965 |  111.8000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed42 | transformer | MQTT-DDoS-Publish_Flood |     42 | N     |      0.6858 |     0.5244 |       0.1513 |     0.4476 |      0.5244 |    0.5243 |       0.3942 |           0.9996 |              0.8520 |                0.9926 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9926 |             0.9913 |  103.5000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed42 | transformer | MQTT-DDoS-Publish_Flood |     42 | P     |      0.6294 |     0.5723 |       0.0826 |     0.5267 |      0.5723 |    0.5723 |       0.0387 |           0.9998 |              0.8523 |                0.9964 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9964 |             0.9965 |  117.1000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed43 | transformer | MQTT-DDoS-Publish_Flood |     43 | base  |      0.1359 |     0.5760 |       0.0251 |     0.5753 |      0.5760 |    0.5760 |       0.0211 |           0.9996 |              0.8297 |                0.9988 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9988 |             0.9965 |   41.9000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed43 | transformer | MQTT-DDoS-Publish_Flood |     43 | F2    |      0.1348 |     0.6095 |       0.0458 |     0.5565 |      0.6095 |    0.6092 |       0.0387 |           0.9995 |              0.8069 |                0.9885 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9885 |             0.9965 |  151.7000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed43 | transformer | MQTT-DDoS-Publish_Flood |     43 | G     |      0.0416 |     0.5461 |       0.0160 |     0.4653 |      0.5461 |    0.5461 |       0.0129 |           0.9995 |              0.8479 |                0.9975 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9975 |             0.9964 |  126.1000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed43 | transformer | MQTT-DDoS-Publish_Flood |     43 | N     |      0.5888 |     0.5309 |       0.0549 |     0.5277 |      0.5309 |    0.5309 |       0.0630 |           0.9998 |              0.8493 |                0.9944 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9944 |             0.9965 |  106.7000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed43 | transformer | MQTT-DDoS-Publish_Flood |     43 | P     |      0.0650 |     0.5747 |       0.0164 |     0.4790 |      0.5747 |    0.5747 |       0.0131 |           0.9993 |              0.8466 |                0.9981 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9981 |             0.9964 |  118.8000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed44 | transformer | MQTT-DDoS-Publish_Flood |     44 | base  |      0.7816 |     0.6139 |       0.1797 |     0.5669 |      0.6139 |    0.6121 |       0.4315 |           0.9835 |              0.8362 |                0.9646 |                  0.9995 | MQTT-DoS-Publish_Flood |           0.9646 |             0.9111 |   34.7000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed44 | transformer | MQTT-DDoS-Publish_Flood |     44 | F2    |      0.6855 |     0.6492 |       0.1996 |     0.5312 |      0.6492 |    0.6344 |       0.1695 |           0.9995 |              0.8394 |                0.9464 |                  0.9942 | MQTT-DoS-Publish_Flood |           0.9464 |             0.8493 |  138.7000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed44 | transformer | MQTT-DDoS-Publish_Flood |     44 | G     |      0.4175 |     0.6561 |       0.0889 |     0.5770 |      0.6561 |    0.6537 |       0.0430 |           0.9997 |              0.8121 |                0.9777 |                  0.9996 | MQTT-DoS-Publish_Flood |           0.9777 |             0.9965 |  117.7000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed44 | transformer | MQTT-DDoS-Publish_Flood |     44 | N     |      0.6991 |     0.6231 |       0.1303 |     0.5865 |      0.6231 |    0.6214 |       0.3559 |           0.9992 |              0.8427 |                0.9671 |                  0.9998 | MQTT-DoS-Publish_Flood |           0.9671 |             0.9843 |  116.0000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed44 | transformer | MQTT-DDoS-Publish_Flood |     44 | P     |      0.4630 |     0.6652 |       0.1097 |     0.5661 |      0.6652 |    0.6581 |       0.0479 |           0.9997 |              0.8185 |                0.9748 |                  0.9996 | MQTT-DoS-Publish_Flood |           0.9748 |             0.9965 |  123.7000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed45 | transformer | MQTT-DDoS-Publish_Flood |     45 | base  |      0.4204 |     0.5705 |       0.1068 |     0.4249 |      0.5705 |    0.5701 |       0.3205 |           0.9996 |              0.8475 |                0.9918 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9918 |             0.9436 |   33.9000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed45 | transformer | MQTT-DDoS-Publish_Flood |     45 | F2    |      0.2507 |     0.6351 |       0.0972 |     0.5448 |      0.6351 |    0.6329 |       0.0913 |           0.9997 |              0.8483 |                0.9873 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9873 |             0.9965 |  151.6000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed45 | transformer | MQTT-DDoS-Publish_Flood |     45 | G     |      0.1555 |     0.6555 |       0.0468 |     0.6098 |      0.6555 |    0.6550 |       0.0343 |           0.9995 |              0.8471 |                0.9913 |                  0.9988 | MQTT-DoS-Publish_Flood |           0.9913 |             0.9965 |  151.6000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed45 | transformer | MQTT-DDoS-Publish_Flood |     45 | N     |      0.4139 |     0.6070 |       0.0907 |     0.4635 |      0.6070 |    0.6064 |       0.3196 |           0.9996 |              0.8495 |                0.9908 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9908 |             0.9957 |  126.1000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed45 | transformer | MQTT-DDoS-Publish_Flood |     45 | P     |      0.1783 |     0.6615 |       0.0508 |     0.6265 |      0.6615 |    0.6610 |       0.0379 |           0.9994 |              0.8484 |                0.9912 |                  0.9988 | MQTT-DoS-Publish_Flood |           0.9912 |             0.9965 |  114.9000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed46 | transformer | MQTT-DDoS-Publish_Flood |     46 | base  |      0.5091 |     0.6677 |       0.1806 |     0.6675 |      0.6677 |    0.6655 |       0.5559 |           0.9786 |              0.8422 |                0.9699 |                  0.9996 | MQTT-DoS-Publish_Flood |           0.9699 |             0.8831 |   35.5000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed46 | transformer | MQTT-DDoS-Publish_Flood |     46 | F2    |      0.3569 |     0.6320 |       0.1500 |     0.5705 |      0.6320 |    0.6277 |       0.1423 |           0.9997 |              0.8432 |                0.9601 |                  0.9979 | MQTT-DoS-Publish_Flood |           0.9601 |             0.9945 |  146.0000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed46 | transformer | MQTT-DDoS-Publish_Flood |     46 | G     |      0.1696 |     0.6020 |       0.0558 |     0.5903 |      0.6020 |    0.5992 |       0.0571 |           0.9997 |              0.8366 |                0.9796 |                  0.9938 | MQTT-DoS-Publish_Flood |           0.9796 |             0.9965 |  121.1000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed46 | transformer | MQTT-DDoS-Publish_Flood |     46 | N     |      0.4378 |     0.6651 |       0.1365 |     0.6591 |      0.6651 |    0.6618 |       0.4612 |           0.9994 |              0.8439 |                0.9723 |                  0.9999 | MQTT-DoS-Publish_Flood |           0.9723 |             0.9599 |  117.9000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed46 | transformer | MQTT-DDoS-Publish_Flood |     46 | P     |      0.1935 |     0.5936 |       0.0579 |     0.5918 |      0.5936 |    0.5907 |       0.0599 |           0.9997 |              0.8356 |                0.9787 |                  0.9969 | MQTT-DoS-Publish_Flood |           0.9787 |             0.9965 |  129.2000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed42     | transformer | MQTT-Malformed_Data     |     42 | base  |      0.9892 |     0.7560 |       0.9821 |     0.7037 |      0.4975 |    0.7049 |       0.9788 |           0.0421 |              0.7928 |                0.4636 |                  0.3077 | Benign                 |           0.4636 |             0.0152 |   41.4000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed42     | transformer | MQTT-Malformed_Data     |     42 | F2    |      0.9910 |     0.7906 |       0.9850 |     0.6880 |      0.5700 |    0.7521 |       0.9671 |           0.0420 |              0.8112 |                0.5260 |                  0.2945 | Benign                 |           0.5260 |             0.0154 |  147.8000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed42     | transformer | MQTT-Malformed_Data     |     42 | G     |      0.9937 |     0.8561 |       0.9849 |     0.7643 |      0.5093 |    0.7852 |       0.8562 |           0.0412 |              0.8065 |                0.4319 |                  0.3164 | Benign                 |           0.4319 |             0.0151 |  118.1000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed42     | transformer | MQTT-Malformed_Data     |     42 | N     |      0.9928 |     0.8694 |       0.9859 |     0.8115 |      0.6154 |    0.8087 |       0.9705 |           0.0419 |              0.8074 |                0.5127 |                  0.3054 | Benign                 |           0.5127 |             0.0164 |  110.2000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed42     | transformer | MQTT-Malformed_Data     |     42 | P     |      0.9939 |     0.9100 |       0.9920 |     0.8097 |      0.7684 |    0.7863 |       0.9668 |           0.0306 |              0.8099 |                0.4838 |                  0.3349 | Benign                 |           0.4838 |             0.0195 |  128.5000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed43     | transformer | MQTT-Malformed_Data     |     43 | base  |      0.9894 |     0.7352 |       0.9817 |     0.6138 |      0.4753 |    0.6990 |       0.9537 |           0.0416 |              0.7916 |                0.3476 |                  0.3585 | ARP_Spoofing           |           0.3863 |             0.0471 |   39.8000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed43     | transformer | MQTT-Malformed_Data     |     43 | F2    |      0.9930 |     0.8512 |       0.9861 |     0.6181 |      0.6184 |    0.7217 |       0.9795 |           0.0407 |              0.7914 |                0.4711 |                  0.3562 | Benign                 |           0.4711 |             0.0161 |  138.9000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed43     | transformer | MQTT-Malformed_Data     |     43 | G     |      0.9934 |     0.8634 |       0.9889 |     0.7584 |      0.6713 |    0.7940 |       0.9744 |           0.0419 |              0.7804 |                0.5323 |                  0.2962 | Benign                 |           0.5323 |             0.0161 |  116.5000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed43     | transformer | MQTT-Malformed_Data     |     43 | N     |      0.9918 |     0.8581 |       0.9875 |     0.7185 |      0.6910 |    0.7851 |       0.9727 |           0.0426 |              0.7936 |                0.5566 |                  0.3008 | Benign                 |           0.5566 |             0.0179 |  106.0000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed43     | transformer | MQTT-Malformed_Data     |     43 | P     |      0.9926 |     0.8663 |       0.9926 |     0.7444 |      0.8186 |    0.7970 |       0.9773 |           0.0412 |              0.7872 |                0.5681 |                  0.3268 | Benign                 |           0.5681 |             0.0213 |  124.4000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed44     | transformer | MQTT-Malformed_Data     |     44 | base  |      0.9887 |     0.7509 |       0.9705 |     0.6156 |      0.5554 |    0.6792 |       0.8971 |           0.1819 |              0.7983 |                0.4942 |                  0.3695 | Benign                 |           0.4942 |             0.0162 |   33.8000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed44     | transformer | MQTT-Malformed_Data     |     44 | F2    |      0.9900 |     0.7303 |       0.9847 |     0.6192 |      0.5344 |    0.6772 |       0.9769 |           0.0426 |              0.8017 |                0.5277 |                  0.3320 | Benign                 |           0.5277 |             0.0156 |  145.2000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed44     | transformer | MQTT-Malformed_Data     |     44 | G     |      0.9947 |     0.9341 |       0.9834 |     0.6258 |      0.5525 |    0.7085 |       0.9116 |           0.0413 |              0.7941 |                0.3938 |                  0.4059 | Benign                 |           0.3938 |             0.0159 |  154.3000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed44     | transformer | MQTT-Malformed_Data     |     44 | N     |      0.9910 |     0.8534 |       0.9802 |     0.6693 |      0.6093 |    0.6959 |       0.8884 |           0.0726 |              0.8073 |                0.4896 |                  0.4209 | Benign                 |           0.4896 |             0.0186 |  128.1000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed44     | transformer | MQTT-Malformed_Data     |     44 | P     |      0.9949 |     0.9336 |       0.9897 |     0.6813 |      0.6666 |    0.7441 |       0.9092 |           0.0299 |              0.8004 |                0.4630 |                  0.4082 | Benign                 |           0.4630 |             0.0183 |  121.5000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed45     | transformer | MQTT-Malformed_Data     |     45 | base  |      0.9880 |     0.8950 |       0.9871 |     0.7540 |      0.7360 |    0.7554 |       0.9680 |           0.0423 |              0.8080 |                0.6386 |                  0.2979 | Benign                 |           0.6386 |             0.0294 |   40.8000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed45     | transformer | MQTT-Malformed_Data     |     45 | F2    |      0.9876 |     0.8946 |       0.9864 |     0.6973 |      0.7109 |    0.7513 |       0.9834 |           0.0427 |              0.8049 |                0.5600 |                  0.3487 | Benign                 |           0.5600 |             0.0282 |  158.4000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed45     | transformer | MQTT-Malformed_Data     |     45 | G     |      0.9865 |     0.9184 |       0.9849 |     0.7054 |      0.7738 |    0.7477 |       0.9740 |           0.0414 |              0.8053 |                0.5779 |                  0.2500 | Benign                 |           0.5779 |             0.0307 |  118.4000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed45     | transformer | MQTT-Malformed_Data     |     45 | N     |      0.9863 |     0.8872 |       0.9854 |     0.7287 |      0.7327 |    0.7362 |       0.9715 |           0.0423 |              0.8080 |                0.6409 |                  0.2893 | Benign                 |           0.6409 |             0.0318 |  104.3000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed45     | transformer | MQTT-Malformed_Data     |     45 | P     |      0.9874 |     0.9130 |       0.9870 |     0.7044 |      0.8218 |    0.7341 |       0.9735 |           0.0415 |              0.8074 |                0.5935 |                  0.2500 | Benign                 |           0.5935 |             0.0314 |  128.3000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed46     | transformer | MQTT-Malformed_Data     |     46 | base  |      0.9918 |     0.8994 |       0.9868 |     0.7599 |      0.6780 |    0.7751 |       0.9797 |           0.0401 |              0.7925 |                0.4919 |                  0.3510 | Benign                 |           0.4919 |             0.0185 |   34.2000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed46     | transformer | MQTT-Malformed_Data     |     46 | F2    |      0.9945 |     0.9250 |       0.9905 |     0.7117 |      0.7568 |    0.8045 |       0.9873 |           0.0398 |              0.7928 |                0.5548 |                  0.3181 | Benign                 |           0.5548 |             0.0186 |  175.8000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed46     | transformer | MQTT-Malformed_Data     |     46 | G     |      0.9920 |     0.9180 |       0.9892 |     0.8033 |      0.7320 |    0.8301 |       0.9843 |           0.0395 |              0.7895 |                0.4850 |                  0.2714 | Benign                 |           0.4850 |             0.0183 |  116.4000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed46     | transformer | MQTT-Malformed_Data     |     46 | N     |      0.9914 |     0.9254 |       0.9893 |     0.7804 |      0.7618 |    0.8078 |       0.9693 |           0.0400 |              0.7902 |                0.5479 |                  0.3389 | Benign                 |           0.5479 |             0.0202 |  105.1000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed46     | transformer | MQTT-Malformed_Data     |     46 | P     |      0.9935 |     0.9303 |       0.9939 |     0.8214 |      0.8621 |    0.8432 |       0.9820 |           0.0390 |              0.7915 |                0.5491 |                  0.2777 | Benign                 |           0.5491 |             0.0212 |  128.5000 |
| transformer_loao_T16_Recon-VulScan_seed42           | transformer | Recon-VulScan           |     42 | base  |      0.9865 |     0.7758 |       0.9812 |     0.6138 |      0.5947 |    0.6238 |       0.8926 |           0.0428 |              0.8356 |                0.3671 |                  0.5394 | Benign                 |           0.3671 |             0.0228 |   35.0000 |
| transformer_loao_T16_Recon-VulScan_seed42           | transformer | Recon-VulScan           |     42 | F2    |      0.9889 |     0.8443 |       0.9827 |     0.5616 |      0.5739 |    0.6617 |       0.9641 |           0.0424 |              0.8353 |                0.4075 |                  0.5079 | Benign                 |           0.4075 |             0.0195 |  159.9000 |
| transformer_loao_T16_Recon-VulScan_seed42           | transformer | Recon-VulScan           |     42 | G     |      0.9910 |     0.8498 |       0.9795 |     0.5729 |      0.4322 |    0.6326 |       0.9491 |           0.0398 |              0.8145 |                0.3720 |                  0.4921 | Benign                 |           0.3720 |             0.0153 |  112.5000 |
| transformer_loao_T16_Recon-VulScan_seed42           | transformer | Recon-VulScan           |     42 | N     |      0.9877 |     0.8566 |       0.9840 |     0.6406 |      0.6685 |    0.6278 |       0.9361 |           0.0426 |              0.8357 |                0.4390 |                  0.5039 | Benign                 |           0.4390 |             0.0305 |  115.5000 |
| transformer_loao_T16_Recon-VulScan_seed42           | transformer | Recon-VulScan           |     42 | P     |      0.9907 |     0.8594 |       0.9833 |     0.5982 |      0.5462 |    0.6522 |       0.9154 |           0.0392 |              0.8226 |                0.4026 |                  0.5010 | Benign                 |           0.4026 |             0.0169 |  113.3000 |
| transformer_loao_T16_Recon-VulScan_seed43           | transformer | Recon-VulScan           |     43 | base  |      0.9862 |     0.7258 |       0.9766 |     0.6263 |      0.4132 |    0.6154 |       0.9519 |           0.0428 |              0.8400 |                0.3248 |                  0.5709 | Benign                 |           0.3248 |             0.0179 |   42.1000 |
| transformer_loao_T16_Recon-VulScan_seed43           | transformer | Recon-VulScan           |     43 | F2    |      0.9861 |     0.6600 |       0.9768 |     0.5416 |      0.3482 |    0.5988 |       0.9739 |           0.0425 |              0.8453 |                0.3002 |                  0.5935 | Benign                 |           0.3002 |             0.0171 |  150.0000 |
| transformer_loao_T16_Recon-VulScan_seed43           | transformer | Recon-VulScan           |     43 | G     |      0.9888 |     0.7324 |       0.9757 |     0.5306 |      0.2902 |    0.5967 |       0.9706 |           0.0415 |              0.8413 |                0.2904 |                  0.5738 | Benign                 |           0.2904 |             0.0154 |  121.5000 |
| transformer_loao_T16_Recon-VulScan_seed43           | transformer | Recon-VulScan           |     43 | N     |      0.9876 |     0.8052 |       0.9767 |     0.6206 |      0.4634 |    0.6295 |       0.9341 |           0.0512 |              0.8509 |                0.3593 |                  0.5728 | Benign                 |           0.3593 |             0.0195 |  133.1000 |
| transformer_loao_T16_Recon-VulScan_seed43           | transformer | Recon-VulScan           |     43 | P     |      0.9910 |     0.9146 |       0.9834 |     0.5797 |      0.5975 |    0.6271 |       0.9697 |           0.0417 |              0.8443 |                0.3406 |                  0.5728 | Benign                 |           0.3406 |             0.0223 |  115.5000 |
| transformer_loao_T16_Recon-VulScan_seed44           | transformer | Recon-VulScan           |     44 | base  |      0.9857 |     0.7474 |       0.9773 |     0.6050 |      0.5986 |    0.5901 |       0.9673 |           0.1041 |              0.8274 |                0.3612 |                  0.5148 | Benign                 |           0.3612 |             0.0287 |   35.1000 |
| transformer_loao_T16_Recon-VulScan_seed44           | transformer | Recon-VulScan           |     44 | F2    |      0.9861 |     0.6915 |       0.9810 |     0.5543 |      0.4913 |    0.6219 |       0.9748 |           0.0425 |              0.8342 |                0.3819 |                  0.5315 | Benign                 |           0.3819 |             0.0178 |  136.6000 |
| transformer_loao_T16_Recon-VulScan_seed44           | transformer | Recon-VulScan           |     44 | G     |      0.9896 |     0.7623 |       0.9805 |     0.6259 |      0.4208 |    0.6458 |       0.9653 |           0.0406 |              0.8328 |                0.3435 |                  0.5541 | Benign                 |           0.3435 |             0.0160 |  117.3000 |
| transformer_loao_T16_Recon-VulScan_seed44           | transformer | Recon-VulScan           |     44 | N     |      0.9874 |     0.8186 |       0.9764 |     0.6485 |      0.6596 |    0.6404 |       0.9397 |           0.1279 |              0.8386 |                0.3701 |                  0.5305 | Benign                 |           0.3701 |             0.0305 |  115.5000 |
| transformer_loao_T16_Recon-VulScan_seed44           | transformer | Recon-VulScan           |     44 | P     |      0.9916 |     0.9186 |       0.9877 |     0.6442 |      0.7192 |    0.6347 |       0.9597 |           0.0383 |              0.8347 |                0.3681 |                  0.5551 | Benign                 |           0.3681 |             0.0278 |  125.3000 |
| transformer_loao_T16_Recon-VulScan_seed45           | transformer | Recon-VulScan           |     45 | base  |      0.9830 |     0.7506 |       0.9660 |     0.5620 |      0.4469 |    0.5538 |       0.9116 |           0.0433 |              0.8146 |                0.2795 |                  0.6417 | Recon-Port_Scan        |           0.3031 |             0.0221 |   33.6000 |
| transformer_loao_T16_Recon-VulScan_seed45           | transformer | Recon-VulScan           |     45 | F2    |      0.9887 |     0.8661 |       0.9798 |     0.5178 |      0.5112 |    0.5707 |       0.9736 |           0.0422 |              0.8219 |                0.3110 |                  0.6476 | Recon-Port_Scan        |           0.3661 |             0.0309 |  146.3000 |
| transformer_loao_T16_Recon-VulScan_seed45           | transformer | Recon-VulScan           |     45 | G     |      0.9875 |     0.9212 |       0.9773 |     0.4762 |      0.4715 |    0.5412 |       0.9622 |           0.0417 |              0.8320 |                0.2874 |                  0.6161 | Recon-Port_Scan        |           0.3238 |             0.0209 |  139.3000 |
| transformer_loao_T16_Recon-VulScan_seed45           | transformer | Recon-VulScan           |     45 | N     |      0.9832 |     0.7722 |       0.9701 |     0.5603 |      0.5097 |    0.5608 |       0.9131 |           0.0431 |              0.8329 |                0.3100 |                  0.6329 | Recon-Port_Scan        |           0.3287 |             0.0217 |  111.1000 |
| transformer_loao_T16_Recon-VulScan_seed45           | transformer | Recon-VulScan           |     45 | P     |      0.9878 |     0.9228 |       0.9834 |     0.4937 |      0.7241 |    0.5128 |       0.9613 |           0.0410 |              0.8390 |                0.3199 |                  0.6211 | Recon-Port_Scan        |           0.3238 |             0.0126 |  147.1000 |
| transformer_loao_T16_Recon-VulScan_seed46           | transformer | Recon-VulScan           |     46 | base  |      0.9850 |     0.7818 |       0.9704 |     0.5329 |      0.4182 |    0.5502 |       0.9489 |           0.0627 |              0.8323 |                0.2402 |                  0.6654 | Recon-Port_Scan        |           0.3012 |             0.0273 |   35.5000 |
| transformer_loao_T16_Recon-VulScan_seed46           | transformer | Recon-VulScan           |     46 | F2    |      0.9829 |     0.5941 |       0.9795 |     0.5419 |      0.4641 |    0.5797 |       0.9487 |           0.0432 |              0.8347 |                0.3120 |                  0.6230 | Recon-Port_Scan        |           0.3297 |             0.0390 |  178.3000 |
| transformer_loao_T16_Recon-VulScan_seed46           | transformer | Recon-VulScan           |     46 | G     |      0.9889 |     0.7278 |       0.9814 |     0.6137 |      0.4837 |    0.6391 |       0.9663 |           0.0413 |              0.7589 |                0.0384 |                  0.6152 | Recon-Port_Scan        |           0.3100 |             0.0385 |  129.6000 |
| transformer_loao_T16_Recon-VulScan_seed46           | transformer | Recon-VulScan           |     46 | N     |      0.9844 |     0.8150 |       0.9773 |     0.5792 |      0.6159 |    0.6034 |       0.9223 |           0.0431 |              0.8340 |                0.3258 |                  0.6348 | Recon-Port_Scan        |           0.3406 |             0.0152 |  110.6000 |
| transformer_loao_T16_Recon-VulScan_seed46           | transformer | Recon-VulScan           |     46 | P     |      0.9919 |     0.9022 |       0.9849 |     0.6535 |      0.5824 |    0.6811 |       0.9690 |           0.0408 |              0.8245 |                0.2943 |                  0.6211 | Recon-Port_Scan        |           0.3150 |             0.0397 |  123.2000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed42          | transformer | TCP_IP-DoS-UDP          |     42 | base  |      0.7261 |     0.8147 |       0.8431 |     0.8365 |      0.8149 |    0.8149 |       0.8391 |           0.3210 |              0.7839 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.2517 |   35.9000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed42          | transformer | TCP_IP-DoS-UDP          |     42 | F2    |      0.8984 |     0.9995 |       0.9328 |     0.9612 |      0.9995 |    0.9996 |       0.8872 |           0.1393 |              0.7836 |                0.9999 |                  0.9999 | TCP_IP-DDoS-UDP        |           0.9999 |             0.4202 |  153.2000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed42          | transformer | TCP_IP-DoS-UDP          |     42 | G     |      0.2903 |     0.1642 |       0.4277 |     0.2906 |      0.1641 |    0.1642 |       0.2680 |           0.6475 |              0.7709 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.3975 |  129.0000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed42          | transformer | TCP_IP-DoS-UDP          |     42 | N     |      0.3527 |     0.4225 |       0.4794 |     0.5400 |      0.4227 |    0.4227 |       0.6441 |           0.6387 |              0.7790 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.4244 |  108.4000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed42          | transformer | TCP_IP-DoS-UDP          |     42 | P     |      0.2755 |     0.0960 |       0.4722 |     0.1628 |      0.0960 |    0.0960 |       0.5864 |           0.6232 |              0.7723 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.3883 |  117.6000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed43          | transformer | TCP_IP-DoS-UDP          |     43 | base  |      0.5308 |     0.0068 |       0.6468 |     0.0073 |      0.0068 |    0.0068 |       0.6675 |           0.3947 |              0.7898 |                1.0000 |                  1.0000 | TCP_IP-DDoS-UDP        |           1.0000 |             0.2179 |   35.9000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed43          | transformer | TCP_IP-DoS-UDP          |     43 | F2    |      0.7313 |     0.2858 |       0.9321 |     0.6724 |      0.9876 |    0.7406 |       0.9922 |           0.0972 |              0.7074 |                0.7632 |                  0.9996 | TCP_IP-DDoS-UDP        |           0.7632 |             0.0593 |  146.4000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed43          | transformer | TCP_IP-DoS-UDP          |     43 | G     |      0.1441 |     0.0246 |       0.5563 |     0.0223 |      0.0246 |    0.0246 |       0.1644 |           0.5030 |              0.7930 |                1.0000 |                  1.0000 | TCP_IP-DDoS-UDP        |           1.0000 |             0.3018 |  123.2000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed43          | transformer | TCP_IP-DoS-UDP          |     43 | N     |      0.3388 |     0.0142 |       0.5899 |     0.0179 |      0.0142 |    0.0142 |       0.6678 |           0.5074 |              0.7978 |                1.0000 |                  1.0000 | TCP_IP-DDoS-UDP        |           1.0000 |             0.2149 |  105.6000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed43          | transformer | TCP_IP-DoS-UDP          |     43 | P     |      0.3400 |     0.0503 |       0.5928 |     0.0501 |      0.0503 |    0.0503 |       0.5876 |           0.4515 |              0.7992 |                1.0000 |                  1.0000 | TCP_IP-DDoS-UDP        |           1.0000 |             0.2376 |  113.6000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed44          | transformer | TCP_IP-DoS-UDP          |     44 | base  |      0.5454 |     0.0116 |       0.6859 |     0.0117 |      0.0116 |    0.0116 |       0.5664 |           0.3344 |              0.7806 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.1981 |   41.4000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed44          | transformer | TCP_IP-DoS-UDP          |     44 | F2    |      0.8743 |     0.9336 |       0.9277 |     0.8865 |      0.9334 |    0.9334 |       0.9589 |           0.1727 |              0.7820 |                0.9999 |                  0.9999 | TCP_IP-DDoS-UDP        |           0.9999 |             0.2315 |  149.3000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed44          | transformer | TCP_IP-DoS-UDP          |     44 | G     |      0.3459 |     0.0223 |       0.5148 |     0.0190 |      0.0223 |    0.0223 |       0.0735 |           0.5163 |              0.7650 |                1.0000 |                  1.0000 | TCP_IP-DDoS-UDP        |           1.0000 |             0.2590 |  127.0000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed44          | transformer | TCP_IP-DoS-UDP          |     44 | N     |      0.5987 |     0.0134 |       0.6941 |     0.0118 |      0.0134 |    0.0134 |       0.6150 |           0.3251 |              0.7920 |                1.0000 |                  1.0000 | TCP_IP-DDoS-UDP        |           1.0000 |             0.1978 |  134.8000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed44          | transformer | TCP_IP-DoS-UDP          |     44 | P     |      0.3595 |     0.1074 |       0.6014 |     0.1304 |      0.1073 |    0.1073 |       0.3150 |           0.5172 |              0.7741 |                1.0000 |                  1.0000 | TCP_IP-DDoS-UDP        |           1.0000 |             0.3027 |  127.6000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed45          | transformer | TCP_IP-DoS-UDP          |     45 | base  |      0.6651 |     0.4319 |       0.7896 |     0.3865 |      0.4319 |    0.4319 |       0.4833 |           0.3259 |              0.7946 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.2126 |   35.7000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed45          | transformer | TCP_IP-DoS-UDP          |     45 | F2    |      0.4999 |     0.3087 |       0.6015 |     0.2426 |      0.3083 |    0.3083 |       0.8866 |           0.5110 |              0.7936 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.2449 |  151.4000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed45          | transformer | TCP_IP-DoS-UDP          |     45 | G     |      0.6230 |     0.2931 |       0.7462 |     0.2150 |      0.2931 |    0.2930 |       0.3734 |           0.3317 |              0.7758 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.2257 |  127.6000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed45          | transformer | TCP_IP-DoS-UDP          |     45 | N     |      0.7066 |     0.4830 |       0.8180 |     0.3843 |      0.4830 |    0.4830 |       0.6130 |           0.3045 |              0.7964 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.2025 |  105.9000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed45          | transformer | TCP_IP-DoS-UDP          |     45 | P     |      0.6583 |     0.3464 |       0.7556 |     0.2796 |      0.3464 |    0.3464 |       0.4380 |           0.3368 |              0.7925 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.2284 |  117.1000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed46          | transformer | TCP_IP-DoS-UDP          |     46 | base  |      0.1191 |     0.0041 |       0.3704 |     0.0034 |      0.0041 |    0.0041 |       0.3367 |           0.6839 |              0.7655 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.3645 |   35.3000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed46          | transformer | TCP_IP-DoS-UDP          |     46 | F2    |      0.1374 |     0.1147 |       0.1942 |     0.1035 |      0.1147 |    0.1147 |       0.3094 |           0.8765 |              0.7816 |                0.9998 |                  0.9990 | TCP_IP-DDoS-UDP        |           0.9998 |             0.5655 |  175.0000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed46          | transformer | TCP_IP-DoS-UDP          |     46 | G     |      0.1094 |     0.0423 |       0.1461 |     0.0454 |      0.0421 |    0.0421 |       0.2727 |           0.8686 |              0.7778 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.6978 |  140.0000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed46          | transformer | TCP_IP-DoS-UDP          |     46 | N     |      0.1238 |     0.0065 |       0.3942 |     0.0051 |      0.0065 |    0.0065 |       0.4725 |           0.6635 |              0.7742 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.4083 |  107.0000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed46          | transformer | TCP_IP-DoS-UDP          |     46 | P     |      0.1258 |     0.0399 |       0.2396 |     0.0376 |      0.0398 |    0.0398 |       0.2742 |           0.8124 |              0.7759 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.2833 |  152.5000 |

## Hypotheses H3/H4 (Protocol v2 contrasts)

| hypothesis   | model       | group   | contrast   | metric            |   n_seeds |   seeds_positive |    mean |      lo |      hi | verdict                  |
|:-------------|:------------|:--------|:-----------|:------------------|----------:|-----------------:|--------:|--------:|--------:|:-------------------------|
| H3a          | trace_moe   | flood   | G - N      | A_sib_raw         |         5 |                3 |  0.0428 | -0.1350 |  0.2388 | INCONCLUSIVE             |
| H3a          | transformer | flood   | G - N      | A_sib_raw         |         5 |                2 | -0.0314 | -0.0752 |  0.0107 | INCONCLUSIVE             |
| H3b          | trace_moe   | flood   | G - base   | A_sib_raw         |         5 |                4 |  0.0740 | -0.1316 |  0.2686 | INCONCLUSIVE             |
| H3b          | transformer | flood   | G - base   | A_sib_raw         |         5 |                1 | -0.0647 | -0.1859 |  0.0077 | INCONCLUSIVE             |
| H3c          | trace_moe   | benign  | P - N      | A_sib_raw         |         5 |                4 |  0.1000 |  0.0190 |  0.1620 | SUPPORTED                |
| H3c          | transformer | benign  | P - N      | A_sib_raw         |         5 |                4 |  0.0391 |  0.0037 |  0.0729 | SUPPORTED                |
| H3d          | trace_moe   | benign  | G - N      | A_sib_raw         |         5 |                0 | -0.0760 | -0.1014 | -0.0448 | NOT SUPPORTED (opposite) |
| H3d          | transformer | benign  | G - N      | A_sib_raw         |         5 |                0 | -0.1121 | -0.1709 | -0.0512 | NOT SUPPORTED (opposite) |
| H3e          | trace_moe   | flood   | F2 - G     | A_sib_raw         |         5 |                2 |  0.0334 | -0.0729 |  0.1797 | INCONCLUSIVE             |
| H3e          | transformer | flood   | F2 - G     | A_sib_raw         |         5 |                4 |  0.2883 |  0.0991 |  0.4716 | SUPPORTED                |
| H4a          | trace_moe   | all     | G - base   | known_macro_f1_19 |         5 |                5 |  0.0059 |  0.0045 |  0.0070 | SUPPORTED (non-inferior) |
| H4a          | transformer | all     | G - base   | known_macro_f1_19 |         5 |                1 | -0.0049 | -0.0097 | -0.0003 | SUPPORTED (non-inferior) |
| H4b          | trace_moe   | all     | P - base   | known_macro_f1_19 |         5 |                5 |  0.0069 |  0.0057 |  0.0082 | SUPPORTED (non-inferior) |
| H4b          | transformer | all     | P - base   | known_macro_f1_19 |         5 |                3 |  0.0017 | -0.0012 |  0.0045 | SUPPORTED (non-inferior) |

## Stage 3 (thresholds on Benign validation windows)

| arm   | attack                  |   seed | score_budget   |   heldout_detection |   benign_test_alert_rate |   benign_alerts_per_10k |
|:------|:------------------------|-------:|:---------------|--------------------:|-------------------------:|------------------------:|
| base  | ARP_Spoofing            |     42 | raw_b0.01      |              0.1475 |                   0.0077 |                 77.1441 |
| base  | ARP_Spoofing            |     42 | raw_b0.05      |              0.2903 |                   0.0646 |                646.4141 |
| base  | ARP_Spoofing            |     42 | z_b0.01        |              0.0885 |                   0.0067 |                 67.3016 |
| base  | ARP_Spoofing            |     42 | z_b0.05        |              0.1903 |                   0.0639 |                638.9657 |
| base  | ARP_Spoofing            |     42 | pc_b0.01       |              0.2273 |                   0.0082 |                 82.4644 |
| base  | ARP_Spoofing            |     42 | pc_b0.05       |              0.3806 |                   0.0634 |                633.9115 |
| F2    | ARP_Spoofing            |     42 | raw_b0.01      |              0.2313 |                   0.0317 |                317.0887 |
| F2    | ARP_Spoofing            |     42 | raw_b0.05      |              0.3817 |                   0.0966 |                965.8970 |
| F2    | ARP_Spoofing            |     42 | z_b0.01        |              0.1758 |                   0.0371 |                371.3556 |
| F2    | ARP_Spoofing            |     42 | z_b0.05        |              0.3129 |                   0.0949 |                949.1381 |
| F2    | ARP_Spoofing            |     42 | pc_b0.01       |              0.2591 |                   0.0273 |                273.1964 |
| F2    | ARP_Spoofing            |     42 | pc_b0.05       |              0.4135 |                   0.0967 |                966.6950 |
| G     | ARP_Spoofing            |     42 | raw_b0.01      |              0.0596 |                   0.0048 |                 48.4146 |
| G     | ARP_Spoofing            |     42 | raw_b0.05      |              0.1365 |                   0.0323 |                322.9411 |
| G     | ARP_Spoofing            |     42 | z_b0.01        |              0.0197 |                   0.0040 |                 40.4341 |
| G     | ARP_Spoofing            |     42 | z_b0.05        |              0.1209 |                   0.0309 |                309.1083 |
| G     | ARP_Spoofing            |     42 | pc_b0.01       |              0.1093 |                   0.0069 |                 68.6316 |
| G     | ARP_Spoofing            |     42 | pc_b0.05       |              0.1920 |                   0.0338 |                338.3699 |
| N     | ARP_Spoofing            |     42 | raw_b0.01      |              0.2128 |                   0.0107 |                107.4697 |
| N     | ARP_Spoofing            |     42 | raw_b0.05      |              0.3279 |                   0.0658 |                657.8527 |
| N     | ARP_Spoofing            |     42 | z_b0.01        |              0.2030 |                   0.0104 |                104.0115 |
| N     | ARP_Spoofing            |     42 | z_b0.05        |              0.3719 |                   0.0645 |                645.0841 |
| N     | ARP_Spoofing            |     42 | pc_b0.01       |              0.2643 |                   0.0092 |                 91.5088 |
| N     | ARP_Spoofing            |     42 | pc_b0.05       |              0.3869 |                   0.0653 |                653.3305 |
| P     | ARP_Spoofing            |     42 | raw_b0.01      |              0.3083 |                   0.0099 |                 99.2232 |
| P     | ARP_Spoofing            |     42 | raw_b0.05      |              0.6027 |                   0.0546 |                546.1268 |
| P     | ARP_Spoofing            |     42 | z_b0.01        |              0.2695 |                   0.0106 |                106.4056 |
| P     | ARP_Spoofing            |     42 | z_b0.05        |              0.5934 |                   0.0543 |                542.6687 |
| P     | ARP_Spoofing            |     42 | pc_b0.01       |              0.3436 |                   0.0103 |                103.4795 |
| P     | ARP_Spoofing            |     42 | pc_b0.05       |              0.6223 |                   0.0527 |                526.7078 |
| base  | ARP_Spoofing            |     43 | raw_b0.01      |              0.1215 |                   0.0589 |                589.4871 |
| base  | ARP_Spoofing            |     43 | raw_b0.05      |              0.1816 |                   0.0946 |                945.6799 |
| base  | ARP_Spoofing            |     43 | z_b0.01        |              0.1232 |                   0.0589 |                589.4871 |
| base  | ARP_Spoofing            |     43 | z_b0.05        |              0.2435 |                   0.0938 |                937.6995 |
| base  | ARP_Spoofing            |     43 | pc_b0.01       |              0.1752 |                   0.0447 |                447.4356 |
| base  | ARP_Spoofing            |     43 | pc_b0.05       |              0.2660 |                   0.0928 |                927.8570 |
| F2    | ARP_Spoofing            |     43 | raw_b0.01      |              0.1377 |                   0.0273 |                273.1964 |
| F2    | ARP_Spoofing            |     43 | raw_b0.05      |              0.1949 |                   0.0715 |                714.5137 |
| F2    | ARP_Spoofing            |     43 | z_b0.01        |              0.1631 |                   0.0271 |                270.8023 |
| F2    | ARP_Spoofing            |     43 | z_b0.05        |              0.2458 |                   0.0699 |                699.0849 |
| F2    | ARP_Spoofing            |     43 | pc_b0.01       |              0.1556 |                   0.0227 |                226.9100 |
| F2    | ARP_Spoofing            |     43 | pc_b0.05       |              0.2209 |                   0.0698 |                698.2869 |
| G     | ARP_Spoofing            |     43 | raw_b0.01      |              0.0931 |                   0.0166 |                165.7268 |
| G     | ARP_Spoofing            |     43 | raw_b0.05      |              0.1012 |                   0.0626 |                625.9310 |
| G     | ARP_Spoofing            |     43 | z_b0.01        |              0.2678 |                   0.0165 |                164.6627 |
| G     | ARP_Spoofing            |     43 | z_b0.05        |              0.3227 |                   0.0621 |                620.6108 |
| G     | ARP_Spoofing            |     43 | pc_b0.01       |              0.1238 |                   0.0167 |                166.5248 |
| G     | ARP_Spoofing            |     43 | pc_b0.05       |              0.1388 |                   0.0625 |                625.1330 |
| N     | ARP_Spoofing            |     43 | raw_b0.01      |              0.1700 |                   0.0393 |                392.9027 |
| N     | ARP_Spoofing            |     43 | raw_b0.05      |              0.2244 |                   0.0755 |                754.6818 |
| N     | ARP_Spoofing            |     43 | z_b0.01        |              0.1648 |                   0.0391 |                391.0406 |
| N     | ARP_Spoofing            |     43 | z_b0.05        |              0.3071 |                   0.0743 |                742.7112 |
| N     | ARP_Spoofing            |     43 | pc_b0.01       |              0.2053 |                   0.0356 |                356.4588 |
| N     | ARP_Spoofing            |     43 | pc_b0.05       |              0.3141 |                   0.0746 |                745.9034 |
| P     | ARP_Spoofing            |     43 | raw_b0.01      |              0.4297 |                   0.0132 |                132.4750 |
| P     | ARP_Spoofing            |     43 | raw_b0.05      |              0.5263 |                   0.0446 |                445.8395 |
| P     | ARP_Spoofing            |     43 | z_b0.01        |              0.4344 |                   0.0132 |                131.9430 |
| P     | ARP_Spoofing            |     43 | z_b0.05        |              0.5645 |                   0.0446 |                446.1056 |
| P     | ARP_Spoofing            |     43 | pc_b0.01       |              0.4482 |                   0.0137 |                136.9972 |
| P     | ARP_Spoofing            |     43 | pc_b0.05       |              0.5402 |                   0.0450 |                449.8298 |
| base  | ARP_Spoofing            |     44 | raw_b0.01      |              0.2585 |                   0.0158 |                158.2784 |
| base  | ARP_Spoofing            |     44 | raw_b0.05      |              0.6304 |                   0.0733 |                733.1347 |
| base  | ARP_Spoofing            |     44 | z_b0.01        |              0.2128 |                   0.0156 |                155.6182 |
| base  | ARP_Spoofing            |     44 | z_b0.05        |              0.6050 |                   0.0681 |                680.7299 |
| base  | ARP_Spoofing            |     44 | pc_b0.01       |              0.3274 |                   0.0137 |                137.2632 |
| base  | ARP_Spoofing            |     44 | pc_b0.05       |              0.7727 |                   0.0692 |                691.9025 |
| F2    | ARP_Spoofing            |     44 | raw_b0.01      |              0.2666 |                   0.0172 |                172.1111 |
| F2    | ARP_Spoofing            |     44 | raw_b0.05      |              0.5911 |                   0.0597 |                596.6695 |
| F2    | ARP_Spoofing            |     44 | z_b0.01        |              0.1822 |                   0.0157 |                157.2143 |
| F2    | ARP_Spoofing            |     44 | z_b0.05        |              0.5217 |                   0.0580 |                580.4426 |
| F2    | ARP_Spoofing            |     44 | pc_b0.01       |              0.4286 |                   0.0173 |                172.9091 |
| F2    | ARP_Spoofing            |     44 | pc_b0.05       |              0.6472 |                   0.0615 |                615.0245 |
| G     | ARP_Spoofing            |     44 | raw_b0.01      |              0.2198 |                   0.0352 |                352.2026 |
| G     | ARP_Spoofing            |     44 | raw_b0.05      |              0.3707 |                   0.0928 |                928.1230 |
| G     | ARP_Spoofing            |     44 | z_b0.01        |              0.1486 |                   0.0315 |                315.2266 |
| G     | ARP_Spoofing            |     44 | z_b0.05        |              0.3216 |                   0.0986 |                985.8481 |
| G     | ARP_Spoofing            |     44 | pc_b0.01       |              0.2880 |                   0.0332 |                331.9855 |
| G     | ARP_Spoofing            |     44 | pc_b0.05       |              0.4523 |                   0.0923 |                922.8027 |
| N     | ARP_Spoofing            |     44 | raw_b0.01      |              0.4841 |                   0.0178 |                177.6974 |
| N     | ARP_Spoofing            |     44 | raw_b0.05      |              0.8155 |                   0.0628 |                628.0592 |
| N     | ARP_Spoofing            |     44 | z_b0.01        |              0.2603 |                   0.0160 |                159.8744 |
| N     | ARP_Spoofing            |     44 | z_b0.05        |              0.7195 |                   0.0624 |                623.5369 |
| N     | ARP_Spoofing            |     44 | pc_b0.01       |              0.5275 |                   0.0156 |                156.1502 |
| N     | ARP_Spoofing            |     44 | pc_b0.05       |              0.8340 |                   0.0622 |                621.6748 |
| P     | ARP_Spoofing            |     44 | raw_b0.01      |              0.1810 |                   0.0062 |                 61.7153 |
| P     | ARP_Spoofing            |     44 | raw_b0.05      |              0.3650 |                   0.0386 |                386.2524 |
| P     | ARP_Spoofing            |     44 | z_b0.01        |              0.1793 |                   0.0065 |                 65.4395 |
| P     | ARP_Spoofing            |     44 | z_b0.05        |              0.4320 |                   0.0389 |                389.4446 |
| P     | ARP_Spoofing            |     44 | pc_b0.01       |              0.2227 |                   0.0078 |                 77.6761 |
| P     | ARP_Spoofing            |     44 | pc_b0.05       |              0.4268 |                   0.0391 |                391.0406 |
| base  | ARP_Spoofing            |     45 | raw_b0.01      |              0.0480 |                   0.0041 |                 41.4982 |
| base  | ARP_Spoofing            |     45 | raw_b0.05      |              0.1654 |                   0.0355 |                355.1288 |
| base  | ARP_Spoofing            |     45 | z_b0.01        |              0.0376 |                   0.0039 |                 38.8381 |
| base  | ARP_Spoofing            |     45 | z_b0.05        |              0.1481 |                   0.0320 |                320.2809 |
| base  | ARP_Spoofing            |     45 | pc_b0.01       |              0.1521 |                   0.0069 |                 68.8976 |
| base  | ARP_Spoofing            |     45 | pc_b0.05       |              0.2759 |                   0.0350 |                349.8085 |
| F2    | ARP_Spoofing            |     45 | raw_b0.01      |              0.0723 |                   0.0147 |                147.1058 |
| F2    | ARP_Spoofing            |     45 | raw_b0.05      |              0.1781 |                   0.0647 |                647.2122 |
| F2    | ARP_Spoofing            |     45 | z_b0.01        |              0.0428 |                   0.0115 |                114.9181 |
| F2    | ARP_Spoofing            |     45 | z_b0.05        |              0.1764 |                   0.0638 |                638.1677 |
| F2    | ARP_Spoofing            |     45 | pc_b0.01       |              0.1741 |                   0.0207 |                206.6929 |
| F2    | ARP_Spoofing            |     45 | pc_b0.05       |              0.2788 |                   0.0694 |                693.7646 |
| G     | ARP_Spoofing            |     45 | raw_b0.01      |              0.2036 |                   0.0266 |                266.0140 |
| G     | ARP_Spoofing            |     45 | raw_b0.05      |              0.4928 |                   0.0995 |                994.8925 |
| G     | ARP_Spoofing            |     45 | z_b0.01        |              0.1764 |                   0.0280 |                280.1128 |
| G     | ARP_Spoofing            |     45 | z_b0.05        |              0.5223 |                   0.1001 |               1001.0109 |
| G     | ARP_Spoofing            |     45 | pc_b0.01       |              0.2499 |                   0.0261 |                260.9598 |
| G     | ARP_Spoofing            |     45 | pc_b0.05       |              0.6136 |                   0.0999 |                999.1488 |
| N     | ARP_Spoofing            |     45 | raw_b0.01      |              0.1400 |                   0.0113 |                113.0560 |
| N     | ARP_Spoofing            |     45 | raw_b0.05      |              0.2637 |                   0.0560 |                560.2256 |
| N     | ARP_Spoofing            |     45 | z_b0.01        |              0.1128 |                   0.0121 |                121.0364 |
| N     | ARP_Spoofing            |     45 | z_b0.05        |              0.2527 |                   0.0559 |                559.4275 |
| N     | ARP_Spoofing            |     45 | pc_b0.01       |              0.1938 |                   0.0108 |                107.7357 |
| N     | ARP_Spoofing            |     45 | pc_b0.05       |              0.3320 |                   0.0566 |                566.3439 |
| P     | ARP_Spoofing            |     45 | raw_b0.01      |              0.5049 |                   0.0200 |                199.7765 |
| P     | ARP_Spoofing            |     45 | raw_b0.05      |              0.6657 |                   0.0830 |                830.4959 |
| P     | ARP_Spoofing            |     45 | z_b0.01        |              0.4257 |                   0.0229 |                228.5061 |
| P     | ARP_Spoofing            |     45 | z_b0.05        |              0.5859 |                   0.0828 |                827.8357 |
| P     | ARP_Spoofing            |     45 | pc_b0.01       |              0.5512 |                   0.0200 |                200.0426 |
| P     | ARP_Spoofing            |     45 | pc_b0.05       |              0.7293 |                   0.0830 |                829.9638 |
| base  | ARP_Spoofing            |     46 | raw_b0.01      |              0.5656 |                   0.0225 |                224.5159 |
| base  | ARP_Spoofing            |     46 | raw_b0.05      |              0.7079 |                   0.0814 |                814.0030 |
| base  | ARP_Spoofing            |     46 | z_b0.01        |              0.5795 |                   0.0200 |                200.0426 |
| base  | ARP_Spoofing            |     46 | z_b0.05        |              0.7513 |                   0.0813 |                812.9389 |
| base  | ARP_Spoofing            |     46 | pc_b0.01       |              0.6403 |                   0.0196 |                196.3184 |
| base  | ARP_Spoofing            |     46 | pc_b0.05       |              0.7756 |                   0.0795 |                794.8500 |
| F2    | ARP_Spoofing            |     46 | raw_b0.01      |              0.2475 |                   0.0090 |                 90.1788 |
| F2    | ARP_Spoofing            |     46 | raw_b0.05      |              0.4471 |                   0.0353 |                353.2667 |
| F2    | ARP_Spoofing            |     46 | z_b0.01        |              0.2030 |                   0.0082 |                 81.9323 |
| F2    | ARP_Spoofing            |     46 | z_b0.05        |              0.5078 |                   0.0353 |                353.2667 |
| F2    | ARP_Spoofing            |     46 | pc_b0.01       |              0.2880 |                   0.0092 |                 92.3069 |
| F2    | ARP_Spoofing            |     46 | pc_b0.05       |              0.4876 |                   0.0354 |                354.3307 |
| G     | ARP_Spoofing            |     46 | raw_b0.01      |              0.0515 |                   0.0114 |                114.1200 |
| G     | ARP_Spoofing            |     46 | raw_b0.05      |              0.1984 |                   0.0774 |                773.8349 |
| G     | ARP_Spoofing            |     46 | z_b0.01        |              0.0573 |                   0.0105 |                104.8095 |
| G     | ARP_Spoofing            |     46 | z_b0.05        |              0.2724 |                   0.0748 |                748.2975 |
| G     | ARP_Spoofing            |     46 | pc_b0.01       |              0.1365 |                   0.0112 |                111.7259 |
| G     | ARP_Spoofing            |     46 | pc_b0.05       |              0.3042 |                   0.0761 |                761.3322 |
| N     | ARP_Spoofing            |     46 | raw_b0.01      |              0.4477 |                   0.0317 |                316.8227 |
| N     | ARP_Spoofing            |     46 | raw_b0.05      |              0.5714 |                   0.1094 |               1093.5837 |
| N     | ARP_Spoofing            |     46 | z_b0.01        |              0.5252 |                   0.0318 |                318.1528 |
| N     | ARP_Spoofing            |     46 | z_b0.05        |              0.6576 |                   0.1095 |               1095.4458 |
| N     | ARP_Spoofing            |     46 | pc_b0.01       |              0.4980 |                   0.0318 |                317.6208 |
| N     | ARP_Spoofing            |     46 | pc_b0.05       |              0.6148 |                   0.1080 |               1080.0170 |
| P     | ARP_Spoofing            |     46 | raw_b0.01      |              0.2938 |                   0.0057 |                 56.6610 |
| P     | ARP_Spoofing            |     46 | raw_b0.05      |              0.4205 |                   0.0425 |                424.8244 |
| P     | ARP_Spoofing            |     46 | z_b0.01        |              0.2180 |                   0.0059 |                 59.3211 |
| P     | ARP_Spoofing            |     46 | z_b0.05        |              0.4008 |                   0.0424 |                424.0264 |
| P     | ARP_Spoofing            |     46 | pc_b0.01       |              0.3626 |                   0.0060 |                 59.5871 |
| P     | ARP_Spoofing            |     46 | pc_b0.05       |              0.4800 |                   0.0423 |                423.2283 |
| base  | MQTT-DDoS-Publish_Flood |     42 | raw_b0.01      |              0.0149 |                   0.0436 |                435.7310 |
| base  | MQTT-DDoS-Publish_Flood |     42 | raw_b0.05      |              0.0174 |                   0.1189 |               1188.5508 |
| base  | MQTT-DDoS-Publish_Flood |     42 | z_b0.01        |              0.0636 |                   0.0316 |                316.2907 |
| base  | MQTT-DDoS-Publish_Flood |     42 | z_b0.05        |              0.1319 |                   0.0879 |                878.6444 |
| base  | MQTT-DDoS-Publish_Flood |     42 | pc_b0.01       |              0.0167 |                   0.1141 |               1141.2003 |
| base  | MQTT-DDoS-Publish_Flood |     42 | pc_b0.05       |              0.0209 |                   0.1557 |               1556.7142 |
| F2    | MQTT-DDoS-Publish_Flood |     42 | raw_b0.01      |              0.0354 |                   0.0290 |                289.9553 |
| F2    | MQTT-DDoS-Publish_Flood |     42 | raw_b0.05      |              0.0380 |                   0.0789 |                788.9977 |
| F2    | MQTT-DDoS-Publish_Flood |     42 | z_b0.01        |              0.1509 |                   0.0255 |                254.8415 |
| F2    | MQTT-DDoS-Publish_Flood |     42 | z_b0.05        |              0.1949 |                   0.0809 |                808.6827 |
| F2    | MQTT-DDoS-Publish_Flood |     42 | pc_b0.01       |              0.0381 |                   0.0593 |                592.9453 |
| F2    | MQTT-DDoS-Publish_Flood |     42 | pc_b0.05       |              0.0425 |                   0.1319 |               1319.4297 |
| G     | MQTT-DDoS-Publish_Flood |     42 | raw_b0.01      |              0.0014 |                   0.0194 |                194.4563 |
| G     | MQTT-DDoS-Publish_Flood |     42 | raw_b0.05      |              0.0015 |                   0.0595 |                594.5414 |
| G     | MQTT-DDoS-Publish_Flood |     42 | z_b0.01        |              0.1375 |                   0.0187 |                186.7419 |
| G     | MQTT-DDoS-Publish_Flood |     42 | z_b0.05        |              0.2139 |                   0.0614 |                613.9604 |
| G     | MQTT-DDoS-Publish_Flood |     42 | pc_b0.01       |              0.0020 |                   0.0448 |                448.2337 |
| G     | MQTT-DDoS-Publish_Flood |     42 | pc_b0.05       |              0.0027 |                   0.1424 |               1423.9732 |
| N     | MQTT-DDoS-Publish_Flood |     42 | raw_b0.01      |              0.0082 |                   0.0454 |                454.3520 |
| N     | MQTT-DDoS-Publish_Flood |     42 | raw_b0.05      |              0.0089 |                   0.0880 |                880.2405 |
| N     | MQTT-DDoS-Publish_Flood |     42 | z_b0.01        |              0.0365 |                   0.0293 |                293.1475 |
| N     | MQTT-DDoS-Publish_Flood |     42 | z_b0.05        |              0.0950 |                   0.0816 |                816.1311 |
| N     | MQTT-DDoS-Publish_Flood |     42 | pc_b0.01       |              0.0089 |                   0.0834 |                834.2200 |
| N     | MQTT-DDoS-Publish_Flood |     42 | pc_b0.05       |              0.0115 |                   0.1450 |               1449.7765 |
| P     | MQTT-DDoS-Publish_Flood |     42 | raw_b0.01      |              0.0030 |                   0.0322 |                321.6110 |
| P     | MQTT-DDoS-Publish_Flood |     42 | raw_b0.05      |              0.0032 |                   0.0676 |                675.9417 |
| P     | MQTT-DDoS-Publish_Flood |     42 | z_b0.01        |              0.1030 |                   0.0251 |                250.8512 |
| P     | MQTT-DDoS-Publish_Flood |     42 | z_b0.05        |              0.1841 |                   0.0603 |                602.5218 |
| P     | MQTT-DDoS-Publish_Flood |     42 | pc_b0.01       |              0.0032 |                   0.0391 |                390.5086 |
| P     | MQTT-DDoS-Publish_Flood |     42 | pc_b0.05       |              0.0032 |                   0.1314 |               1314.1094 |
| base  | MQTT-DDoS-Publish_Flood |     43 | raw_b0.01      |              0.0017 |                   0.0109 |                108.5337 |
| base  | MQTT-DDoS-Publish_Flood |     43 | raw_b0.05      |              0.0026 |                   0.0432 |                432.0068 |
| base  | MQTT-DDoS-Publish_Flood |     43 | z_b0.01        |              0.1887 |                   0.0097 |                 97.0951 |
| base  | MQTT-DDoS-Publish_Flood |     43 | z_b0.05        |              0.2271 |                   0.0413 |                412.8538 |
| base  | MQTT-DDoS-Publish_Flood |     43 | pc_b0.01       |              0.0027 |                   0.0083 |                 82.9964 |
| base  | MQTT-DDoS-Publish_Flood |     43 | pc_b0.05       |              0.0035 |                   0.0668 |                667.6953 |
| F2    | MQTT-DDoS-Publish_Flood |     43 | raw_b0.01      |              0.0083 |                   0.0061 |                 61.1832 |
| F2    | MQTT-DDoS-Publish_Flood |     43 | raw_b0.05      |              0.0092 |                   0.0350 |                350.0745 |
| F2    | MQTT-DDoS-Publish_Flood |     43 | z_b0.01        |              0.1205 |                   0.0058 |                 58.2571 |
| F2    | MQTT-DDoS-Publish_Flood |     43 | z_b0.05        |              0.1855 |                   0.0319 |                319.4829 |
| F2    | MQTT-DDoS-Publish_Flood |     43 | pc_b0.01       |              0.0086 |                   0.0081 |                 81.1343 |
| F2    | MQTT-DDoS-Publish_Flood |     43 | pc_b0.05       |              0.0104 |                   0.0508 |                507.8208 |
| G     | MQTT-DDoS-Publish_Flood |     43 | raw_b0.01      |              0.0001 |                   0.0120 |                119.9723 |
| G     | MQTT-DDoS-Publish_Flood |     43 | raw_b0.05      |              0.0001 |                   0.0712 |                712.3856 |
| G     | MQTT-DDoS-Publish_Flood |     43 | z_b0.01        |              0.0777 |                   0.0077 |                 76.6120 |
| G     | MQTT-DDoS-Publish_Flood |     43 | z_b0.05        |              0.1281 |                   0.0378 |                378.0060 |
| G     | MQTT-DDoS-Publish_Flood |     43 | pc_b0.01       |              0.0001 |                   0.0305 |                304.8521 |
| G     | MQTT-DDoS-Publish_Flood |     43 | pc_b0.05       |              0.0001 |                   0.0726 |                725.6863 |
| N     | MQTT-DDoS-Publish_Flood |     43 | raw_b0.01      |              0.0005 |                   0.0084 |                 84.0604 |
| N     | MQTT-DDoS-Publish_Flood |     43 | raw_b0.05      |              0.0006 |                   0.0547 |                547.1909 |
| N     | MQTT-DDoS-Publish_Flood |     43 | z_b0.01        |              0.0023 |                   0.0095 |                 95.2330 |
| N     | MQTT-DDoS-Publish_Flood |     43 | z_b0.05        |              0.0089 |                   0.0490 |                489.9979 |
| N     | MQTT-DDoS-Publish_Flood |     43 | pc_b0.01       |              0.0006 |                   0.0090 |                 90.4448 |
| N     | MQTT-DDoS-Publish_Flood |     43 | pc_b0.05       |              0.0012 |                   0.0673 |                673.0155 |
| P     | MQTT-DDoS-Publish_Flood |     43 | raw_b0.01      |              0.0000 |                   0.0214 |                213.8753 |
| P     | MQTT-DDoS-Publish_Flood |     43 | raw_b0.05      |              0.0000 |                   0.0835 |                835.0181 |
| P     | MQTT-DDoS-Publish_Flood |     43 | z_b0.01        |              0.0439 |                   0.0109 |                108.5337 |
| P     | MQTT-DDoS-Publish_Flood |     43 | z_b0.05        |              0.1165 |                   0.0612 |                611.8323 |
| P     | MQTT-DDoS-Publish_Flood |     43 | pc_b0.01       |              0.0000 |                   0.0246 |                245.5310 |
| P     | MQTT-DDoS-Publish_Flood |     43 | pc_b0.05       |              0.0000 |                   0.0819 |                818.5252 |
| base  | MQTT-DDoS-Publish_Flood |     44 | raw_b0.01      |              0.0030 |                   0.0111 |                110.9279 |
| base  | MQTT-DDoS-Publish_Flood |     44 | raw_b0.05      |              0.0032 |                   0.0574 |                574.3243 |
| base  | MQTT-DDoS-Publish_Flood |     44 | z_b0.01        |              0.0171 |                   0.0127 |                126.8887 |
| base  | MQTT-DDoS-Publish_Flood |     44 | z_b0.05        |              0.0677 |                   0.0562 |                562.0877 |
| base  | MQTT-DDoS-Publish_Flood |     44 | pc_b0.01       |              0.0037 |                   0.0159 |                159.0764 |
| base  | MQTT-DDoS-Publish_Flood |     44 | pc_b0.05       |              0.0046 |                   0.0817 |                816.9291 |
| F2    | MQTT-DDoS-Publish_Flood |     44 | raw_b0.01      |              0.0212 |                   0.0093 |                 93.1049 |
| F2    | MQTT-DDoS-Publish_Flood |     44 | raw_b0.05      |              0.0218 |                   0.0455 |                455.1500 |
| F2    | MQTT-DDoS-Publish_Flood |     44 | z_b0.01        |              0.1574 |                   0.0121 |                121.0364 |
| F2    | MQTT-DDoS-Publish_Flood |     44 | z_b0.05        |              0.2138 |                   0.0528 |                527.7719 |
| F2    | MQTT-DDoS-Publish_Flood |     44 | pc_b0.01       |              0.0234 |                   0.0099 |                 99.2232 |
| F2    | MQTT-DDoS-Publish_Flood |     44 | pc_b0.05       |              0.0239 |                   0.0458 |                457.5442 |
| G     | MQTT-DDoS-Publish_Flood |     44 | raw_b0.01      |              0.0000 |                   0.0128 |                128.2188 |
| G     | MQTT-DDoS-Publish_Flood |     44 | raw_b0.05      |              0.0000 |                   0.0388 |                388.1145 |
| G     | MQTT-DDoS-Publish_Flood |     44 | z_b0.01        |              0.2295 |                   0.0130 |                130.3469 |
| G     | MQTT-DDoS-Publish_Flood |     44 | z_b0.05        |              0.2989 |                   0.0400 |                400.0851 |
| G     | MQTT-DDoS-Publish_Flood |     44 | pc_b0.01       |              0.0000 |                   0.0135 |                135.1351 |
| G     | MQTT-DDoS-Publish_Flood |     44 | pc_b0.05       |              0.0000 |                   0.0405 |                404.8734 |
| N     | MQTT-DDoS-Publish_Flood |     44 | raw_b0.01      |              0.0020 |                   0.0120 |                119.9723 |
| N     | MQTT-DDoS-Publish_Flood |     44 | raw_b0.05      |              0.0021 |                   0.0775 |                775.4309 |
| N     | MQTT-DDoS-Publish_Flood |     44 | z_b0.01        |              0.0082 |                   0.0104 |                103.7455 |
| N     | MQTT-DDoS-Publish_Flood |     44 | z_b0.05        |              0.1117 |                   0.0742 |                741.6472 |
| N     | MQTT-DDoS-Publish_Flood |     44 | pc_b0.01       |              0.0023 |                   0.0299 |                298.9998 |
| N     | MQTT-DDoS-Publish_Flood |     44 | pc_b0.05       |              0.0025 |                   0.0854 |                853.9051 |
| P     | MQTT-DDoS-Publish_Flood |     44 | raw_b0.01      |              0.0000 |                   0.0212 |                211.7472 |
| P     | MQTT-DDoS-Publish_Flood |     44 | raw_b0.05      |              0.0000 |                   0.0827 |                827.0377 |
| P     | MQTT-DDoS-Publish_Flood |     44 | z_b0.01        |              0.2050 |                   0.0205 |                205.0968 |
| P     | MQTT-DDoS-Publish_Flood |     44 | z_b0.05        |              0.2709 |                   0.0823 |                823.0475 |
| P     | MQTT-DDoS-Publish_Flood |     44 | pc_b0.01       |              0.0000 |                   0.0181 |                180.6235 |
| P     | MQTT-DDoS-Publish_Flood |     44 | pc_b0.05       |              0.0000 |                   0.0873 |                873.0581 |
| base  | MQTT-DDoS-Publish_Flood |     45 | raw_b0.01      |              0.0256 |                   0.0167 |                166.5248 |
| base  | MQTT-DDoS-Publish_Flood |     45 | raw_b0.05      |              0.0375 |                   0.0819 |                819.0572 |
| base  | MQTT-DDoS-Publish_Flood |     45 | z_b0.01        |              0.0767 |                   0.0174 |                173.7072 |
| base  | MQTT-DDoS-Publish_Flood |     45 | z_b0.05        |              0.1721 |                   0.0872 |                871.9940 |
| base  | MQTT-DDoS-Publish_Flood |     45 | pc_b0.01       |              0.0039 |                   0.0060 |                 59.8532 |
| base  | MQTT-DDoS-Publish_Flood |     45 | pc_b0.05       |              0.0205 |                   0.0708 |                708.3954 |
| F2    | MQTT-DDoS-Publish_Flood |     45 | raw_b0.01      |              0.0226 |                   0.0168 |                168.1209 |
| F2    | MQTT-DDoS-Publish_Flood |     45 | raw_b0.05      |              0.0281 |                   0.0724 |                723.8242 |
| F2    | MQTT-DDoS-Publish_Flood |     45 | z_b0.01        |              0.1418 |                   0.0148 |                147.9038 |
| F2    | MQTT-DDoS-Publish_Flood |     45 | z_b0.05        |              0.2226 |                   0.0705 |                705.4692 |
| F2    | MQTT-DDoS-Publish_Flood |     45 | pc_b0.01       |              0.0164 |                   0.0139 |                138.8593 |
| F2    | MQTT-DDoS-Publish_Flood |     45 | pc_b0.05       |              0.0261 |                   0.0687 |                687.3803 |
| G     | MQTT-DDoS-Publish_Flood |     45 | raw_b0.01      |              0.0007 |                   0.0095 |                 94.9670 |
| G     | MQTT-DDoS-Publish_Flood |     45 | raw_b0.05      |              0.0008 |                   0.0261 |                260.9598 |
| G     | MQTT-DDoS-Publish_Flood |     45 | z_b0.01        |              0.0681 |                   0.0077 |                 77.4101 |
| G     | MQTT-DDoS-Publish_Flood |     45 | z_b0.05        |              0.0838 |                   0.0238 |                238.0826 |
| G     | MQTT-DDoS-Publish_Flood |     45 | pc_b0.01       |              0.0008 |                   0.0091 |                 90.7108 |
| G     | MQTT-DDoS-Publish_Flood |     45 | pc_b0.05       |              0.0008 |                   0.0275 |                274.7925 |
| N     | MQTT-DDoS-Publish_Flood |     45 | raw_b0.01      |              0.0270 |                   0.0081 |                 80.8683 |
| N     | MQTT-DDoS-Publish_Flood |     45 | raw_b0.05      |              0.0386 |                   0.0598 |                597.9996 |
| N     | MQTT-DDoS-Publish_Flood |     45 | z_b0.01        |              0.1237 |                   0.0154 |                153.7561 |
| N     | MQTT-DDoS-Publish_Flood |     45 | z_b0.05        |              0.2240 |                   0.0655 |                655.4586 |
| N     | MQTT-DDoS-Publish_Flood |     45 | pc_b0.01       |              0.0123 |                   0.0064 |                 63.5774 |
| N     | MQTT-DDoS-Publish_Flood |     45 | pc_b0.05       |              0.0312 |                   0.0576 |                576.4524 |
| P     | MQTT-DDoS-Publish_Flood |     45 | raw_b0.01      |              0.0008 |                   0.0131 |                131.4109 |
| P     | MQTT-DDoS-Publish_Flood |     45 | raw_b0.05      |              0.0015 |                   0.0664 |                664.2371 |
| P     | MQTT-DDoS-Publish_Flood |     45 | z_b0.01        |              0.0557 |                   0.0124 |                124.4946 |
| P     | MQTT-DDoS-Publish_Flood |     45 | z_b0.05        |              0.1217 |                   0.0667 |                667.1632 |
| P     | MQTT-DDoS-Publish_Flood |     45 | pc_b0.01       |              0.0012 |                   0.0156 |                156.4163 |
| P     | MQTT-DDoS-Publish_Flood |     45 | pc_b0.05       |              0.0023 |                   0.0611 |                611.3003 |
| base  | MQTT-DDoS-Publish_Flood |     46 | raw_b0.01      |              0.0163 |                   0.0400 |                399.8191 |
| base  | MQTT-DDoS-Publish_Flood |     46 | raw_b0.05      |              0.0181 |                   0.0927 |                927.0589 |
| base  | MQTT-DDoS-Publish_Flood |     46 | z_b0.01        |              0.0232 |                   0.0329 |                328.7934 |
| base  | MQTT-DDoS-Publish_Flood |     46 | z_b0.05        |              0.0368 |                   0.0848 |                848.0528 |
| base  | MQTT-DDoS-Publish_Flood |     46 | pc_b0.01       |              0.0194 |                   0.0430 |                430.1447 |
| base  | MQTT-DDoS-Publish_Flood |     46 | pc_b0.05       |              0.0211 |                   0.0895 |                894.8712 |
| F2    | MQTT-DDoS-Publish_Flood |     46 | raw_b0.01      |              0.0376 |                   0.0374 |                374.0157 |
| F2    | MQTT-DDoS-Publish_Flood |     46 | raw_b0.05      |              0.0394 |                   0.1017 |               1016.7057 |
| F2    | MQTT-DDoS-Publish_Flood |     46 | z_b0.01        |              0.0989 |                   0.0339 |                339.4339 |
| F2    | MQTT-DDoS-Publish_Flood |     46 | z_b0.05        |              0.1393 |                   0.0941 |                940.6257 |
| F2    | MQTT-DDoS-Publish_Flood |     46 | pc_b0.01       |              0.0407 |                   0.0447 |                446.6376 |
| F2    | MQTT-DDoS-Publish_Flood |     46 | pc_b0.05       |              0.0433 |                   0.0923 |                922.5367 |
| G     | MQTT-DDoS-Publish_Flood |     46 | raw_b0.01      |              0.0030 |                   0.0186 |                185.6778 |
| G     | MQTT-DDoS-Publish_Flood |     46 | raw_b0.05      |              0.0031 |                   0.0670 |                669.5574 |
| G     | MQTT-DDoS-Publish_Flood |     46 | z_b0.01        |              0.1903 |                   0.0300 |                299.7978 |
| G     | MQTT-DDoS-Publish_Flood |     46 | z_b0.05        |              0.2788 |                   0.0657 |                657.3207 |
| G     | MQTT-DDoS-Publish_Flood |     46 | pc_b0.01       |              0.0032 |                   0.0165 |                164.6627 |
| G     | MQTT-DDoS-Publish_Flood |     46 | pc_b0.05       |              0.0037 |                   0.0761 |                760.8002 |
| N     | MQTT-DDoS-Publish_Flood |     46 | raw_b0.01      |              0.0192 |                   0.0521 |                520.5895 |
| N     | MQTT-DDoS-Publish_Flood |     46 | raw_b0.05      |              0.0211 |                   0.0995 |                994.8925 |
| N     | MQTT-DDoS-Publish_Flood |     46 | z_b0.01        |              0.0245 |                   0.0371 |                370.8236 |
| N     | MQTT-DDoS-Publish_Flood |     46 | z_b0.05        |              0.0569 |                   0.0968 |                968.0251 |
| N     | MQTT-DDoS-Publish_Flood |     46 | pc_b0.01       |              0.0213 |                   0.0478 |                478.2933 |
| N     | MQTT-DDoS-Publish_Flood |     46 | pc_b0.05       |              0.0254 |                   0.1028 |               1027.6123 |
| P     | MQTT-DDoS-Publish_Flood |     46 | raw_b0.01      |              0.0048 |                   0.0148 |                148.4358 |
| P     | MQTT-DDoS-Publish_Flood |     46 | raw_b0.05      |              0.0063 |                   0.0906 |                905.5118 |
| P     | MQTT-DDoS-Publish_Flood |     46 | z_b0.01        |              0.0131 |                   0.0129 |                128.7508 |
| P     | MQTT-DDoS-Publish_Flood |     46 | z_b0.05        |              0.0467 |                   0.0591 |                590.8172 |
| P     | MQTT-DDoS-Publish_Flood |     46 | pc_b0.01       |              0.0045 |                   0.0152 |                151.6280 |
| P     | MQTT-DDoS-Publish_Flood |     46 | pc_b0.05       |              0.0070 |                   0.0895 |                894.6052 |
| base  | MQTT-Malformed_Data     |     42 | raw_b0.01      |              0.1900 |                   0.0065 |                 64.6414 |
| base  | MQTT-Malformed_Data     |     42 | raw_b0.05      |              0.4527 |                   0.0463 |                463.3965 |
| base  | MQTT-Malformed_Data     |     42 | z_b0.01        |              0.0727 |                   0.0069 |                 69.4297 |
| base  | MQTT-Malformed_Data     |     42 | z_b0.05        |              0.3170 |                   0.0443 |                443.1794 |
| base  | MQTT-Malformed_Data     |     42 | pc_b0.01       |              0.3412 |                   0.0137 |                136.7312 |
| base  | MQTT-Malformed_Data     |     42 | pc_b0.05       |              0.5976 |                   0.0719 |                718.5039 |
| F2    | MQTT-Malformed_Data     |     42 | raw_b0.01      |              0.1224 |                   0.0122 |                121.5684 |
| F2    | MQTT-Malformed_Data     |     42 | raw_b0.05      |              0.3118 |                   0.0653 |                653.3305 |
| F2    | MQTT-Malformed_Data     |     42 | z_b0.01        |              0.0693 |                   0.0155 |                155.3522 |
| F2    | MQTT-Malformed_Data     |     42 | z_b0.05        |              0.2321 |                   0.0537 |                537.0824 |
| F2    | MQTT-Malformed_Data     |     42 | pc_b0.01       |              0.1582 |                   0.0170 |                169.9830 |
| F2    | MQTT-Malformed_Data     |     42 | pc_b0.05       |              0.5029 |                   0.0763 |                762.9283 |
| G     | MQTT-Malformed_Data     |     42 | raw_b0.01      |              0.4313 |                   0.0202 |                202.4367 |
| G     | MQTT-Malformed_Data     |     42 | raw_b0.05      |              0.6293 |                   0.1082 |               1082.1451 |
| G     | MQTT-Malformed_Data     |     42 | z_b0.01        |              0.2916 |                   0.0244 |                244.4669 |
| G     | MQTT-Malformed_Data     |     42 | z_b0.05        |              0.5473 |                   0.0912 |                911.6301 |
| G     | MQTT-Malformed_Data     |     42 | pc_b0.01       |              0.4088 |                   0.0236 |                236.2205 |
| G     | MQTT-Malformed_Data     |     42 | pc_b0.05       |              0.7177 |                   0.0998 |                997.8187 |
| N     | MQTT-Malformed_Data     |     42 | raw_b0.01      |              0.2263 |                   0.0105 |                104.5435 |
| N     | MQTT-Malformed_Data     |     42 | raw_b0.05      |              0.4388 |                   0.0797 |                796.9781 |
| N     | MQTT-Malformed_Data     |     42 | z_b0.01        |              0.0785 |                   0.0107 |                107.4697 |
| N     | MQTT-Malformed_Data     |     42 | z_b0.05        |              0.3505 |                   0.0764 |                763.9923 |
| N     | MQTT-Malformed_Data     |     42 | pc_b0.01       |              0.3158 |                   0.0230 |                230.3682 |
| N     | MQTT-Malformed_Data     |     42 | pc_b0.05       |              0.5808 |                   0.0836 |                835.5501 |
| P     | MQTT-Malformed_Data     |     42 | raw_b0.01      |              0.3851 |                   0.0256 |                255.9055 |
| P     | MQTT-Malformed_Data     |     42 | raw_b0.05      |              0.6975 |                   0.0799 |                798.5742 |
| P     | MQTT-Malformed_Data     |     42 | z_b0.01        |              0.1871 |                   0.0207 |                206.9589 |
| P     | MQTT-Malformed_Data     |     42 | z_b0.05        |              0.5167 |                   0.0721 |                721.4301 |
| P     | MQTT-Malformed_Data     |     42 | pc_b0.01       |              0.3747 |                   0.0192 |                192.0621 |
| P     | MQTT-Malformed_Data     |     42 | pc_b0.05       |              0.7217 |                   0.0766 |                766.3865 |
| base  | MQTT-Malformed_Data     |     43 | raw_b0.01      |              0.1836 |                   0.0109 |                109.0658 |
| base  | MQTT-Malformed_Data     |     43 | raw_b0.05      |              0.4654 |                   0.0549 |                549.3190 |
| base  | MQTT-Malformed_Data     |     43 | z_b0.01        |              0.1305 |                   0.0088 |                 87.7846 |
| base  | MQTT-Malformed_Data     |     43 | z_b0.05        |              0.3689 |                   0.0536 |                536.0183 |
| base  | MQTT-Malformed_Data     |     43 | pc_b0.01       |              0.2038 |                   0.0116 |                115.9821 |
| base  | MQTT-Malformed_Data     |     43 | pc_b0.05       |              0.6155 |                   0.0822 |                821.7174 |
| F2    | MQTT-Malformed_Data     |     43 | raw_b0.01      |              0.1871 |                   0.0260 |                259.6297 |
| F2    | MQTT-Malformed_Data     |     43 | raw_b0.05      |              0.4353 |                   0.0949 |                948.6061 |
| F2    | MQTT-Malformed_Data     |     43 | z_b0.01        |              0.1449 |                   0.0265 |                265.4820 |
| F2    | MQTT-Malformed_Data     |     43 | z_b0.05        |              0.3678 |                   0.0838 |                837.6782 |
| F2    | MQTT-Malformed_Data     |     43 | pc_b0.01       |              0.1605 |                   0.0128 |                128.4848 |
| F2    | MQTT-Malformed_Data     |     43 | pc_b0.05       |              0.5497 |                   0.1039 |               1039.3169 |
| G     | MQTT-Malformed_Data     |     43 | raw_b0.01      |              0.2627 |                   0.0352 |                352.2026 |
| G     | MQTT-Malformed_Data     |     43 | raw_b0.05      |              0.4492 |                   0.0896 |                895.6693 |
| G     | MQTT-Malformed_Data     |     43 | z_b0.01        |              0.2234 |                   0.0286 |                285.9651 |
| G     | MQTT-Malformed_Data     |     43 | z_b0.05        |              0.3724 |                   0.0774 |                774.3669 |
| G     | MQTT-Malformed_Data     |     43 | pc_b0.01       |              0.2737 |                   0.0283 |                283.3050 |
| G     | MQTT-Malformed_Data     |     43 | pc_b0.05       |              0.5491 |                   0.0853 |                853.3731 |
| N     | MQTT-Malformed_Data     |     43 | raw_b0.01      |              0.2061 |                   0.0173 |                173.1751 |
| N     | MQTT-Malformed_Data     |     43 | raw_b0.05      |              0.4509 |                   0.0851 |                851.2449 |
| N     | MQTT-Malformed_Data     |     43 | z_b0.01        |              0.1657 |                   0.0195 |                194.7223 |
| N     | MQTT-Malformed_Data     |     43 | z_b0.05        |              0.3816 |                   0.0788 |                787.9336 |
| N     | MQTT-Malformed_Data     |     43 | pc_b0.01       |              0.2084 |                   0.0155 |                154.5542 |
| N     | MQTT-Malformed_Data     |     43 | pc_b0.05       |              0.5398 |                   0.1016 |               1016.1737 |
| P     | MQTT-Malformed_Data     |     43 | raw_b0.01      |              0.1045 |                   0.0283 |                282.7729 |
| P     | MQTT-Malformed_Data     |     43 | raw_b0.05      |              0.4740 |                   0.0937 |                936.9015 |
| P     | MQTT-Malformed_Data     |     43 | z_b0.01        |              0.0808 |                   0.0218 |                218.1315 |
| P     | MQTT-Malformed_Data     |     43 | z_b0.05        |              0.3539 |                   0.0838 |                837.6782 |
| P     | MQTT-Malformed_Data     |     43 | pc_b0.01       |              0.1645 |                   0.0358 |                358.3209 |
| P     | MQTT-Malformed_Data     |     43 | pc_b0.05       |              0.5231 |                   0.0916 |                916.4184 |
| base  | MQTT-Malformed_Data     |     44 | raw_b0.01      |              0.0837 |                   0.0279 |                278.5167 |
| base  | MQTT-Malformed_Data     |     44 | raw_b0.05      |              0.3147 |                   0.1089 |               1088.7955 |
| base  | MQTT-Malformed_Data     |     44 | z_b0.01        |              0.0878 |                   0.0250 |                249.7872 |
| base  | MQTT-Malformed_Data     |     44 | z_b0.05        |              0.2633 |                   0.0874 |                874.3882 |
| base  | MQTT-Malformed_Data     |     44 | pc_b0.01       |              0.1565 |                   0.0464 |                463.9285 |
| base  | MQTT-Malformed_Data     |     44 | pc_b0.05       |              0.4232 |                   0.1129 |               1128.6976 |
| F2    | MQTT-Malformed_Data     |     44 | raw_b0.01      |              0.0837 |                   0.0120 |                119.7063 |
| F2    | MQTT-Malformed_Data     |     44 | raw_b0.05      |              0.2298 |                   0.0528 |                528.0379 |
| F2    | MQTT-Malformed_Data     |     44 | z_b0.01        |              0.0987 |                   0.0096 |                 96.0311 |
| F2    | MQTT-Malformed_Data     |     44 | z_b0.05        |              0.2483 |                   0.0470 |                470.3128 |
| F2    | MQTT-Malformed_Data     |     44 | pc_b0.01       |              0.0855 |                   0.0187 |                187.2739 |
| F2    | MQTT-Malformed_Data     |     44 | pc_b0.05       |              0.3147 |                   0.0553 |                553.3092 |
| G     | MQTT-Malformed_Data     |     44 | raw_b0.01      |              0.2673 |                   0.0547 |                546.6589 |
| G     | MQTT-Malformed_Data     |     44 | raw_b0.05      |              0.4532 |                   0.1017 |               1016.9717 |
| G     | MQTT-Malformed_Data     |     44 | z_b0.01        |              0.1674 |                   0.0543 |                542.6687 |
| G     | MQTT-Malformed_Data     |     44 | z_b0.05        |              0.3337 |                   0.1042 |               1041.7110 |
| G     | MQTT-Malformed_Data     |     44 | pc_b0.01       |              0.3210 |                   0.0429 |                429.3467 |
| G     | MQTT-Malformed_Data     |     44 | pc_b0.05       |              0.4856 |                   0.0919 |                918.5465 |
| N     | MQTT-Malformed_Data     |     44 | raw_b0.01      |              0.1565 |                   0.0422 |                421.8983 |
| N     | MQTT-Malformed_Data     |     44 | raw_b0.05      |              0.3337 |                   0.1041 |               1041.1790 |
| N     | MQTT-Malformed_Data     |     44 | z_b0.01        |              0.1189 |                   0.0348 |                347.9464 |
| N     | MQTT-Malformed_Data     |     44 | z_b0.05        |              0.2818 |                   0.1000 |               1000.2128 |
| N     | MQTT-Malformed_Data     |     44 | pc_b0.01       |              0.2113 |                   0.0466 |                466.3226 |
| N     | MQTT-Malformed_Data     |     44 | pc_b0.05       |              0.4099 |                   0.1035 |               1035.0607 |
| P     | MQTT-Malformed_Data     |     44 | raw_b0.01      |              0.2171 |                   0.0280 |                279.5808 |
| P     | MQTT-Malformed_Data     |     44 | raw_b0.05      |              0.4700 |                   0.0725 |                724.8883 |
| P     | MQTT-Malformed_Data     |     44 | z_b0.01        |              0.2067 |                   0.0241 |                241.2747 |
| P     | MQTT-Malformed_Data     |     44 | z_b0.05        |              0.3984 |                   0.0678 |                678.0698 |
| P     | MQTT-Malformed_Data     |     44 | pc_b0.01       |              0.1871 |                   0.0197 |                197.3824 |
| P     | MQTT-Malformed_Data     |     44 | pc_b0.05       |              0.5554 |                   0.0668 |                668.2273 |
| base  | MQTT-Malformed_Data     |     45 | raw_b0.01      |              0.0762 |                   0.0143 |                143.1156 |
| base  | MQTT-Malformed_Data     |     45 | raw_b0.05      |              0.1871 |                   0.0438 |                438.1251 |
| base  | MQTT-Malformed_Data     |     45 | z_b0.01        |              0.0266 |                   0.0100 |                100.0213 |
| base  | MQTT-Malformed_Data     |     45 | z_b0.05        |              0.1490 |                   0.0405 |                405.1394 |
| base  | MQTT-Malformed_Data     |     45 | pc_b0.01       |              0.1247 |                   0.0231 |                230.6342 |
| base  | MQTT-Malformed_Data     |     45 | pc_b0.05       |              0.3164 |                   0.0714 |                713.7157 |
| F2    | MQTT-Malformed_Data     |     45 | raw_b0.01      |              0.1276 |                   0.0193 |                192.8602 |
| F2    | MQTT-Malformed_Data     |     45 | raw_b0.05      |              0.2171 |                   0.0722 |                722.2281 |
| F2    | MQTT-Malformed_Data     |     45 | z_b0.01        |              0.0606 |                   0.0162 |                162.2686 |
| F2    | MQTT-Malformed_Data     |     45 | z_b0.05        |              0.1686 |                   0.0706 |                706.2673 |
| F2    | MQTT-Malformed_Data     |     45 | pc_b0.01       |              0.2027 |                   0.0332 |                332.2515 |
| F2    | MQTT-Malformed_Data     |     45 | pc_b0.05       |              0.3233 |                   0.0908 |                908.4380 |
| G     | MQTT-Malformed_Data     |     45 | raw_b0.01      |              0.1420 |                   0.0088 |                 87.5186 |
| G     | MQTT-Malformed_Data     |     45 | raw_b0.05      |              0.2102 |                   0.0423 |                422.9623 |
| G     | MQTT-Malformed_Data     |     45 | z_b0.01        |              0.0520 |                   0.0102 |                101.8834 |
| G     | MQTT-Malformed_Data     |     45 | z_b0.05        |              0.1057 |                   0.0467 |                467.3867 |
| G     | MQTT-Malformed_Data     |     45 | pc_b0.01       |              0.2968 |                   0.0286 |                285.6991 |
| G     | MQTT-Malformed_Data     |     45 | pc_b0.05       |              0.4059 |                   0.0947 |                947.2760 |
| N     | MQTT-Malformed_Data     |     45 | raw_b0.01      |              0.1819 |                   0.0160 |                160.1405 |
| N     | MQTT-Malformed_Data     |     45 | raw_b0.05      |              0.3395 |                   0.0611 |                610.7682 |
| N     | MQTT-Malformed_Data     |     45 | z_b0.01        |              0.0849 |                   0.0143 |                142.5835 |
| N     | MQTT-Malformed_Data     |     45 | z_b0.05        |              0.2921 |                   0.0591 |                590.5512 |
| N     | MQTT-Malformed_Data     |     45 | pc_b0.01       |              0.2598 |                   0.0246 |                245.5310 |
| N     | MQTT-Malformed_Data     |     45 | pc_b0.05       |              0.4405 |                   0.0641 |                640.5618 |
| P     | MQTT-Malformed_Data     |     45 | raw_b0.01      |              0.2644 |                   0.0490 |                489.7319 |
| P     | MQTT-Malformed_Data     |     45 | raw_b0.05      |              0.5860 |                   0.1058 |               1057.6718 |
| P     | MQTT-Malformed_Data     |     45 | z_b0.01        |              0.1085 |                   0.0334 |                333.5816 |
| P     | MQTT-Malformed_Data     |     45 | z_b0.05        |              0.3811 |                   0.0983 |                983.1879 |
| P     | MQTT-Malformed_Data     |     45 | pc_b0.01       |              0.2997 |                   0.0479 |                479.0913 |
| P     | MQTT-Malformed_Data     |     45 | pc_b0.05       |              0.5872 |                   0.1058 |               1057.6718 |
| base  | MQTT-Malformed_Data     |     46 | raw_b0.01      |              0.1155 |                   0.0246 |                245.5310 |
| base  | MQTT-Malformed_Data     |     46 | raw_b0.05      |              0.2644 |                   0.0737 |                736.5929 |
| base  | MQTT-Malformed_Data     |     46 | z_b0.01        |              0.0439 |                   0.0207 |                206.9589 |
| base  | MQTT-Malformed_Data     |     46 | z_b0.05        |              0.1865 |                   0.0711 |                711.0555 |
| base  | MQTT-Malformed_Data     |     46 | pc_b0.01       |              0.1669 |                   0.0156 |                156.1502 |
| base  | MQTT-Malformed_Data     |     46 | pc_b0.05       |              0.3851 |                   0.0590 |                590.2852 |
| F2    | MQTT-Malformed_Data     |     46 | raw_b0.01      |              0.1773 |                   0.0170 |                169.7170 |
| F2    | MQTT-Malformed_Data     |     46 | raw_b0.05      |              0.3614 |                   0.0537 |                537.3484 |
| F2    | MQTT-Malformed_Data     |     46 | z_b0.01        |              0.0820 |                   0.0118 |                117.5782 |
| F2    | MQTT-Malformed_Data     |     46 | z_b0.05        |              0.3054 |                   0.0625 |                625.1330 |
| F2    | MQTT-Malformed_Data     |     46 | pc_b0.01       |              0.1547 |                   0.0083 |                 82.7304 |
| F2    | MQTT-Malformed_Data     |     46 | pc_b0.05       |              0.4024 |                   0.0391 |                390.7746 |
| G     | MQTT-Malformed_Data     |     46 | raw_b0.01      |              0.1645 |                   0.0178 |                177.9634 |
| G     | MQTT-Malformed_Data     |     46 | raw_b0.05      |              0.2921 |                   0.0572 |                572.1962 |
| G     | MQTT-Malformed_Data     |     46 | z_b0.01        |              0.1755 |                   0.0213 |                213.3433 |
| G     | MQTT-Malformed_Data     |     46 | z_b0.05        |              0.3574 |                   0.0718 |                717.9719 |
| G     | MQTT-Malformed_Data     |     46 | pc_b0.01       |              0.1114 |                   0.0068 |                 67.5676 |
| G     | MQTT-Malformed_Data     |     46 | pc_b0.05       |              0.3585 |                   0.0458 |                457.5442 |
| N     | MQTT-Malformed_Data     |     46 | raw_b0.01      |              0.1426 |                   0.0221 |                221.0577 |
| N     | MQTT-Malformed_Data     |     46 | raw_b0.05      |              0.3539 |                   0.0791 |                791.3918 |
| N     | MQTT-Malformed_Data     |     46 | z_b0.01        |              0.0704 |                   0.0252 |                251.9153 |
| N     | MQTT-Malformed_Data     |     46 | z_b0.05        |              0.2263 |                   0.0801 |                800.9683 |
| N     | MQTT-Malformed_Data     |     46 | pc_b0.01       |              0.1755 |                   0.0154 |                154.0221 |
| N     | MQTT-Malformed_Data     |     46 | pc_b0.05       |              0.4423 |                   0.0677 |                677.0057 |
| P     | MQTT-Malformed_Data     |     46 | raw_b0.01      |              0.0855 |                   0.0075 |                 74.7499 |
| P     | MQTT-Malformed_Data     |     46 | raw_b0.05      |              0.3932 |                   0.0560 |                559.9596 |
| P     | MQTT-Malformed_Data     |     46 | z_b0.01        |              0.0375 |                   0.0084 |                 84.0604 |
| P     | MQTT-Malformed_Data     |     46 | z_b0.05        |              0.2766 |                   0.0556 |                555.7033 |
| P     | MQTT-Malformed_Data     |     46 | pc_b0.01       |              0.1253 |                   0.0076 |                 76.0800 |
| P     | MQTT-Malformed_Data     |     46 | pc_b0.05       |              0.4324 |                   0.0429 |                429.0807 |
| base  | Recon-VulScan           |     42 | raw_b0.01      |              0.0600 |                   0.0057 |                 56.9270 |
| base  | Recon-VulScan           |     42 | raw_b0.05      |              0.1752 |                   0.0537 |                537.3484 |
| base  | Recon-VulScan           |     42 | z_b0.01        |              0.0541 |                   0.0045 |                 45.2224 |
| base  | Recon-VulScan           |     42 | z_b0.05        |              0.2126 |                   0.0533 |                532.8261 |
| base  | Recon-VulScan           |     42 | pc_b0.01       |              0.1368 |                   0.0072 |                 72.3558 |
| base  | Recon-VulScan           |     42 | pc_b0.05       |              0.2470 |                   0.0442 |                441.5833 |
| F2    | Recon-VulScan           |     42 | raw_b0.01      |              0.1112 |                   0.0051 |                 50.5427 |
| F2    | Recon-VulScan           |     42 | raw_b0.05      |              0.2165 |                   0.0298 |                298.2017 |
| F2    | Recon-VulScan           |     42 | z_b0.01        |              0.1083 |                   0.0051 |                 51.0747 |
| F2    | Recon-VulScan           |     42 | z_b0.05        |              0.2067 |                   0.0275 |                274.5265 |
| F2    | Recon-VulScan           |     42 | pc_b0.01       |              0.1270 |                   0.0083 |                 82.7304 |
| F2    | Recon-VulScan           |     42 | pc_b0.05       |              0.4291 |                   0.0430 |                430.1447 |
| G     | Recon-VulScan           |     42 | raw_b0.01      |              0.0846 |                   0.0081 |                 80.8683 |
| G     | Recon-VulScan           |     42 | raw_b0.05      |              0.1270 |                   0.0550 |                550.1170 |
| G     | Recon-VulScan           |     42 | z_b0.01        |              0.1043 |                   0.0098 |                 97.6272 |
| G     | Recon-VulScan           |     42 | z_b0.05        |              0.1959 |                   0.0600 |                600.3937 |
| G     | Recon-VulScan           |     42 | pc_b0.01       |              0.1545 |                   0.0189 |                189.1360 |
| G     | Recon-VulScan           |     42 | pc_b0.05       |              0.2480 |                   0.0599 |                599.3296 |
| N     | Recon-VulScan           |     42 | raw_b0.01      |              0.1299 |                   0.0161 |                160.6725 |
| N     | Recon-VulScan           |     42 | raw_b0.05      |              0.2185 |                   0.1004 |               1003.9370 |
| N     | Recon-VulScan           |     42 | z_b0.01        |              0.1093 |                   0.0138 |                137.5293 |
| N     | Recon-VulScan           |     42 | z_b0.05        |              0.2234 |                   0.1027 |               1026.8142 |
| N     | Recon-VulScan           |     42 | pc_b0.01       |              0.1329 |                   0.0160 |                160.1405 |
| N     | Recon-VulScan           |     42 | pc_b0.05       |              0.2392 |                   0.0727 |                727.0164 |
| P     | Recon-VulScan           |     42 | raw_b0.01      |              0.0295 |                   0.0051 |                 50.5427 |
| P     | Recon-VulScan           |     42 | raw_b0.05      |              0.2205 |                   0.0763 |                763.4603 |
| P     | Recon-VulScan           |     42 | z_b0.01        |              0.0502 |                   0.0185 |                185.1458 |
| P     | Recon-VulScan           |     42 | z_b0.05        |              0.2116 |                   0.0751 |                750.9577 |
| P     | Recon-VulScan           |     42 | pc_b0.01       |              0.0335 |                   0.0058 |                 57.7250 |
| P     | Recon-VulScan           |     42 | pc_b0.05       |              0.4803 |                   0.0694 |                694.0306 |
| base  | Recon-VulScan           |     43 | raw_b0.01      |              0.1535 |                   0.0106 |                105.8736 |
| base  | Recon-VulScan           |     43 | raw_b0.05      |              0.3012 |                   0.0661 |                660.7789 |
| base  | Recon-VulScan           |     43 | z_b0.01        |              0.0856 |                   0.0095 |                 95.4990 |
| base  | Recon-VulScan           |     43 | z_b0.05        |              0.3031 |                   0.0706 |                706.0013 |
| base  | Recon-VulScan           |     43 | pc_b0.01       |              0.2165 |                   0.0150 |                150.0319 |
| base  | Recon-VulScan           |     43 | pc_b0.05       |              0.3543 |                   0.0778 |                778.0911 |
| F2    | Recon-VulScan           |     43 | raw_b0.01      |              0.1476 |                   0.0137 |                136.7312 |
| F2    | Recon-VulScan           |     43 | raw_b0.05      |              0.2441 |                   0.0775 |                775.1649 |
| F2    | Recon-VulScan           |     43 | z_b0.01        |              0.1014 |                   0.0161 |                161.2045 |
| F2    | Recon-VulScan           |     43 | z_b0.05        |              0.2490 |                   0.0711 |                711.3216 |
| F2    | Recon-VulScan           |     43 | pc_b0.01       |              0.1348 |                   0.0164 |                163.5986 |
| F2    | Recon-VulScan           |     43 | pc_b0.05       |              0.3130 |                   0.1128 |               1128.1656 |
| G     | Recon-VulScan           |     43 | raw_b0.01      |              0.0876 |                   0.0138 |                138.3273 |
| G     | Recon-VulScan           |     43 | raw_b0.05      |              0.1467 |                   0.0583 |                583.3688 |
| G     | Recon-VulScan           |     43 | z_b0.01        |              0.0591 |                   0.0136 |                136.1992 |
| G     | Recon-VulScan           |     43 | z_b0.05        |              0.1388 |                   0.0617 |                616.6206 |
| G     | Recon-VulScan           |     43 | pc_b0.01       |              0.2333 |                   0.0399 |                399.2871 |
| G     | Recon-VulScan           |     43 | pc_b0.05       |              0.4774 |                   0.1190 |               1190.1468 |
| N     | Recon-VulScan           |     43 | raw_b0.01      |              0.1575 |                   0.0198 |                198.4465 |
| N     | Recon-VulScan           |     43 | raw_b0.05      |              0.2913 |                   0.0884 |                883.6987 |
| N     | Recon-VulScan           |     43 | z_b0.01        |              0.1171 |                   0.0180 |                179.5595 |
| N     | Recon-VulScan           |     43 | z_b0.05        |              0.2963 |                   0.0947 |                947.0100 |
| N     | Recon-VulScan           |     43 | pc_b0.01       |              0.1860 |                   0.0284 |                284.3690 |
| N     | Recon-VulScan           |     43 | pc_b0.05       |              0.3307 |                   0.0915 |                914.5563 |
| P     | Recon-VulScan           |     43 | raw_b0.01      |              0.1516 |                   0.0156 |                155.8842 |
| P     | Recon-VulScan           |     43 | raw_b0.05      |              0.2923 |                   0.0752 |                752.0217 |
| P     | Recon-VulScan           |     43 | z_b0.01        |              0.0925 |                   0.0112 |                111.9919 |
| P     | Recon-VulScan           |     43 | z_b0.05        |              0.2352 |                   0.0561 |                561.2896 |
| P     | Recon-VulScan           |     43 | pc_b0.01       |              0.1969 |                   0.0281 |                281.1768 |
| P     | Recon-VulScan           |     43 | pc_b0.05       |              0.4636 |                   0.0988 |                988.2422 |
| base  | Recon-VulScan           |     44 | raw_b0.01      |              0.1496 |                   0.0071 |                 71.2918 |
| base  | Recon-VulScan           |     44 | raw_b0.05      |              0.3091 |                   0.0650 |                649.8723 |
| base  | Recon-VulScan           |     44 | z_b0.01        |              0.1171 |                   0.0119 |                118.6423 |
| base  | Recon-VulScan           |     44 | z_b0.05        |              0.2628 |                   0.0626 |                625.9310 |
| base  | Recon-VulScan           |     44 | pc_b0.01       |              0.1880 |                   0.0092 |                 91.7748 |
| base  | Recon-VulScan           |     44 | pc_b0.05       |              0.3632 |                   0.0825 |                825.4416 |
| F2    | Recon-VulScan           |     44 | raw_b0.01      |              0.1614 |                   0.0054 |                 54.2669 |
| F2    | Recon-VulScan           |     44 | raw_b0.05      |              0.2963 |                   0.0335 |                335.4437 |
| F2    | Recon-VulScan           |     44 | z_b0.01        |              0.1220 |                   0.0056 |                 56.3950 |
| F2    | Recon-VulScan           |     44 | z_b0.05        |              0.2736 |                   0.0356 |                355.6608 |
| F2    | Recon-VulScan           |     44 | pc_b0.01       |              0.2057 |                   0.0078 |                 78.2081 |
| F2    | Recon-VulScan           |     44 | pc_b0.05       |              0.3474 |                   0.0493 |                492.6580 |
| G     | Recon-VulScan           |     44 | raw_b0.01      |              0.1919 |                   0.0069 |                 69.4297 |
| G     | Recon-VulScan           |     44 | raw_b0.05      |              0.3740 |                   0.0534 |                534.1562 |
| G     | Recon-VulScan           |     44 | z_b0.01        |              0.1250 |                   0.0108 |                107.7357 |
| G     | Recon-VulScan           |     44 | z_b0.05        |              0.3189 |                   0.0505 |                504.6286 |
| G     | Recon-VulScan           |     44 | pc_b0.01       |              0.3445 |                   0.0136 |                135.9332 |
| G     | Recon-VulScan           |     44 | pc_b0.05       |              0.5118 |                   0.0553 |                553.3092 |
| N     | Recon-VulScan           |     44 | raw_b0.01      |              0.1722 |                   0.0161 |                161.2045 |
| N     | Recon-VulScan           |     44 | raw_b0.05      |              0.4518 |                   0.0848 |                848.0528 |
| N     | Recon-VulScan           |     44 | z_b0.01        |              0.1220 |                   0.0188 |                187.5399 |
| N     | Recon-VulScan           |     44 | z_b0.05        |              0.2736 |                   0.0788 |                788.1996 |
| N     | Recon-VulScan           |     44 | pc_b0.01       |              0.2008 |                   0.0202 |                201.6386 |
| N     | Recon-VulScan           |     44 | pc_b0.05       |              0.5472 |                   0.0944 |                943.5518 |
| P     | Recon-VulScan           |     44 | raw_b0.01      |              0.1378 |                   0.0236 |                236.2205 |
| P     | Recon-VulScan           |     44 | raw_b0.05      |              0.3504 |                   0.0887 |                887.1568 |
| P     | Recon-VulScan           |     44 | z_b0.01        |              0.0945 |                   0.0257 |                257.2356 |
| P     | Recon-VulScan           |     44 | z_b0.05        |              0.2549 |                   0.0930 |                930.2511 |
| P     | Recon-VulScan           |     44 | pc_b0.01       |              0.1811 |                   0.0250 |                250.3192 |
| P     | Recon-VulScan           |     44 | pc_b0.05       |              0.4803 |                   0.0888 |                887.9549 |
| base  | Recon-VulScan           |     45 | raw_b0.01      |              0.1526 |                   0.0102 |                102.4154 |
| base  | Recon-VulScan           |     45 | raw_b0.05      |              0.2657 |                   0.0457 |                457.2781 |
| base  | Recon-VulScan           |     45 | z_b0.01        |              0.1358 |                   0.0095 |                 95.2330 |
| base  | Recon-VulScan           |     45 | z_b0.05        |              0.2854 |                   0.0449 |                449.0317 |
| base  | Recon-VulScan           |     45 | pc_b0.01       |              0.1722 |                   0.0099 |                 99.4893 |
| base  | Recon-VulScan           |     45 | pc_b0.05       |              0.3760 |                   0.0697 |                696.9568 |
| F2    | Recon-VulScan           |     45 | raw_b0.01      |              0.1280 |                   0.0114 |                114.3860 |
| F2    | Recon-VulScan           |     45 | raw_b0.05      |              0.2470 |                   0.0587 |                587.0930 |
| F2    | Recon-VulScan           |     45 | z_b0.01        |              0.1339 |                   0.0118 |                117.5782 |
| F2    | Recon-VulScan           |     45 | z_b0.05        |              0.2510 |                   0.0559 |                559.4275 |
| F2    | Recon-VulScan           |     45 | pc_b0.01       |              0.1545 |                   0.0142 |                142.3175 |
| F2    | Recon-VulScan           |     45 | pc_b0.05       |              0.3209 |                   0.0706 |                706.2673 |
| G     | Recon-VulScan           |     45 | raw_b0.01      |              0.1535 |                   0.0126 |                125.8246 |
| G     | Recon-VulScan           |     45 | raw_b0.05      |              0.2205 |                   0.0408 |                408.3316 |
| G     | Recon-VulScan           |     45 | z_b0.01        |              0.1358 |                   0.0135 |                134.8691 |
| G     | Recon-VulScan           |     45 | z_b0.05        |              0.2323 |                   0.0497 |                496.9142 |
| G     | Recon-VulScan           |     45 | pc_b0.01       |              0.3937 |                   0.0103 |                102.9474 |
| G     | Recon-VulScan           |     45 | pc_b0.05       |              0.4675 |                   0.0512 |                511.8110 |
| N     | Recon-VulScan           |     45 | raw_b0.01      |              0.1526 |                   0.0101 |                101.0853 |
| N     | Recon-VulScan           |     45 | raw_b0.05      |              0.3002 |                   0.0734 |                734.4648 |
| N     | Recon-VulScan           |     45 | z_b0.01        |              0.1211 |                   0.0087 |                 86.9866 |
| N     | Recon-VulScan           |     45 | z_b0.05        |              0.3012 |                   0.0753 |                752.8197 |
| N     | Recon-VulScan           |     45 | pc_b0.01       |              0.1644 |                   0.0183 |                183.2837 |
| N     | Recon-VulScan           |     45 | pc_b0.05       |              0.4685 |                   0.0841 |                841.4024 |
| P     | Recon-VulScan           |     45 | raw_b0.01      |              0.1565 |                   0.0056 |                 56.3950 |
| P     | Recon-VulScan           |     45 | raw_b0.05      |              0.2451 |                   0.0495 |                494.7861 |
| P     | Recon-VulScan           |     45 | z_b0.01        |              0.1309 |                   0.0064 |                 64.1094 |
| P     | Recon-VulScan           |     45 | z_b0.05        |              0.2559 |                   0.0485 |                485.4756 |
| P     | Recon-VulScan           |     45 | pc_b0.01       |              0.1545 |                   0.0103 |                102.6814 |
| P     | Recon-VulScan           |     45 | pc_b0.05       |              0.2933 |                   0.0664 |                663.9711 |
| base  | Recon-VulScan           |     46 | raw_b0.01      |              0.1201 |                   0.0192 |                191.7961 |
| base  | Recon-VulScan           |     46 | raw_b0.05      |              0.2736 |                   0.0732 |                732.0707 |
| base  | Recon-VulScan           |     46 | z_b0.01        |              0.0837 |                   0.0158 |                157.7463 |
| base  | Recon-VulScan           |     46 | z_b0.05        |              0.2520 |                   0.0722 |                722.4941 |
| base  | Recon-VulScan           |     46 | pc_b0.01       |              0.1545 |                   0.0285 |                284.6350 |
| base  | Recon-VulScan           |     46 | pc_b0.05       |              0.3730 |                   0.0897 |                896.9994 |
| F2    | Recon-VulScan           |     46 | raw_b0.01      |              0.0817 |                   0.0106 |                106.4056 |
| F2    | Recon-VulScan           |     46 | raw_b0.05      |              0.1693 |                   0.0495 |                495.0521 |
| F2    | Recon-VulScan           |     46 | z_b0.01        |              0.0699 |                   0.0104 |                104.0115 |
| F2    | Recon-VulScan           |     46 | z_b0.05        |              0.1634 |                   0.0439 |                438.9232 |
| F2    | Recon-VulScan           |     46 | pc_b0.01       |              0.1083 |                   0.0205 |                204.5648 |
| F2    | Recon-VulScan           |     46 | pc_b0.05       |              0.2126 |                   0.0534 |                534.4222 |
| G     | Recon-VulScan           |     46 | raw_b0.01      |              0.1309 |                   0.0038 |                 38.3060 |
| G     | Recon-VulScan           |     46 | raw_b0.05      |              0.2992 |                   0.0235 |                235.4224 |
| G     | Recon-VulScan           |     46 | z_b0.01        |              0.0600 |                   0.0045 |                 44.6904 |
| G     | Recon-VulScan           |     46 | z_b0.05        |              0.2037 |                   0.0237 |                237.2845 |
| G     | Recon-VulScan           |     46 | pc_b0.01       |              0.3189 |                   0.0051 |                 51.3407 |
| G     | Recon-VulScan           |     46 | pc_b0.05       |              0.4488 |                   0.0291 |                291.2854 |
| N     | Recon-VulScan           |     46 | raw_b0.01      |              0.1496 |                   0.0222 |                221.8557 |
| N     | Recon-VulScan           |     46 | raw_b0.05      |              0.2825 |                   0.0617 |                617.4186 |
| N     | Recon-VulScan           |     46 | z_b0.01        |              0.1024 |                   0.0215 |                214.9393 |
| N     | Recon-VulScan           |     46 | z_b0.05        |              0.2530 |                   0.0606 |                606.2460 |
| N     | Recon-VulScan           |     46 | pc_b0.01       |              0.2175 |                   0.0202 |                201.6386 |
| N     | Recon-VulScan           |     46 | pc_b0.05       |              0.3809 |                   0.0624 |                624.3350 |
| P     | Recon-VulScan           |     46 | raw_b0.01      |              0.1230 |                   0.0175 |                174.5052 |
| P     | Recon-VulScan           |     46 | raw_b0.05      |              0.3632 |                   0.0538 |                537.6144 |
| P     | Recon-VulScan           |     46 | z_b0.01        |              0.0531 |                   0.0113 |                112.5239 |
| P     | Recon-VulScan           |     46 | z_b0.05        |              0.2008 |                   0.0523 |                522.9836 |
| P     | Recon-VulScan           |     46 | pc_b0.01       |              0.1900 |                   0.0175 |                174.7712 |
| P     | Recon-VulScan           |     46 | pc_b0.05       |              0.4291 |                   0.0564 |                564.2158 |
| base  | TCP_IP-DoS-UDP          |     42 | raw_b0.01      |              0.0000 |                   0.0115 |                114.6521 |
| base  | TCP_IP-DoS-UDP          |     42 | raw_b0.05      |              0.0001 |                   0.0499 |                498.5103 |
| base  | TCP_IP-DoS-UDP          |     42 | z_b0.01        |              0.0000 |                   0.0103 |                103.4795 |
| base  | TCP_IP-DoS-UDP          |     42 | z_b0.05        |              0.0002 |                   0.0553 |                552.7772 |
| base  | TCP_IP-DoS-UDP          |     42 | pc_b0.01       |              0.0000 |                   0.0197 |                196.8504 |
| base  | TCP_IP-DoS-UDP          |     42 | pc_b0.05       |              0.0000 |                   0.0747 |                747.2335 |
| F2    | TCP_IP-DoS-UDP          |     42 | raw_b0.01      |              0.0000 |                   0.0143 |                143.1156 |
| F2    | TCP_IP-DoS-UDP          |     42 | raw_b0.05      |              0.0000 |                   0.0670 |                670.0894 |
| F2    | TCP_IP-DoS-UDP          |     42 | z_b0.01        |              0.0411 |                   0.0145 |                144.7116 |
| F2    | TCP_IP-DoS-UDP          |     42 | z_b0.05        |              0.1045 |                   0.0611 |                610.7682 |
| F2    | TCP_IP-DoS-UDP          |     42 | pc_b0.01       |              0.0000 |                   0.0316 |                315.7587 |
| F2    | TCP_IP-DoS-UDP          |     42 | pc_b0.05       |              0.0000 |                   0.0882 |                882.3686 |
| G     | TCP_IP-DoS-UDP          |     42 | raw_b0.01      |              0.0000 |                   0.0057 |                 56.6610 |
| G     | TCP_IP-DoS-UDP          |     42 | raw_b0.05      |              0.0000 |                   0.0449 |                448.7657 |
| G     | TCP_IP-DoS-UDP          |     42 | z_b0.01        |              0.0027 |                   0.0056 |                 56.1290 |
| G     | TCP_IP-DoS-UDP          |     42 | z_b0.05        |              0.2769 |                   0.0446 |                446.3716 |
| G     | TCP_IP-DoS-UDP          |     42 | pc_b0.01       |              0.0000 |                   0.0255 |                254.8415 |
| G     | TCP_IP-DoS-UDP          |     42 | pc_b0.05       |              0.0000 |                   0.1168 |               1168.0677 |
| N     | TCP_IP-DoS-UDP          |     42 | raw_b0.01      |              0.0000 |                   0.0234 |                233.8263 |
| N     | TCP_IP-DoS-UDP          |     42 | raw_b0.05      |              0.0001 |                   0.0805 |                804.6925 |
| N     | TCP_IP-DoS-UDP          |     42 | z_b0.01        |              0.0001 |                   0.0261 |                260.9598 |
| N     | TCP_IP-DoS-UDP          |     42 | z_b0.05        |              0.0275 |                   0.0791 |                791.1258 |
| N     | TCP_IP-DoS-UDP          |     42 | pc_b0.01       |              0.0000 |                   0.0343 |                343.1581 |
| N     | TCP_IP-DoS-UDP          |     42 | pc_b0.05       |              0.0000 |                   0.0984 |                983.9860 |
| P     | TCP_IP-DoS-UDP          |     42 | raw_b0.01      |              0.0000 |                   0.0327 |                327.4633 |
| P     | TCP_IP-DoS-UDP          |     42 | raw_b0.05      |              0.0000 |                   0.1075 |               1075.4948 |
| P     | TCP_IP-DoS-UDP          |     42 | z_b0.01        |              0.0003 |                   0.0188 |                187.5399 |
| P     | TCP_IP-DoS-UDP          |     42 | z_b0.05        |              0.0017 |                   0.0665 |                664.7691 |
| P     | TCP_IP-DoS-UDP          |     42 | pc_b0.01       |              0.0000 |                   0.0505 |                504.6286 |
| P     | TCP_IP-DoS-UDP          |     42 | pc_b0.05       |              0.0000 |                   0.1308 |               1307.7250 |
| base  | TCP_IP-DoS-UDP          |     43 | raw_b0.01      |              0.0001 |                   0.0740 |                740.3171 |
| base  | TCP_IP-DoS-UDP          |     43 | raw_b0.05      |              0.0001 |                   0.1120 |               1120.4512 |
| base  | TCP_IP-DoS-UDP          |     43 | z_b0.01        |              0.7854 |                   0.0416 |                416.0460 |
| base  | TCP_IP-DoS-UDP          |     43 | z_b0.05        |              0.8813 |                   0.0975 |                974.9415 |
| base  | TCP_IP-DoS-UDP          |     43 | pc_b0.01       |              0.0000 |                   0.0755 |                755.4799 |
| base  | TCP_IP-DoS-UDP          |     43 | pc_b0.05       |              0.0000 |                   0.1261 |               1260.6406 |
| F2    | TCP_IP-DoS-UDP          |     43 | raw_b0.01      |              0.0000 |                   0.0381 |                380.9321 |
| F2    | TCP_IP-DoS-UDP          |     43 | raw_b0.05      |              0.0000 |                   0.0961 |                960.8427 |
| F2    | TCP_IP-DoS-UDP          |     43 | z_b0.01        |              0.9997 |                   0.0284 |                284.3690 |
| F2    | TCP_IP-DoS-UDP          |     43 | z_b0.05        |              1.0000 |                   0.0843 |                843.2645 |
| F2    | TCP_IP-DoS-UDP          |     43 | pc_b0.01       |              0.0000 |                   0.0451 |                450.6278 |
| F2    | TCP_IP-DoS-UDP          |     43 | pc_b0.05       |              0.0000 |                   0.0953 |                952.5963 |
| G     | TCP_IP-DoS-UDP          |     43 | raw_b0.01      |              0.0000 |                   0.0626 |                626.4631 |
| G     | TCP_IP-DoS-UDP          |     43 | raw_b0.05      |              0.0000 |                   0.1395 |               1394.9777 |
| G     | TCP_IP-DoS-UDP          |     43 | z_b0.01        |              0.9977 |                   0.0408 |                408.0655 |
| G     | TCP_IP-DoS-UDP          |     43 | z_b0.05        |              0.9999 |                   0.1262 |               1261.7046 |
| G     | TCP_IP-DoS-UDP          |     43 | pc_b0.01       |              0.0000 |                   0.0464 |                464.4605 |
| G     | TCP_IP-DoS-UDP          |     43 | pc_b0.05       |              0.0000 |                   0.1393 |               1393.1156 |
| N     | TCP_IP-DoS-UDP          |     43 | raw_b0.01      |              0.0000 |                   0.0861 |                860.5554 |
| N     | TCP_IP-DoS-UDP          |     43 | raw_b0.05      |              0.0001 |                   0.1319 |               1318.8976 |
| N     | TCP_IP-DoS-UDP          |     43 | z_b0.01        |              0.8526 |                   0.0617 |                617.1526 |
| N     | TCP_IP-DoS-UDP          |     43 | z_b0.05        |              0.9365 |                   0.1258 |               1257.7144 |
| N     | TCP_IP-DoS-UDP          |     43 | pc_b0.01       |              0.0000 |                   0.0833 |                833.4220 |
| N     | TCP_IP-DoS-UDP          |     43 | pc_b0.05       |              0.0000 |                   0.1412 |               1412.0026 |
| P     | TCP_IP-DoS-UDP          |     43 | raw_b0.01      |              0.0000 |                   0.0574 |                573.5263 |
| P     | TCP_IP-DoS-UDP          |     43 | raw_b0.05      |              0.0000 |                   0.1235 |               1234.5712 |
| P     | TCP_IP-DoS-UDP          |     43 | z_b0.01        |              0.0152 |                   0.0306 |                306.1822 |
| P     | TCP_IP-DoS-UDP          |     43 | z_b0.05        |              0.7053 |                   0.1075 |               1075.4948 |
| P     | TCP_IP-DoS-UDP          |     43 | pc_b0.01       |              0.0000 |                   0.0561 |                560.7576 |
| P     | TCP_IP-DoS-UDP          |     43 | pc_b0.05       |              0.0000 |                   0.1236 |               1235.6352 |
| base  | TCP_IP-DoS-UDP          |     44 | raw_b0.01      |              0.0000 |                   0.0048 |                 47.6165 |
| base  | TCP_IP-DoS-UDP          |     44 | raw_b0.05      |              0.0001 |                   0.0307 |                307.2462 |
| base  | TCP_IP-DoS-UDP          |     44 | z_b0.01        |              0.0001 |                   0.0058 |                 58.2571 |
| base  | TCP_IP-DoS-UDP          |     44 | z_b0.05        |              0.2111 |                   0.0363 |                363.1092 |
| base  | TCP_IP-DoS-UDP          |     44 | pc_b0.01       |              0.0000 |                   0.0052 |                 51.6067 |
| base  | TCP_IP-DoS-UDP          |     44 | pc_b0.05       |              0.0000 |                   0.0333 |                333.3156 |
| F2    | TCP_IP-DoS-UDP          |     44 | raw_b0.01      |              0.0041 |                   0.0159 |                159.0764 |
| F2    | TCP_IP-DoS-UDP          |     44 | raw_b0.05      |              0.0085 |                   0.0571 |                571.1322 |
| F2    | TCP_IP-DoS-UDP          |     44 | z_b0.01        |              1.0000 |                   0.0115 |                115.1841 |
| F2    | TCP_IP-DoS-UDP          |     44 | z_b0.05        |              1.0000 |                   0.0461 |                461.2684 |
| F2    | TCP_IP-DoS-UDP          |     44 | pc_b0.01       |              0.0010 |                   0.0179 |                179.0275 |
| F2    | TCP_IP-DoS-UDP          |     44 | pc_b0.05       |              0.0036 |                   0.0615 |                614.7585 |
| G     | TCP_IP-DoS-UDP          |     44 | raw_b0.01      |              0.0001 |                   0.0273 |                272.6644 |
| G     | TCP_IP-DoS-UDP          |     44 | raw_b0.05      |              0.0001 |                   0.0675 |                675.1436 |
| G     | TCP_IP-DoS-UDP          |     44 | z_b0.01        |              0.9995 |                   0.0153 |                153.4901 |
| G     | TCP_IP-DoS-UDP          |     44 | z_b0.05        |              1.0000 |                   0.0702 |                701.7451 |
| G     | TCP_IP-DoS-UDP          |     44 | pc_b0.01       |              0.0000 |                   0.0232 |                231.9642 |
| G     | TCP_IP-DoS-UDP          |     44 | pc_b0.05       |              0.0000 |                   0.0668 |                668.2273 |
| N     | TCP_IP-DoS-UDP          |     44 | raw_b0.01      |              0.0001 |                   0.0098 |                 97.8932 |
| N     | TCP_IP-DoS-UDP          |     44 | raw_b0.05      |              0.0001 |                   0.0390 |                389.9766 |
| N     | TCP_IP-DoS-UDP          |     44 | z_b0.01        |              0.0001 |                   0.0088 |                 88.3167 |
| N     | TCP_IP-DoS-UDP          |     44 | z_b0.05        |              0.1239 |                   0.0363 |                362.8432 |
| N     | TCP_IP-DoS-UDP          |     44 | pc_b0.01       |              0.0000 |                   0.0109 |                109.0658 |
| N     | TCP_IP-DoS-UDP          |     44 | pc_b0.05       |              0.0001 |                   0.0441 |                440.7853 |
| P     | TCP_IP-DoS-UDP          |     44 | raw_b0.01      |              0.0000 |                   0.0156 |                156.1502 |
| P     | TCP_IP-DoS-UDP          |     44 | raw_b0.05      |              0.0000 |                   0.0560 |                559.9596 |
| P     | TCP_IP-DoS-UDP          |     44 | z_b0.01        |              0.9171 |                   0.0173 |                173.1751 |
| P     | TCP_IP-DoS-UDP          |     44 | z_b0.05        |              0.9978 |                   0.0518 |                518.1954 |
| P     | TCP_IP-DoS-UDP          |     44 | pc_b0.01       |              0.0000 |                   0.0136 |                135.6672 |
| P     | TCP_IP-DoS-UDP          |     44 | pc_b0.05       |              0.0000 |                   0.0561 |                561.2896 |
| base  | TCP_IP-DoS-UDP          |     45 | raw_b0.01      |              0.0000 |                   0.0284 |                284.3690 |
| base  | TCP_IP-DoS-UDP          |     45 | raw_b0.05      |              0.0000 |                   0.0798 |                798.0421 |
| base  | TCP_IP-DoS-UDP          |     45 | z_b0.01        |              0.4167 |                   0.0220 |                220.2596 |
| base  | TCP_IP-DoS-UDP          |     45 | z_b0.05        |              0.9924 |                   0.0803 |                803.0964 |
| base  | TCP_IP-DoS-UDP          |     45 | pc_b0.01       |              0.0000 |                   0.0336 |                335.9757 |
| base  | TCP_IP-DoS-UDP          |     45 | pc_b0.05       |              0.0000 |                   0.0848 |                847.7868 |
| F2    | TCP_IP-DoS-UDP          |     45 | raw_b0.01      |              0.0013 |                   0.0137 |                136.9972 |
| F2    | TCP_IP-DoS-UDP          |     45 | raw_b0.05      |              0.0016 |                   0.0615 |                614.7585 |
| F2    | TCP_IP-DoS-UDP          |     45 | z_b0.01        |              0.5851 |                   0.0157 |                156.6823 |
| F2    | TCP_IP-DoS-UDP          |     45 | z_b0.05        |              0.9051 |                   0.0621 |                620.6108 |
| F2    | TCP_IP-DoS-UDP          |     45 | pc_b0.01       |              0.0008 |                   0.0184 |                183.8157 |
| F2    | TCP_IP-DoS-UDP          |     45 | pc_b0.05       |              0.0010 |                   0.0693 |                693.4986 |
| G     | TCP_IP-DoS-UDP          |     45 | raw_b0.01      |              0.0000 |                   0.0242 |                241.8068 |
| G     | TCP_IP-DoS-UDP          |     45 | raw_b0.05      |              0.0000 |                   0.0733 |                733.1347 |
| G     | TCP_IP-DoS-UDP          |     45 | z_b0.01        |              0.0803 |                   0.0135 |                134.8691 |
| G     | TCP_IP-DoS-UDP          |     45 | z_b0.05        |              0.9824 |                   0.0705 |                705.2032 |
| G     | TCP_IP-DoS-UDP          |     45 | pc_b0.01       |              0.0000 |                   0.0270 |                269.7382 |
| G     | TCP_IP-DoS-UDP          |     45 | pc_b0.05       |              0.0000 |                   0.0774 |                773.8349 |
| N     | TCP_IP-DoS-UDP          |     45 | raw_b0.01      |              0.0000 |                   0.0252 |                251.9153 |
| N     | TCP_IP-DoS-UDP          |     45 | raw_b0.05      |              0.0000 |                   0.0768 |                767.9825 |
| N     | TCP_IP-DoS-UDP          |     45 | z_b0.01        |              0.0009 |                   0.0220 |                220.2596 |
| N     | TCP_IP-DoS-UDP          |     45 | z_b0.05        |              0.0508 |                   0.0779 |                779.1551 |
| N     | TCP_IP-DoS-UDP          |     45 | pc_b0.01       |              0.0000 |                   0.0259 |                258.5657 |
| N     | TCP_IP-DoS-UDP          |     45 | pc_b0.05       |              0.0000 |                   0.0818 |                817.7272 |
| P     | TCP_IP-DoS-UDP          |     45 | raw_b0.01      |              0.0000 |                   0.0330 |                330.3894 |
| P     | TCP_IP-DoS-UDP          |     45 | raw_b0.05      |              0.0000 |                   0.0863 |                863.4816 |
| P     | TCP_IP-DoS-UDP          |     45 | z_b0.01        |              0.0182 |                   0.0278 |                278.2507 |
| P     | TCP_IP-DoS-UDP          |     45 | z_b0.05        |              0.1004 |                   0.0850 |                849.9149 |
| P     | TCP_IP-DoS-UDP          |     45 | pc_b0.01       |              0.0000 |                   0.0355 |                354.5967 |
| P     | TCP_IP-DoS-UDP          |     45 | pc_b0.05       |              0.0000 |                   0.0908 |                907.9059 |
| base  | TCP_IP-DoS-UDP          |     46 | raw_b0.01      |              0.0001 |                   0.0162 |                162.2686 |
| base  | TCP_IP-DoS-UDP          |     46 | raw_b0.05      |              0.0001 |                   0.0692 |                691.9025 |
| base  | TCP_IP-DoS-UDP          |     46 | z_b0.01        |              0.0449 |                   0.0137 |                136.7312 |
| base  | TCP_IP-DoS-UDP          |     46 | z_b0.05        |              0.6081 |                   0.0613 |                612.8964 |
| base  | TCP_IP-DoS-UDP          |     46 | pc_b0.01       |              0.0000 |                   0.0368 |                367.6314 |
| base  | TCP_IP-DoS-UDP          |     46 | pc_b0.05       |              0.0000 |                   0.1044 |               1044.3711 |
| F2    | TCP_IP-DoS-UDP          |     46 | raw_b0.01      |              0.0001 |                   0.0039 |                 39.1041 |
| F2    | TCP_IP-DoS-UDP          |     46 | raw_b0.05      |              0.0001 |                   0.0546 |                545.8608 |
| F2    | TCP_IP-DoS-UDP          |     46 | z_b0.01        |              0.0610 |                   0.0049 |                 48.9466 |
| F2    | TCP_IP-DoS-UDP          |     46 | z_b0.05        |              0.2413 |                   0.0503 |                503.0326 |
| F2    | TCP_IP-DoS-UDP          |     46 | pc_b0.01       |              0.0000 |                   0.0102 |                101.8834 |
| F2    | TCP_IP-DoS-UDP          |     46 | pc_b0.05       |              0.0000 |                   0.0682 |                681.5280 |
| G     | TCP_IP-DoS-UDP          |     46 | raw_b0.01      |              0.0000 |                   0.0175 |                175.0372 |
| G     | TCP_IP-DoS-UDP          |     46 | raw_b0.05      |              0.0000 |                   0.0607 |                606.7780 |
| G     | TCP_IP-DoS-UDP          |     46 | z_b0.01        |              0.0027 |                   0.0138 |                137.7953 |
| G     | TCP_IP-DoS-UDP          |     46 | z_b0.05        |              0.0051 |                   0.0504 |                503.8306 |
| G     | TCP_IP-DoS-UDP          |     46 | pc_b0.01       |              0.0000 |                   0.0289 |                288.6252 |
| G     | TCP_IP-DoS-UDP          |     46 | pc_b0.05       |              0.0000 |                   0.0730 |                730.4746 |
| N     | TCP_IP-DoS-UDP          |     46 | raw_b0.01      |              0.0000 |                   0.0259 |                258.8317 |
| N     | TCP_IP-DoS-UDP          |     46 | raw_b0.05      |              0.0001 |                   0.0744 |                743.5093 |
| N     | TCP_IP-DoS-UDP          |     46 | z_b0.01        |              0.0001 |                   0.0197 |                196.8504 |
| N     | TCP_IP-DoS-UDP          |     46 | z_b0.05        |              0.0765 |                   0.0653 |                652.5325 |
| N     | TCP_IP-DoS-UDP          |     46 | pc_b0.01       |              0.0000 |                   0.0304 |                303.5220 |
| N     | TCP_IP-DoS-UDP          |     46 | pc_b0.05       |              0.0000 |                   0.0942 |                941.6897 |
| P     | TCP_IP-DoS-UDP          |     46 | raw_b0.01      |              0.0000 |                   0.0207 |                207.4910 |
| P     | TCP_IP-DoS-UDP          |     46 | raw_b0.05      |              0.0000 |                   0.0729 |                729.1445 |
| P     | TCP_IP-DoS-UDP          |     46 | z_b0.01        |              0.0018 |                   0.0243 |                243.4029 |
| P     | TCP_IP-DoS-UDP          |     46 | z_b0.05        |              0.0096 |                   0.0720 |                719.8340 |
| P     | TCP_IP-DoS-UDP          |     46 | pc_b0.01       |              0.0000 |                   0.0226 |                226.1119 |
| P     | TCP_IP-DoS-UDP          |     46 | pc_b0.05       |              0.0000 |                   0.0916 |                916.1524 |
| base  | ARP_Spoofing            |     42 | raw_b0.01      |              0.0943 |                   0.0037 |                 36.9760 |
| base  | ARP_Spoofing            |     42 | raw_b0.05      |              0.3898 |                   0.0325 |                324.5371 |
| base  | ARP_Spoofing            |     42 | z_b0.01        |              0.0954 |                   0.0045 |                 44.6904 |
| base  | ARP_Spoofing            |     42 | z_b0.05        |              0.4812 |                   0.0343 |                343.1581 |
| base  | ARP_Spoofing            |     42 | pc_b0.01       |              0.0977 |                   0.0053 |                 52.6708 |
| base  | ARP_Spoofing            |     42 | pc_b0.05       |              0.4725 |                   0.0315 |                315.4927 |
| F2    | ARP_Spoofing            |     42 | raw_b0.01      |              0.1157 |                   0.0052 |                 51.6067 |
| F2    | ARP_Spoofing            |     42 | raw_b0.05      |              0.3916 |                   0.0699 |                698.5529 |
| F2    | ARP_Spoofing            |     42 | z_b0.01        |              0.1174 |                   0.0166 |                165.9928 |
| F2    | ARP_Spoofing            |     42 | z_b0.05        |              0.4667 |                   0.0719 |                718.7700 |
| F2    | ARP_Spoofing            |     42 | pc_b0.01       |              0.1278 |                   0.0033 |                 32.9857 |
| F2    | ARP_Spoofing            |     42 | pc_b0.05       |              0.4980 |                   0.0739 |                738.9870 |
| G     | ARP_Spoofing            |     42 | raw_b0.01      |              0.1139 |                   0.0102 |                101.6174 |
| G     | ARP_Spoofing            |     42 | raw_b0.05      |              0.4529 |                   0.0725 |                725.4203 |
| G     | ARP_Spoofing            |     42 | z_b0.01        |              0.1255 |                   0.0106 |                106.4056 |
| G     | ARP_Spoofing            |     42 | z_b0.05        |              0.5500 |                   0.0747 |                746.7014 |
| G     | ARP_Spoofing            |     42 | pc_b0.01       |              0.1209 |                   0.0054 |                 53.7348 |
| G     | ARP_Spoofing            |     42 | pc_b0.05       |              0.4933 |                   0.0645 |                644.8180 |
| N     | ARP_Spoofing            |     42 | raw_b0.01      |              0.0792 |                   0.0064 |                 63.5774 |
| N     | ARP_Spoofing            |     42 | raw_b0.05      |              0.3308 |                   0.0779 |                778.8891 |
| N     | ARP_Spoofing            |     42 | z_b0.01        |              0.0937 |                   0.0110 |                109.8638 |
| N     | ARP_Spoofing            |     42 | z_b0.05        |              0.3383 |                   0.0799 |                799.3722 |
| N     | ARP_Spoofing            |     42 | pc_b0.01       |              0.1521 |                   0.0122 |                121.8344 |
| N     | ARP_Spoofing            |     42 | pc_b0.05       |              0.4511 |                   0.0781 |                780.7512 |
| P     | ARP_Spoofing            |     42 | raw_b0.01      |              0.0625 |                   0.0077 |                 77.4101 |
| P     | ARP_Spoofing            |     42 | raw_b0.05      |              0.3864 |                   0.0735 |                734.9968 |
| P     | ARP_Spoofing            |     42 | z_b0.01        |              0.0839 |                   0.0103 |                102.6814 |
| P     | ARP_Spoofing            |     42 | z_b0.05        |              0.4471 |                   0.0777 |                777.0270 |
| P     | ARP_Spoofing            |     42 | pc_b0.01       |              0.0682 |                   0.0047 |                 46.8185 |
| P     | ARP_Spoofing            |     42 | pc_b0.05       |              0.5304 |                   0.0703 |                702.5431 |
| base  | ARP_Spoofing            |     43 | raw_b0.01      |              0.0821 |                   0.0173 |                172.9091 |
| base  | ARP_Spoofing            |     43 | raw_b0.05      |              0.1955 |                   0.0582 |                581.5067 |
| base  | ARP_Spoofing            |     43 | z_b0.01        |              0.1232 |                   0.0252 |                252.4473 |
| base  | ARP_Spoofing            |     43 | z_b0.05        |              0.2360 |                   0.0646 |                645.8821 |
| base  | ARP_Spoofing            |     43 | pc_b0.01       |              0.1619 |                   0.0099 |                 98.6912 |
| base  | ARP_Spoofing            |     43 | pc_b0.05       |              0.3777 |                   0.0632 |                631.5173 |
| F2    | ARP_Spoofing            |     43 | raw_b0.01      |              0.1197 |                   0.0136 |                135.9332 |
| F2    | ARP_Spoofing            |     43 | raw_b0.05      |              0.3788 |                   0.0783 |                783.1454 |
| F2    | ARP_Spoofing            |     43 | z_b0.01        |              0.1405 |                   0.0208 |                208.0230 |
| F2    | ARP_Spoofing            |     43 | z_b0.05        |              0.3858 |                   0.0749 |                749.3616 |
| F2    | ARP_Spoofing            |     43 | pc_b0.01       |              0.1654 |                   0.0209 |                208.5550 |
| F2    | ARP_Spoofing            |     43 | pc_b0.05       |              0.4106 |                   0.0750 |                750.4256 |
| G     | ARP_Spoofing            |     43 | raw_b0.01      |              0.0376 |                   0.0104 |                104.0115 |
| G     | ARP_Spoofing            |     43 | raw_b0.05      |              0.1695 |                   0.0472 |                471.6429 |
| G     | ARP_Spoofing            |     43 | z_b0.01        |              0.0648 |                   0.0140 |                139.6574 |
| G     | ARP_Spoofing            |     43 | z_b0.05        |              0.2082 |                   0.0523 |                522.7176 |
| G     | ARP_Spoofing            |     43 | pc_b0.01       |              0.0752 |                   0.0102 |                101.8834 |
| G     | ARP_Spoofing            |     43 | pc_b0.05       |              0.2227 |                   0.0464 |                463.6625 |
| N     | ARP_Spoofing            |     43 | raw_b0.01      |              0.0995 |                   0.0189 |                189.1360 |
| N     | ARP_Spoofing            |     43 | raw_b0.05      |              0.2470 |                   0.0740 |                740.3171 |
| N     | ARP_Spoofing            |     43 | z_b0.01        |              0.1041 |                   0.0257 |                256.7036 |
| N     | ARP_Spoofing            |     43 | z_b0.05        |              0.2551 |                   0.0765 |                765.3224 |
| N     | ARP_Spoofing            |     43 | pc_b0.01       |              0.1608 |                   0.0278 |                277.7187 |
| N     | ARP_Spoofing            |     43 | pc_b0.05       |              0.3540 |                   0.0780 |                779.9532 |
| P     | ARP_Spoofing            |     43 | raw_b0.01      |              0.0590 |                   0.0090 |                 90.4448 |
| P     | ARP_Spoofing            |     43 | raw_b0.05      |              0.2157 |                   0.0600 |                599.5957 |
| P     | ARP_Spoofing            |     43 | z_b0.01        |              0.0937 |                   0.0152 |                151.8940 |
| P     | ARP_Spoofing            |     43 | z_b0.05        |              0.2684 |                   0.0621 |                621.4088 |
| P     | ARP_Spoofing            |     43 | pc_b0.01       |              0.0827 |                   0.0083 |                 83.2624 |
| P     | ARP_Spoofing            |     43 | pc_b0.05       |              0.2776 |                   0.0621 |                620.6108 |
| base  | ARP_Spoofing            |     44 | raw_b0.01      |              0.2308 |                   0.0107 |                106.9376 |
| base  | ARP_Spoofing            |     44 | raw_b0.05      |              0.4627 |                   0.0491 |                491.3279 |
| base  | ARP_Spoofing            |     44 | z_b0.01        |              0.1961 |                   0.0083 |                 83.2624 |
| base  | ARP_Spoofing            |     44 | z_b0.05        |              0.4824 |                   0.0487 |                486.5397 |
| base  | ARP_Spoofing            |     44 | pc_b0.01       |              0.2487 |                   0.0078 |                 78.4741 |
| base  | ARP_Spoofing            |     44 | pc_b0.05       |              0.5286 |                   0.0463 |                463.1305 |
| F2    | ARP_Spoofing            |     44 | raw_b0.01      |              0.0827 |                   0.0094 |                 94.4350 |
| F2    | ARP_Spoofing            |     44 | raw_b0.05      |              0.3505 |                   0.0708 |                707.8634 |
| F2    | ARP_Spoofing            |     44 | z_b0.01        |              0.1116 |                   0.0127 |                126.8887 |
| F2    | ARP_Spoofing            |     44 | z_b0.05        |              0.3754 |                   0.0699 |                698.5529 |
| F2    | ARP_Spoofing            |     44 | pc_b0.01       |              0.1475 |                   0.0107 |                107.2037 |
| F2    | ARP_Spoofing            |     44 | pc_b0.05       |              0.4239 |                   0.0665 |                664.7691 |
| G     | ARP_Spoofing            |     44 | raw_b0.01      |              0.1001 |                   0.0094 |                 94.4350 |
| G     | ARP_Spoofing            |     44 | raw_b0.05      |              0.2094 |                   0.0365 |                364.7053 |
| G     | ARP_Spoofing            |     44 | z_b0.01        |              0.0758 |                   0.0064 |                 64.3754 |
| G     | ARP_Spoofing            |     44 | z_b0.05        |              0.2389 |                   0.0355 |                354.5967 |
| G     | ARP_Spoofing            |     44 | pc_b0.01       |              0.0775 |                   0.0045 |                 45.4884 |
| G     | ARP_Spoofing            |     44 | pc_b0.05       |              0.2423 |                   0.0388 |                388.1145 |
| N     | ARP_Spoofing            |     44 | raw_b0.01      |              0.1562 |                   0.0127 |                126.6227 |
| N     | ARP_Spoofing            |     44 | raw_b0.05      |              0.4320 |                   0.0554 |                554.1073 |
| N     | ARP_Spoofing            |     44 | z_b0.01        |              0.1475 |                   0.0140 |                140.4554 |
| N     | ARP_Spoofing            |     44 | z_b0.05        |              0.4124 |                   0.0562 |                561.8217 |
| N     | ARP_Spoofing            |     44 | pc_b0.01       |              0.1567 |                   0.0064 |                 63.8434 |
| N     | ARP_Spoofing            |     44 | pc_b0.05       |              0.7663 |                   0.0528 |                528.3039 |
| P     | ARP_Spoofing            |     44 | raw_b0.01      |              0.0573 |                   0.0056 |                 55.5969 |
| P     | ARP_Spoofing            |     44 | raw_b0.05      |              0.2834 |                   0.0519 |                518.7274 |
| P     | ARP_Spoofing            |     44 | z_b0.01        |              0.0544 |                   0.0056 |                 56.3950 |
| P     | ARP_Spoofing            |     44 | z_b0.05        |              0.3117 |                   0.0536 |                536.2843 |
| P     | ARP_Spoofing            |     44 | pc_b0.01       |              0.0474 |                   0.0030 |                 30.3256 |
| P     | ARP_Spoofing            |     44 | pc_b0.05       |              0.3615 |                   0.0461 |                461.2684 |
| base  | ARP_Spoofing            |     45 | raw_b0.01      |              0.3482 |                   0.0137 |                137.2632 |
| base  | ARP_Spoofing            |     45 | raw_b0.05      |              0.6750 |                   0.0501 |                501.4365 |
| base  | ARP_Spoofing            |     45 | z_b0.01        |              0.1353 |                   0.0102 |                101.6174 |
| base  | ARP_Spoofing            |     45 | z_b0.05        |              0.3418 |                   0.0469 |                468.9828 |
| base  | ARP_Spoofing            |     45 | pc_b0.01       |              0.4986 |                   0.0137 |                136.9972 |
| base  | ARP_Spoofing            |     45 | pc_b0.05       |              0.6912 |                   0.0476 |                476.4312 |
| F2    | ARP_Spoofing            |     45 | raw_b0.01      |              0.1157 |                   0.0088 |                 87.5186 |
| F2    | ARP_Spoofing            |     45 | raw_b0.05      |              0.6784 |                   0.0443 |                443.4454 |
| F2    | ARP_Spoofing            |     45 | z_b0.01        |              0.0896 |                   0.0066 |                 65.9715 |
| F2    | ARP_Spoofing            |     45 | z_b0.05        |              0.3331 |                   0.0395 |                395.2969 |
| F2    | ARP_Spoofing            |     45 | pc_b0.01       |              0.4037 |                   0.0086 |                 85.6565 |
| F2    | ARP_Spoofing            |     45 | pc_b0.05       |              0.6912 |                   0.0426 |                425.6225 |
| G     | ARP_Spoofing            |     45 | raw_b0.01      |              0.5564 |                   0.0091 |                 90.7108 |
| G     | ARP_Spoofing            |     45 | raw_b0.05      |              0.7363 |                   0.0402 |                402.4793 |
| G     | ARP_Spoofing            |     45 | z_b0.01        |              0.2186 |                   0.0085 |                 85.1245 |
| G     | ARP_Spoofing            |     45 | z_b0.05        |              0.4072 |                   0.0397 |                396.6269 |
| G     | ARP_Spoofing            |     45 | pc_b0.01       |              0.4777 |                   0.0056 |                 55.8629 |
| G     | ARP_Spoofing            |     45 | pc_b0.05       |              0.7640 |                   0.0388 |                388.1145 |
| N     | ARP_Spoofing            |     45 | raw_b0.01      |              0.5246 |                   0.0164 |                164.3967 |
| N     | ARP_Spoofing            |     45 | raw_b0.05      |              0.7259 |                   0.0471 |                471.3769 |
| N     | ARP_Spoofing            |     45 | z_b0.01        |              0.1897 |                   0.0143 |                143.1156 |
| N     | ARP_Spoofing            |     45 | z_b0.05        |              0.3887 |                   0.0451 |                450.6278 |
| N     | ARP_Spoofing            |     45 | pc_b0.01       |              0.5390 |                   0.0153 |                152.6921 |
| N     | ARP_Spoofing            |     45 | pc_b0.05       |              0.7403 |                   0.0458 |                458.3422 |
| P     | ARP_Spoofing            |     45 | raw_b0.01      |              0.4228 |                   0.0084 |                 83.7944 |
| P     | ARP_Spoofing            |     45 | raw_b0.05      |              0.7039 |                   0.0504 |                504.3626 |
| P     | ARP_Spoofing            |     45 | z_b0.01        |              0.1434 |                   0.0097 |                 97.3611 |
| P     | ARP_Spoofing            |     45 | z_b0.05        |              0.3557 |                   0.0497 |                496.6482 |
| P     | ARP_Spoofing            |     45 | pc_b0.01       |              0.4442 |                   0.0065 |                 65.4395 |
| P     | ARP_Spoofing            |     45 | pc_b0.05       |              0.7172 |                   0.0482 |                482.2835 |
| base  | ARP_Spoofing            |     46 | raw_b0.01      |              0.3117 |                   0.0082 |                 81.6663 |
| base  | ARP_Spoofing            |     46 | raw_b0.05      |              0.5541 |                   0.0513 |                513.1411 |
| base  | ARP_Spoofing            |     46 | z_b0.01        |              0.2701 |                   0.0086 |                 85.9225 |
| base  | ARP_Spoofing            |     46 | z_b0.05        |              0.4910 |                   0.0481 |                480.9534 |
| base  | ARP_Spoofing            |     46 | pc_b0.01       |              0.3973 |                   0.0059 |                 58.7891 |
| base  | ARP_Spoofing            |     46 | pc_b0.05       |              0.6356 |                   0.0445 |                444.7755 |
| F2    | ARP_Spoofing            |     46 | raw_b0.01      |              0.1949 |                   0.0181 |                180.6235 |
| F2    | ARP_Spoofing            |     46 | raw_b0.05      |              0.4355 |                   0.0590 |                590.2852 |
| F2    | ARP_Spoofing            |     46 | z_b0.01        |              0.1758 |                   0.0143 |                143.3816 |
| F2    | ARP_Spoofing            |     46 | z_b0.05        |              0.3973 |                   0.0578 |                577.5165 |
| F2    | ARP_Spoofing            |     46 | pc_b0.01       |              0.2678 |                   0.0194 |                194.1903 |
| F2    | ARP_Spoofing            |     46 | pc_b0.05       |              0.5830 |                   0.0512 |                512.0770 |
| G     | ARP_Spoofing            |     46 | raw_b0.01      |              0.2516 |                   0.0180 |                179.8255 |
| G     | ARP_Spoofing            |     46 | raw_b0.05      |              0.4274 |                   0.0352 |                351.9366 |
| G     | ARP_Spoofing            |     46 | z_b0.01        |              0.1845 |                   0.0169 |                169.4509 |
| G     | ARP_Spoofing            |     46 | z_b0.05        |              0.2782 |                   0.0353 |                352.7346 |
| G     | ARP_Spoofing            |     46 | pc_b0.01       |              0.4870 |                   0.0075 |                 75.2820 |
| G     | ARP_Spoofing            |     46 | pc_b0.05       |              0.7201 |                   0.0310 |                309.9064 |
| N     | ARP_Spoofing            |     46 | raw_b0.01      |              0.2389 |                   0.0212 |                211.7472 |
| N     | ARP_Spoofing            |     46 | raw_b0.05      |              0.4847 |                   0.0687 |                687.1143 |
| N     | ARP_Spoofing            |     46 | z_b0.01        |              0.2076 |                   0.0145 |                144.9777 |
| N     | ARP_Spoofing            |     46 | z_b0.05        |              0.4459 |                   0.0667 |                667.4292 |
| N     | ARP_Spoofing            |     46 | pc_b0.01       |              0.3482 |                   0.0201 |                200.8406 |
| N     | ARP_Spoofing            |     46 | pc_b0.05       |              0.7762 |                   0.0670 |                670.3554 |
| P     | ARP_Spoofing            |     46 | raw_b0.01      |              0.2869 |                   0.0104 |                104.0115 |
| P     | ARP_Spoofing            |     46 | raw_b0.05      |              0.5159 |                   0.0408 |                408.3316 |
| P     | ARP_Spoofing            |     46 | z_b0.01        |              0.2516 |                   0.0116 |                115.7161 |
| P     | ARP_Spoofing            |     46 | z_b0.05        |              0.4124 |                   0.0419 |                418.7061 |
| P     | ARP_Spoofing            |     46 | pc_b0.01       |              0.2898 |                   0.0066 |                 65.7055 |
| P     | ARP_Spoofing            |     46 | pc_b0.05       |              0.7501 |                   0.0374 |                374.2818 |
| base  | MQTT-DDoS-Publish_Flood |     42 | raw_b0.01      |              0.0005 |                   0.0097 |                 96.8291 |
| base  | MQTT-DDoS-Publish_Flood |     42 | raw_b0.05      |              0.0008 |                   0.0522 |                522.1856 |
| base  | MQTT-DDoS-Publish_Flood |     42 | z_b0.01        |              0.0659 |                   0.0094 |                 93.6369 |
| base  | MQTT-DDoS-Publish_Flood |     42 | z_b0.05        |              0.0942 |                   0.0537 |                536.8163 |
| base  | MQTT-DDoS-Publish_Flood |     42 | pc_b0.01       |              0.0021 |                   0.0106 |                106.1396 |
| base  | MQTT-DDoS-Publish_Flood |     42 | pc_b0.05       |              0.0030 |                   0.0536 |                535.7523 |
| F2    | MQTT-DDoS-Publish_Flood |     42 | raw_b0.01      |              0.0018 |                   0.0078 |                 78.2081 |
| F2    | MQTT-DDoS-Publish_Flood |     42 | raw_b0.05      |              0.0021 |                   0.0390 |                389.7106 |
| F2    | MQTT-DDoS-Publish_Flood |     42 | z_b0.01        |              0.1971 |                   0.0077 |                 76.8781 |
| F2    | MQTT-DDoS-Publish_Flood |     42 | z_b0.05        |              0.2420 |                   0.0377 |                376.6759 |
| F2    | MQTT-DDoS-Publish_Flood |     42 | pc_b0.01       |              0.0032 |                   0.0075 |                 75.0160 |
| F2    | MQTT-DDoS-Publish_Flood |     42 | pc_b0.05       |              0.0052 |                   0.0387 |                387.0504 |
| G     | MQTT-DDoS-Publish_Flood |     42 | raw_b0.01      |              0.0000 |                   0.0105 |                104.5435 |
| G     | MQTT-DDoS-Publish_Flood |     42 | raw_b0.05      |              0.0001 |                   0.0394 |                393.7008 |
| G     | MQTT-DDoS-Publish_Flood |     42 | z_b0.01        |              0.1620 |                   0.0093 |                 93.3709 |
| G     | MQTT-DDoS-Publish_Flood |     42 | z_b0.05        |              0.2182 |                   0.0379 |                379.0700 |
| G     | MQTT-DDoS-Publish_Flood |     42 | pc_b0.01       |              0.0001 |                   0.0069 |                 68.6316 |
| G     | MQTT-DDoS-Publish_Flood |     42 | pc_b0.05       |              0.0001 |                   0.0356 |                355.6608 |
| N     | MQTT-DDoS-Publish_Flood |     42 | raw_b0.01      |              0.0004 |                   0.0087 |                 86.9866 |
| N     | MQTT-DDoS-Publish_Flood |     42 | raw_b0.05      |              0.0007 |                   0.0497 |                496.9142 |
| N     | MQTT-DDoS-Publish_Flood |     42 | z_b0.01        |              0.0451 |                   0.0082 |                 82.4644 |
| N     | MQTT-DDoS-Publish_Flood |     42 | z_b0.05        |              0.0799 |                   0.0497 |                497.1803 |
| N     | MQTT-DDoS-Publish_Flood |     42 | pc_b0.01       |              0.0027 |                   0.0077 |                 76.8781 |
| N     | MQTT-DDoS-Publish_Flood |     42 | pc_b0.05       |              0.0037 |                   0.0512 |                512.3431 |
| P     | MQTT-DDoS-Publish_Flood |     42 | raw_b0.01      |              0.0000 |                   0.0084 |                 84.3265 |
| P     | MQTT-DDoS-Publish_Flood |     42 | raw_b0.05      |              0.0000 |                   0.0436 |                435.7310 |
| P     | MQTT-DDoS-Publish_Flood |     42 | z_b0.01        |              0.1587 |                   0.0084 |                 83.5284 |
| P     | MQTT-DDoS-Publish_Flood |     42 | z_b0.05        |              0.2556 |                   0.0429 |                428.8146 |
| P     | MQTT-DDoS-Publish_Flood |     42 | pc_b0.01       |              0.0001 |                   0.0048 |                 48.4146 |
| P     | MQTT-DDoS-Publish_Flood |     42 | pc_b0.05       |              0.0002 |                   0.0453 |                453.0219 |
| base  | MQTT-DDoS-Publish_Flood |     43 | raw_b0.01      |              0.0007 |                   0.0085 |                 84.8585 |
| base  | MQTT-DDoS-Publish_Flood |     43 | raw_b0.05      |              0.0007 |                   0.0622 |                621.9408 |
| base  | MQTT-DDoS-Publish_Flood |     43 | z_b0.01        |              0.1113 |                   0.0080 |                 80.3362 |
| base  | MQTT-DDoS-Publish_Flood |     43 | z_b0.05        |              0.1751 |                   0.0582 |                581.7727 |
| base  | MQTT-DDoS-Publish_Flood |     43 | pc_b0.01       |              0.0014 |                   0.0112 |                111.9919 |
| base  | MQTT-DDoS-Publish_Flood |     43 | pc_b0.05       |              0.0015 |                   0.0601 |                601.1917 |
| F2    | MQTT-DDoS-Publish_Flood |     43 | raw_b0.01      |              0.0065 |                   0.0096 |                 96.0311 |
| F2    | MQTT-DDoS-Publish_Flood |     43 | raw_b0.05      |              0.0083 |                   0.0605 |                605.1820 |
| F2    | MQTT-DDoS-Publish_Flood |     43 | z_b0.01        |              0.1039 |                   0.0090 |                 89.9127 |
| F2    | MQTT-DDoS-Publish_Flood |     43 | z_b0.05        |              0.1470 |                   0.0588 |                588.1571 |
| F2    | MQTT-DDoS-Publish_Flood |     43 | pc_b0.01       |              0.0139 |                   0.0113 |                113.3220 |
| F2    | MQTT-DDoS-Publish_Flood |     43 | pc_b0.05       |              0.0154 |                   0.0566 |                566.3439 |
| G     | MQTT-DDoS-Publish_Flood |     43 | raw_b0.01      |              0.0000 |                   0.0138 |                138.0613 |
| G     | MQTT-DDoS-Publish_Flood |     43 | raw_b0.05      |              0.0000 |                   0.0387 |                386.5184 |
| G     | MQTT-DDoS-Publish_Flood |     43 | z_b0.01        |              0.0305 |                   0.0140 |                139.6574 |
| G     | MQTT-DDoS-Publish_Flood |     43 | z_b0.05        |              0.0358 |                   0.0358 |                357.7889 |
| G     | MQTT-DDoS-Publish_Flood |     43 | pc_b0.01       |              0.0000 |                   0.0092 |                 92.3069 |
| G     | MQTT-DDoS-Publish_Flood |     43 | pc_b0.05       |              0.0001 |                   0.0320 |                319.7489 |
| N     | MQTT-DDoS-Publish_Flood |     43 | raw_b0.01      |              0.0014 |                   0.0116 |                115.9821 |
| N     | MQTT-DDoS-Publish_Flood |     43 | raw_b0.05      |              0.0015 |                   0.0538 |                538.1464 |
| N     | MQTT-DDoS-Publish_Flood |     43 | z_b0.01        |              0.0994 |                   0.0117 |                117.3122 |
| N     | MQTT-DDoS-Publish_Flood |     43 | z_b0.05        |              0.1313 |                   0.0514 |                513.6731 |
| N     | MQTT-DDoS-Publish_Flood |     43 | pc_b0.01       |              0.0027 |                   0.0087 |                 87.2526 |
| N     | MQTT-DDoS-Publish_Flood |     43 | pc_b0.05       |              0.0037 |                   0.0545 |                544.7968 |
| P     | MQTT-DDoS-Publish_Flood |     43 | raw_b0.01      |              0.0000 |                   0.0081 |                 81.1343 |
| P     | MQTT-DDoS-Publish_Flood |     43 | raw_b0.05      |              0.0000 |                   0.0342 |                341.8280 |
| P     | MQTT-DDoS-Publish_Flood |     43 | z_b0.01        |              0.0279 |                   0.0083 |                 82.9964 |
| P     | MQTT-DDoS-Publish_Flood |     43 | z_b0.05        |              0.0373 |                   0.0332 |                332.2515 |
| P     | MQTT-DDoS-Publish_Flood |     43 | pc_b0.01       |              0.0001 |                   0.0054 |                 54.0009 |
| P     | MQTT-DDoS-Publish_Flood |     43 | pc_b0.05       |              0.0002 |                   0.0185 |                184.6137 |
| base  | MQTT-DDoS-Publish_Flood |     44 | raw_b0.01      |              0.0144 |                   0.0058 |                 58.2571 |
| base  | MQTT-DDoS-Publish_Flood |     44 | raw_b0.05      |              0.0240 |                   0.0571 |                570.6001 |
| base  | MQTT-DDoS-Publish_Flood |     44 | z_b0.01        |              0.0605 |                   0.0053 |                 53.2028 |
| base  | MQTT-DDoS-Publish_Flood |     44 | z_b0.05        |              0.1236 |                   0.0586 |                586.0289 |
| base  | MQTT-DDoS-Publish_Flood |     44 | pc_b0.01       |              0.0186 |                   0.0056 |                 56.3950 |
| base  | MQTT-DDoS-Publish_Flood |     44 | pc_b0.05       |              0.0362 |                   0.0819 |                819.0572 |
| F2    | MQTT-DDoS-Publish_Flood |     44 | raw_b0.01      |              0.0121 |                   0.0068 |                 68.3656 |
| F2    | MQTT-DDoS-Publish_Flood |     44 | raw_b0.05      |              0.0183 |                   0.0683 |                683.1241 |
| F2    | MQTT-DDoS-Publish_Flood |     44 | z_b0.01        |              0.0625 |                   0.0070 |                 70.2277 |
| F2    | MQTT-DDoS-Publish_Flood |     44 | z_b0.05        |              0.1186 |                   0.0738 |                738.1890 |
| F2    | MQTT-DDoS-Publish_Flood |     44 | pc_b0.01       |              0.0139 |                   0.0205 |                204.8308 |
| F2    | MQTT-DDoS-Publish_Flood |     44 | pc_b0.05       |              0.0274 |                   0.1630 |               1630.1341 |
| G     | MQTT-DDoS-Publish_Flood |     44 | raw_b0.01      |              0.0011 |                   0.0088 |                 88.3167 |
| G     | MQTT-DDoS-Publish_Flood |     44 | raw_b0.05      |              0.0017 |                   0.0465 |                464.7265 |
| G     | MQTT-DDoS-Publish_Flood |     44 | z_b0.01        |              0.1612 |                   0.0091 |                 91.2428 |
| G     | MQTT-DDoS-Publish_Flood |     44 | z_b0.05        |              0.2638 |                   0.0437 |                436.5290 |
| G     | MQTT-DDoS-Publish_Flood |     44 | pc_b0.01       |              0.0014 |                   0.0045 |                 44.6904 |
| G     | MQTT-DDoS-Publish_Flood |     44 | pc_b0.05       |              0.0040 |                   0.0539 |                539.4765 |
| N     | MQTT-DDoS-Publish_Flood |     44 | raw_b0.01      |              0.0230 |                   0.0092 |                 92.0409 |
| N     | MQTT-DDoS-Publish_Flood |     44 | raw_b0.05      |              0.0306 |                   0.0620 |                619.5467 |
| N     | MQTT-DDoS-Publish_Flood |     44 | z_b0.01        |              0.0662 |                   0.0083 |                 83.2624 |
| N     | MQTT-DDoS-Publish_Flood |     44 | z_b0.05        |              0.1308 |                   0.0686 |                686.0502 |
| N     | MQTT-DDoS-Publish_Flood |     44 | pc_b0.01       |              0.0288 |                   0.0290 |                289.9553 |
| N     | MQTT-DDoS-Publish_Flood |     44 | pc_b0.05       |              0.0408 |                   0.1151 |               1151.0428 |
| P     | MQTT-DDoS-Publish_Flood |     44 | raw_b0.01      |              0.0007 |                   0.0037 |                 37.2420 |
| P     | MQTT-DDoS-Publish_Flood |     44 | raw_b0.05      |              0.0013 |                   0.0378 |                378.0060 |
| P     | MQTT-DDoS-Publish_Flood |     44 | z_b0.01        |              0.1484 |                   0.0055 |                 55.3309 |
| P     | MQTT-DDoS-Publish_Flood |     44 | z_b0.05        |              0.2520 |                   0.0606 |                605.9800 |
| P     | MQTT-DDoS-Publish_Flood |     44 | pc_b0.01       |              0.0002 |                   0.0033 |                 32.9857 |
| P     | MQTT-DDoS-Publish_Flood |     44 | pc_b0.05       |              0.0039 |                   0.1279 |               1278.9955 |
| base  | MQTT-DDoS-Publish_Flood |     45 | raw_b0.01      |              0.0054 |                   0.0070 |                 69.9617 |
| base  | MQTT-DDoS-Publish_Flood |     45 | raw_b0.05      |              0.0069 |                   0.0473 |                472.9730 |
| base  | MQTT-DDoS-Publish_Flood |     45 | z_b0.01        |              0.1199 |                   0.0066 |                 66.2375 |
| base  | MQTT-DDoS-Publish_Flood |     45 | z_b0.05        |              0.1733 |                   0.0456 |                455.6821 |
| base  | MQTT-DDoS-Publish_Flood |     45 | pc_b0.01       |              0.0085 |                   0.0076 |                 75.5480 |
| base  | MQTT-DDoS-Publish_Flood |     45 | pc_b0.05       |              0.0104 |                   0.0456 |                455.6821 |
| F2    | MQTT-DDoS-Publish_Flood |     45 | raw_b0.01      |              0.0093 |                   0.0168 |                168.1209 |
| F2    | MQTT-DDoS-Publish_Flood |     45 | raw_b0.05      |              0.0137 |                   0.0631 |                631.2513 |
| F2    | MQTT-DDoS-Publish_Flood |     45 | z_b0.01        |              0.0905 |                   0.0153 |                153.2241 |
| F2    | MQTT-DDoS-Publish_Flood |     45 | z_b0.05        |              0.2331 |                   0.0626 |                626.4631 |
| F2    | MQTT-DDoS-Publish_Flood |     45 | pc_b0.01       |              0.0087 |                   0.0188 |                187.5399 |
| F2    | MQTT-DDoS-Publish_Flood |     45 | pc_b0.05       |              0.0171 |                   0.1147 |               1146.5205 |
| G     | MQTT-DDoS-Publish_Flood |     45 | raw_b0.01      |              0.0063 |                   0.0085 |                 85.3905 |
| G     | MQTT-DDoS-Publish_Flood |     45 | raw_b0.05      |              0.0076 |                   0.0594 |                594.0094 |
| G     | MQTT-DDoS-Publish_Flood |     45 | z_b0.01        |              0.1591 |                   0.0083 |                 82.9964 |
| G     | MQTT-DDoS-Publish_Flood |     45 | z_b0.05        |              0.2678 |                   0.0581 |                580.9747 |
| G     | MQTT-DDoS-Publish_Flood |     45 | pc_b0.01       |              0.0077 |                   0.0122 |                122.1004 |
| G     | MQTT-DDoS-Publish_Flood |     45 | pc_b0.05       |              0.0086 |                   0.0572 |                571.6642 |
| N     | MQTT-DDoS-Publish_Flood |     45 | raw_b0.01      |              0.0073 |                   0.0060 |                 59.5871 |
| N     | MQTT-DDoS-Publish_Flood |     45 | raw_b0.05      |              0.0089 |                   0.0407 |                407.0015 |
| N     | MQTT-DDoS-Publish_Flood |     45 | z_b0.01        |              0.1267 |                   0.0067 |                 66.7695 |
| N     | MQTT-DDoS-Publish_Flood |     45 | z_b0.05        |              0.1843 |                   0.0405 |                405.4054 |
| N     | MQTT-DDoS-Publish_Flood |     45 | pc_b0.01       |              0.0082 |                   0.0062 |                 61.7153 |
| N     | MQTT-DDoS-Publish_Flood |     45 | pc_b0.05       |              0.0120 |                   0.0321 |                321.0790 |
| P     | MQTT-DDoS-Publish_Flood |     45 | raw_b0.01      |              0.0061 |                   0.0081 |                 80.6023 |
| P     | MQTT-DDoS-Publish_Flood |     45 | raw_b0.05      |              0.0068 |                   0.0441 |                441.0513 |
| P     | MQTT-DDoS-Publish_Flood |     45 | z_b0.01        |              0.1287 |                   0.0084 |                 83.5284 |
| P     | MQTT-DDoS-Publish_Flood |     45 | z_b0.05        |              0.2180 |                   0.0442 |                442.1153 |
| P     | MQTT-DDoS-Publish_Flood |     45 | pc_b0.01       |              0.0052 |                   0.0121 |                120.7704 |
| P     | MQTT-DDoS-Publish_Flood |     45 | pc_b0.05       |              0.0073 |                   0.0915 |                915.3543 |
| base  | MQTT-DDoS-Publish_Flood |     46 | raw_b0.01      |              0.0056 |                   0.0115 |                115.1841 |
| base  | MQTT-DDoS-Publish_Flood |     46 | raw_b0.05      |              0.0125 |                   0.0605 |                605.1820 |
| base  | MQTT-DDoS-Publish_Flood |     46 | z_b0.01        |              0.0802 |                   0.0111 |                110.6618 |
| base  | MQTT-DDoS-Publish_Flood |     46 | z_b0.05        |              0.1781 |                   0.0617 |                617.1526 |
| base  | MQTT-DDoS-Publish_Flood |     46 | pc_b0.01       |              0.0123 |                   0.0158 |                158.2784 |
| base  | MQTT-DDoS-Publish_Flood |     46 | pc_b0.05       |              0.0221 |                   0.0790 |                789.5297 |
| F2    | MQTT-DDoS-Publish_Flood |     46 | raw_b0.01      |              0.0083 |                   0.0079 |                 79.2722 |
| F2    | MQTT-DDoS-Publish_Flood |     46 | raw_b0.05      |              0.0144 |                   0.0539 |                538.9445 |
| F2    | MQTT-DDoS-Publish_Flood |     46 | z_b0.01        |              0.1405 |                   0.0119 |                119.4403 |
| F2    | MQTT-DDoS-Publish_Flood |     46 | z_b0.05        |              0.2552 |                   0.0559 |                558.6295 |
| F2    | MQTT-DDoS-Publish_Flood |     46 | pc_b0.01       |              0.0089 |                   0.0183 |                183.0177 |
| F2    | MQTT-DDoS-Publish_Flood |     46 | pc_b0.05       |              0.0182 |                   0.1019 |               1019.3658 |
| G     | MQTT-DDoS-Publish_Flood |     46 | raw_b0.01      |              0.0055 |                   0.0086 |                 85.6565 |
| G     | MQTT-DDoS-Publish_Flood |     46 | raw_b0.05      |              0.0085 |                   0.0406 |                405.9374 |
| G     | MQTT-DDoS-Publish_Flood |     46 | z_b0.01        |              0.1099 |                   0.0073 |                 73.4199 |
| G     | MQTT-DDoS-Publish_Flood |     46 | z_b0.05        |              0.1840 |                   0.0369 |                369.2275 |
| G     | MQTT-DDoS-Publish_Flood |     46 | pc_b0.01       |              0.0055 |                   0.0045 |                 44.9564 |
| G     | MQTT-DDoS-Publish_Flood |     46 | pc_b0.05       |              0.0106 |                   0.0399 |                399.2871 |
| N     | MQTT-DDoS-Publish_Flood |     46 | raw_b0.01      |              0.0085 |                   0.0192 |                192.0621 |
| N     | MQTT-DDoS-Publish_Flood |     46 | raw_b0.05      |              0.0135 |                   0.0718 |                717.9719 |
| N     | MQTT-DDoS-Publish_Flood |     46 | z_b0.01        |              0.1056 |                   0.0203 |                203.2347 |
| N     | MQTT-DDoS-Publish_Flood |     46 | z_b0.05        |              0.2106 |                   0.0769 |                769.3126 |
| N     | MQTT-DDoS-Publish_Flood |     46 | pc_b0.01       |              0.0150 |                   0.0244 |                244.4669 |
| N     | MQTT-DDoS-Publish_Flood |     46 | pc_b0.05       |              0.0232 |                   0.0979 |                979.4637 |
| P     | MQTT-DDoS-Publish_Flood |     46 | raw_b0.01      |              0.0030 |                   0.0077 |                 77.4101 |
| P     | MQTT-DDoS-Publish_Flood |     46 | raw_b0.05      |              0.0043 |                   0.0308 |                308.0443 |
| P     | MQTT-DDoS-Publish_Flood |     46 | z_b0.01        |              0.1101 |                   0.0116 |                115.7161 |
| P     | MQTT-DDoS-Publish_Flood |     46 | z_b0.05        |              0.1736 |                   0.0362 |                362.0451 |
| P     | MQTT-DDoS-Publish_Flood |     46 | pc_b0.01       |              0.0023 |                   0.0041 |                 40.9662 |
| P     | MQTT-DDoS-Publish_Flood |     46 | pc_b0.05       |              0.0056 |                   0.0950 |                949.9362 |
| base  | MQTT-Malformed_Data     |     42 | raw_b0.01      |              0.0976 |                   0.0143 |                142.8495 |
| base  | MQTT-Malformed_Data     |     42 | raw_b0.05      |              0.2367 |                   0.0589 |                589.4871 |
| base  | MQTT-Malformed_Data     |     42 | z_b0.01        |              0.1311 |                   0.0158 |                158.2784 |
| base  | MQTT-Malformed_Data     |     42 | z_b0.05        |              0.3256 |                   0.0605 |                605.4480 |
| base  | MQTT-Malformed_Data     |     42 | pc_b0.01       |              0.1888 |                   0.0150 |                150.2979 |
| base  | MQTT-Malformed_Data     |     42 | pc_b0.05       |              0.3891 |                   0.0607 |                606.5120 |
| F2    | MQTT-Malformed_Data     |     42 | raw_b0.01      |              0.1767 |                   0.0125 |                125.2926 |
| F2    | MQTT-Malformed_Data     |     42 | raw_b0.05      |              0.3043 |                   0.0538 |                538.4124 |
| F2    | MQTT-Malformed_Data     |     42 | z_b0.01        |              0.1755 |                   0.0110 |                109.5978 |
| F2    | MQTT-Malformed_Data     |     42 | z_b0.05        |              0.3689 |                   0.0550 |                550.1170 |
| F2    | MQTT-Malformed_Data     |     42 | pc_b0.01       |              0.2500 |                   0.0136 |                135.6672 |
| F2    | MQTT-Malformed_Data     |     42 | pc_b0.05       |              0.4434 |                   0.0513 |                512.6091 |
| G     | MQTT-Malformed_Data     |     42 | raw_b0.01      |              0.0693 |                   0.0103 |                102.6814 |
| G     | MQTT-Malformed_Data     |     42 | raw_b0.05      |              0.1824 |                   0.0394 |                393.7008 |
| G     | MQTT-Malformed_Data     |     42 | z_b0.01        |              0.1749 |                   0.0096 |                 95.7651 |
| G     | MQTT-Malformed_Data     |     42 | z_b0.05        |              0.3291 |                   0.0410 |                410.1937 |
| G     | MQTT-Malformed_Data     |     42 | pc_b0.01       |              0.2240 |                   0.0094 |                 93.6369 |
| G     | MQTT-Malformed_Data     |     42 | pc_b0.05       |              0.4527 |                   0.0400 |                400.3511 |
| N     | MQTT-Malformed_Data     |     42 | raw_b0.01      |              0.1992 |                   0.0130 |                129.5488 |
| N     | MQTT-Malformed_Data     |     42 | raw_b0.05      |              0.3539 |                   0.0491 |                491.3279 |
| N     | MQTT-Malformed_Data     |     42 | z_b0.01        |              0.2488 |                   0.0134 |                133.5391 |
| N     | MQTT-Malformed_Data     |     42 | z_b0.05        |              0.4446 |                   0.0514 |                514.4712 |
| N     | MQTT-Malformed_Data     |     42 | pc_b0.01       |              0.3170 |                   0.0135 |                134.6031 |
| N     | MQTT-Malformed_Data     |     42 | pc_b0.05       |              0.5606 |                   0.0539 |                538.6784 |
| P     | MQTT-Malformed_Data     |     42 | raw_b0.01      |              0.2102 |                   0.0172 |                171.8451 |
| P     | MQTT-Malformed_Data     |     42 | raw_b0.05      |              0.3106 |                   0.0583 |                583.1028 |
| P     | MQTT-Malformed_Data     |     42 | z_b0.01        |              0.2165 |                   0.0135 |                135.1351 |
| P     | MQTT-Malformed_Data     |     42 | z_b0.05        |              0.3251 |                   0.0576 |                575.6544 |
| P     | MQTT-Malformed_Data     |     42 | pc_b0.01       |              0.3337 |                   0.0088 |                 88.0506 |
| P     | MQTT-Malformed_Data     |     42 | pc_b0.05       |              0.5953 |                   0.0555 |                555.1713 |
| base  | MQTT-Malformed_Data     |     43 | raw_b0.01      |              0.0878 |                   0.0130 |                129.5488 |
| base  | MQTT-Malformed_Data     |     43 | raw_b0.05      |              0.2096 |                   0.0542 |                541.6046 |
| base  | MQTT-Malformed_Data     |     43 | z_b0.01        |              0.0687 |                   0.0128 |                127.9528 |
| base  | MQTT-Malformed_Data     |     43 | z_b0.05        |              0.2177 |                   0.0489 |                489.4658 |
| base  | MQTT-Malformed_Data     |     43 | pc_b0.01       |              0.2483 |                   0.0101 |                100.8193 |
| base  | MQTT-Malformed_Data     |     43 | pc_b0.05       |              0.3920 |                   0.0456 |                456.4801 |
| F2    | MQTT-Malformed_Data     |     43 | raw_b0.01      |              0.1824 |                   0.0107 |                107.4697 |
| F2    | MQTT-Malformed_Data     |     43 | raw_b0.05      |              0.3147 |                   0.0508 |                508.0868 |
| F2    | MQTT-Malformed_Data     |     43 | z_b0.01        |              0.1443 |                   0.0108 |                108.2677 |
| F2    | MQTT-Malformed_Data     |     43 | z_b0.05        |              0.3025 |                   0.0594 |                594.2754 |
| F2    | MQTT-Malformed_Data     |     43 | pc_b0.01       |              0.2910 |                   0.0105 |                105.0755 |
| F2    | MQTT-Malformed_Data     |     43 | pc_b0.05       |              0.4688 |                   0.0753 |                753.0858 |
| G     | MQTT-Malformed_Data     |     43 | raw_b0.01      |              0.0982 |                   0.0092 |                 92.3069 |
| G     | MQTT-Malformed_Data     |     43 | raw_b0.05      |              0.1911 |                   0.0359 |                358.8529 |
| G     | MQTT-Malformed_Data     |     43 | z_b0.01        |              0.1322 |                   0.0081 |                 81.4003 |
| G     | MQTT-Malformed_Data     |     43 | z_b0.05        |              0.2529 |                   0.0356 |                356.1928 |
| G     | MQTT-Malformed_Data     |     43 | pc_b0.01       |              0.2015 |                   0.0067 |                 67.0355 |
| G     | MQTT-Malformed_Data     |     43 | pc_b0.05       |              0.3712 |                   0.0301 |                300.5959 |
| N     | MQTT-Malformed_Data     |     43 | raw_b0.01      |              0.1767 |                   0.0112 |                111.7259 |
| N     | MQTT-Malformed_Data     |     43 | raw_b0.05      |              0.3100 |                   0.0504 |                504.0966 |
| N     | MQTT-Malformed_Data     |     43 | z_b0.01        |              0.1570 |                   0.0109 |                109.0658 |
| N     | MQTT-Malformed_Data     |     43 | z_b0.05        |              0.3002 |                   0.0511 |                511.2790 |
| N     | MQTT-Malformed_Data     |     43 | pc_b0.01       |              0.3066 |                   0.0126 |                125.8246 |
| N     | MQTT-Malformed_Data     |     43 | pc_b0.05       |              0.4400 |                   0.0519 |                518.7274 |
| P     | MQTT-Malformed_Data     |     43 | raw_b0.01      |              0.1651 |                   0.0077 |                 76.8781 |
| P     | MQTT-Malformed_Data     |     43 | raw_b0.05      |              0.2997 |                   0.0284 |                284.3690 |
| P     | MQTT-Malformed_Data     |     43 | z_b0.01        |              0.1588 |                   0.0070 |                 69.9617 |
| P     | MQTT-Malformed_Data     |     43 | z_b0.05        |              0.2870 |                   0.0277 |                277.4526 |
| P     | MQTT-Malformed_Data     |     43 | pc_b0.01       |              0.1882 |                   0.0049 |                 48.6806 |
| P     | MQTT-Malformed_Data     |     43 | pc_b0.05       |              0.4117 |                   0.0712 |                712.1196 |
| base  | MQTT-Malformed_Data     |     44 | raw_b0.01      |              0.0566 |                   0.0107 |                107.2037 |
| base  | MQTT-Malformed_Data     |     44 | raw_b0.05      |              0.1420 |                   0.0502 |                501.7025 |
| base  | MQTT-Malformed_Data     |     44 | z_b0.01        |              0.0982 |                   0.0220 |                219.9936 |
| base  | MQTT-Malformed_Data     |     44 | z_b0.05        |              0.1871 |                   0.0661 |                660.5129 |
| base  | MQTT-Malformed_Data     |     44 | pc_b0.01       |              0.1415 |                   0.0141 |                140.7214 |
| base  | MQTT-Malformed_Data     |     44 | pc_b0.05       |              0.2413 |                   0.0568 |                567.6740 |
| F2    | MQTT-Malformed_Data     |     44 | raw_b0.01      |              0.1005 |                   0.0220 |                219.9936 |
| F2    | MQTT-Malformed_Data     |     44 | raw_b0.05      |              0.1900 |                   0.0537 |                536.8163 |
| F2    | MQTT-Malformed_Data     |     44 | z_b0.01        |              0.1224 |                   0.0204 |                204.2988 |
| F2    | MQTT-Malformed_Data     |     44 | z_b0.05        |              0.2165 |                   0.0556 |                555.7033 |
| F2    | MQTT-Malformed_Data     |     44 | pc_b0.01       |              0.1212 |                   0.0238 |                238.3486 |
| F2    | MQTT-Malformed_Data     |     44 | pc_b0.05       |              0.3239 |                   0.0632 |                631.7834 |
| G     | MQTT-Malformed_Data     |     44 | raw_b0.01      |              0.0883 |                   0.0033 |                 32.9857 |
| G     | MQTT-Malformed_Data     |     44 | raw_b0.05      |              0.3349 |                   0.0298 |                298.2017 |
| G     | MQTT-Malformed_Data     |     44 | z_b0.01        |              0.0502 |                   0.0139 |                139.1253 |
| G     | MQTT-Malformed_Data     |     44 | z_b0.05        |              0.3915 |                   0.0430 |                430.1447 |
| G     | MQTT-Malformed_Data     |     44 | pc_b0.01       |              0.1236 |                   0.0033 |                 32.7197 |
| G     | MQTT-Malformed_Data     |     44 | pc_b0.05       |              0.7067 |                   0.0315 |                315.2266 |
| N     | MQTT-Malformed_Data     |     44 | raw_b0.01      |              0.1161 |                   0.0333 |                332.5176 |
| N     | MQTT-Malformed_Data     |     44 | raw_b0.05      |              0.2021 |                   0.0807 |                806.5546 |
| N     | MQTT-Malformed_Data     |     44 | z_b0.01        |              0.1149 |                   0.0471 |                470.8449 |
| N     | MQTT-Malformed_Data     |     44 | z_b0.05        |              0.2200 |                   0.0941 |                941.1577 |
| N     | MQTT-Malformed_Data     |     44 | pc_b0.01       |              0.2338 |                   0.0390 |                389.9766 |
| N     | MQTT-Malformed_Data     |     44 | pc_b0.05       |              0.3857 |                   0.0957 |                957.3845 |
| P     | MQTT-Malformed_Data     |     44 | raw_b0.01      |              0.0889 |                   0.0035 |                 35.1139 |
| P     | MQTT-Malformed_Data     |     44 | raw_b0.05      |              0.3176 |                   0.0226 |                225.8459 |
| P     | MQTT-Malformed_Data     |     44 | z_b0.01        |              0.1057 |                   0.0343 |                342.8921 |
| P     | MQTT-Malformed_Data     |     44 | z_b0.05        |              0.3406 |                   0.0545 |                544.7968 |
| P     | MQTT-Malformed_Data     |     44 | pc_b0.01       |              0.1391 |                   0.0056 |                 55.5969 |
| P     | MQTT-Malformed_Data     |     44 | pc_b0.05       |              0.4590 |                   0.0262 |                261.7578 |
| base  | MQTT-Malformed_Data     |     45 | raw_b0.01      |              0.2408 |                   0.0225 |                224.7819 |
| base  | MQTT-Malformed_Data     |     45 | raw_b0.05      |              0.4001 |                   0.0770 |                769.8446 |
| base  | MQTT-Malformed_Data     |     45 | z_b0.01        |              0.2015 |                   0.0222 |                221.8557 |
| base  | MQTT-Malformed_Data     |     45 | z_b0.05        |              0.3476 |                   0.0728 |                728.3465 |
| base  | MQTT-Malformed_Data     |     45 | pc_b0.01       |              0.2708 |                   0.0284 |                283.8370 |
| base  | MQTT-Malformed_Data     |     45 | pc_b0.05       |              0.5497 |                   0.0921 |                920.6746 |
| F2    | MQTT-Malformed_Data     |     45 | raw_b0.01      |              0.3129 |                   0.0328 |                328.2613 |
| F2    | MQTT-Malformed_Data     |     45 | raw_b0.05      |              0.5537 |                   0.0912 |                912.1622 |
| F2    | MQTT-Malformed_Data     |     45 | z_b0.01        |              0.2182 |                   0.0297 |                296.6057 |
| F2    | MQTT-Malformed_Data     |     45 | z_b0.05        |              0.4919 |                   0.0926 |                925.9949 |
| F2    | MQTT-Malformed_Data     |     45 | pc_b0.01       |              0.3210 |                   0.0392 |                391.5727 |
| F2    | MQTT-Malformed_Data     |     45 | pc_b0.05       |              0.6570 |                   0.1166 |               1165.9396 |
| G     | MQTT-Malformed_Data     |     45 | raw_b0.01      |              0.2304 |                   0.0200 |                200.3086 |
| G     | MQTT-Malformed_Data     |     45 | raw_b0.05      |              0.3730 |                   0.0632 |                632.0494 |
| G     | MQTT-Malformed_Data     |     45 | z_b0.01        |              0.1611 |                   0.0180 |                180.0915 |
| G     | MQTT-Malformed_Data     |     45 | z_b0.05        |              0.2997 |                   0.0621 |                620.8768 |
| G     | MQTT-Malformed_Data     |     45 | pc_b0.01       |              0.3857 |                   0.0235 |                235.4224 |
| G     | MQTT-Malformed_Data     |     45 | pc_b0.05       |              0.5739 |                   0.0762 |                762.1302 |
| N     | MQTT-Malformed_Data     |     45 | raw_b0.01      |              0.2130 |                   0.0249 |                248.7231 |
| N     | MQTT-Malformed_Data     |     45 | raw_b0.05      |              0.3736 |                   0.0767 |                766.9185 |
| N     | MQTT-Malformed_Data     |     45 | z_b0.01        |              0.1703 |                   0.0220 |                219.7276 |
| N     | MQTT-Malformed_Data     |     45 | z_b0.05        |              0.3210 |                   0.0721 |                720.6320 |
| N     | MQTT-Malformed_Data     |     45 | pc_b0.01       |              0.2338 |                   0.0280 |                279.8468 |
| N     | MQTT-Malformed_Data     |     45 | pc_b0.05       |              0.5508 |                   0.0946 |                945.9459 |
| P     | MQTT-Malformed_Data     |     45 | raw_b0.01      |              0.2725 |                   0.0242 |                242.3388 |
| P     | MQTT-Malformed_Data     |     45 | raw_b0.05      |              0.4330 |                   0.0663 |                663.1730 |
| P     | MQTT-Malformed_Data     |     45 | z_b0.01        |              0.1807 |                   0.0205 |                204.5648 |
| P     | MQTT-Malformed_Data     |     45 | z_b0.05        |              0.3331 |                   0.0659 |                659.4488 |
| P     | MQTT-Malformed_Data     |     45 | pc_b0.01       |              0.3799 |                   0.0237 |                236.7525 |
| P     | MQTT-Malformed_Data     |     45 | pc_b0.05       |              0.6074 |                   0.0887 |                886.8908 |
| base  | MQTT-Malformed_Data     |     46 | raw_b0.01      |              0.2714 |                   0.0131 |                131.1449 |
| base  | MQTT-Malformed_Data     |     46 | raw_b0.05      |              0.4434 |                   0.0539 |                538.6784 |
| base  | MQTT-Malformed_Data     |     46 | z_b0.01        |              0.2390 |                   0.0143 |                143.1156 |
| base  | MQTT-Malformed_Data     |     46 | z_b0.05        |              0.4122 |                   0.0538 |                538.1464 |
| base  | MQTT-Malformed_Data     |     46 | pc_b0.01       |              0.3724 |                   0.0169 |                168.9189 |
| base  | MQTT-Malformed_Data     |     46 | pc_b0.05       |              0.6316 |                   0.0689 |                688.9764 |
| F2    | MQTT-Malformed_Data     |     46 | raw_b0.01      |              0.2962 |                   0.0098 |                 98.1592 |
| F2    | MQTT-Malformed_Data     |     46 | raw_b0.05      |              0.5104 |                   0.0489 |                488.9338 |
| F2    | MQTT-Malformed_Data     |     46 | z_b0.01        |              0.2009 |                   0.0096 |                 95.7651 |
| F2    | MQTT-Malformed_Data     |     46 | z_b0.05        |              0.4792 |                   0.0576 |                575.6544 |
| F2    | MQTT-Malformed_Data     |     46 | pc_b0.01       |              0.4440 |                   0.0221 |                221.0577 |
| F2    | MQTT-Malformed_Data     |     46 | pc_b0.05       |              0.7321 |                   0.0877 |                876.5163 |
| G     | MQTT-Malformed_Data     |     46 | raw_b0.01      |              0.3124 |                   0.0085 |                 84.5925 |
| G     | MQTT-Malformed_Data     |     46 | raw_b0.05      |              0.4769 |                   0.0456 |                456.4801 |
| G     | MQTT-Malformed_Data     |     46 | z_b0.01        |              0.2558 |                   0.0123 |                122.6325 |
| G     | MQTT-Malformed_Data     |     46 | z_b0.05        |              0.4804 |                   0.0483 |                482.5495 |
| G     | MQTT-Malformed_Data     |     46 | pc_b0.01       |              0.4463 |                   0.0075 |                 75.0160 |
| G     | MQTT-Malformed_Data     |     46 | pc_b0.05       |              0.7079 |                   0.0434 |                433.6029 |
| N     | MQTT-Malformed_Data     |     46 | raw_b0.01      |              0.3326 |                   0.0136 |                135.6672 |
| N     | MQTT-Malformed_Data     |     46 | raw_b0.05      |              0.4931 |                   0.0449 |                448.7657 |
| N     | MQTT-Malformed_Data     |     46 | z_b0.01        |              0.2581 |                   0.0134 |                134.3371 |
| N     | MQTT-Malformed_Data     |     46 | z_b0.05        |              0.4515 |                   0.0512 |                512.3431 |
| N     | MQTT-Malformed_Data     |     46 | pc_b0.01       |              0.3926 |                   0.0152 |                152.4260 |
| N     | MQTT-Malformed_Data     |     46 | pc_b0.05       |              0.6992 |                   0.0726 |                725.6863 |
| P     | MQTT-Malformed_Data     |     46 | raw_b0.01      |              0.2581 |                   0.0094 |                 93.6369 |
| P     | MQTT-Malformed_Data     |     46 | raw_b0.05      |              0.4833 |                   0.0384 |                384.3903 |
| P     | MQTT-Malformed_Data     |     46 | z_b0.01        |              0.2044 |                   0.0163 |                163.0666 |
| P     | MQTT-Malformed_Data     |     46 | z_b0.05        |              0.4509 |                   0.0502 |                502.2345 |
| P     | MQTT-Malformed_Data     |     46 | pc_b0.01       |              0.3880 |                   0.0116 |                115.9821 |
| P     | MQTT-Malformed_Data     |     46 | pc_b0.05       |              0.6513 |                   0.0688 |                687.9123 |
| base  | Recon-VulScan           |     42 | raw_b0.01      |              0.1398 |                   0.0314 |                314.1626 |
| base  | Recon-VulScan           |     42 | raw_b0.05      |              0.3425 |                   0.0773 |                773.3028 |
| base  | Recon-VulScan           |     42 | z_b0.01        |              0.1073 |                   0.0546 |                546.1268 |
| base  | Recon-VulScan           |     42 | z_b0.05        |              0.3514 |                   0.1080 |               1080.2830 |
| base  | Recon-VulScan           |     42 | pc_b0.01       |              0.1614 |                   0.0435 |                434.6670 |
| base  | Recon-VulScan           |     42 | pc_b0.05       |              0.4488 |                   0.1003 |               1003.4050 |
| F2    | Recon-VulScan           |     42 | raw_b0.01      |              0.1703 |                   0.0143 |                143.3816 |
| F2    | Recon-VulScan           |     42 | raw_b0.05      |              0.3514 |                   0.0532 |                531.7621 |
| F2    | Recon-VulScan           |     42 | z_b0.01        |              0.1407 |                   0.0174 |                174.2392 |
| F2    | Recon-VulScan           |     42 | z_b0.05        |              0.3494 |                   0.0654 |                654.1285 |
| F2    | Recon-VulScan           |     42 | pc_b0.01       |              0.2244 |                   0.0216 |                216.0034 |
| F2    | Recon-VulScan           |     42 | pc_b0.05       |              0.4626 |                   0.0768 |                767.9825 |
| G     | Recon-VulScan           |     42 | raw_b0.01      |              0.1526 |                   0.0052 |                 51.6067 |
| G     | Recon-VulScan           |     42 | raw_b0.05      |              0.2165 |                   0.0338 |                338.3699 |
| G     | Recon-VulScan           |     42 | z_b0.01        |              0.1900 |                   0.0156 |                156.1502 |
| G     | Recon-VulScan           |     42 | z_b0.05        |              0.2638 |                   0.0390 |                390.2426 |
| G     | Recon-VulScan           |     42 | pc_b0.01       |              0.3583 |                   0.0056 |                 56.3950 |
| G     | Recon-VulScan           |     42 | pc_b0.05       |              0.4980 |                   0.0258 |                257.7676 |
| N     | Recon-VulScan           |     42 | raw_b0.01      |              0.1988 |                   0.0256 |                255.9055 |
| N     | Recon-VulScan           |     42 | raw_b0.05      |              0.3888 |                   0.0703 |                702.8091 |
| N     | Recon-VulScan           |     42 | z_b0.01        |              0.1496 |                   0.0629 |                628.8572 |
| N     | Recon-VulScan           |     42 | z_b0.05        |              0.3711 |                   0.1106 |               1105.8204 |
| N     | Recon-VulScan           |     42 | pc_b0.01       |              0.2451 |                   0.0371 |                371.0896 |
| N     | Recon-VulScan           |     42 | pc_b0.05       |              0.4872 |                   0.0908 |                907.9059 |
| P     | Recon-VulScan           |     42 | raw_b0.01      |              0.1703 |                   0.0056 |                 55.8629 |
| P     | Recon-VulScan           |     42 | raw_b0.05      |              0.2539 |                   0.0241 |                241.2747 |
| P     | Recon-VulScan           |     42 | z_b0.01        |              0.1673 |                   0.0137 |                137.2632 |
| P     | Recon-VulScan           |     42 | z_b0.05        |              0.2766 |                   0.0327 |                326.9313 |
| P     | Recon-VulScan           |     42 | pc_b0.01       |              0.3612 |                   0.0039 |                 38.5720 |
| P     | Recon-VulScan           |     42 | pc_b0.05       |              0.5000 |                   0.0503 |                502.7665 |
| base  | Recon-VulScan           |     43 | raw_b0.01      |              0.1102 |                   0.0158 |                158.2784 |
| base  | Recon-VulScan           |     43 | raw_b0.05      |              0.2116 |                   0.0617 |                616.8866 |
| base  | Recon-VulScan           |     43 | z_b0.01        |              0.1171 |                   0.0176 |                175.5693 |
| base  | Recon-VulScan           |     43 | z_b0.05        |              0.2392 |                   0.0672 |                671.6855 |
| base  | Recon-VulScan           |     43 | pc_b0.01       |              0.1762 |                   0.0155 |                155.3522 |
| base  | Recon-VulScan           |     43 | pc_b0.05       |              0.3750 |                   0.0762 |                761.5982 |
| F2    | Recon-VulScan           |     43 | raw_b0.01      |              0.0669 |                   0.0086 |                 86.4546 |
| F2    | Recon-VulScan           |     43 | raw_b0.05      |              0.1476 |                   0.0500 |                499.5744 |
| F2    | Recon-VulScan           |     43 | z_b0.01        |              0.0640 |                   0.0078 |                 77.9421 |
| F2    | Recon-VulScan           |     43 | z_b0.05        |              0.1742 |                   0.0520 |                520.3235 |
| F2    | Recon-VulScan           |     43 | pc_b0.01       |              0.1447 |                   0.0102 |                101.6174 |
| F2    | Recon-VulScan           |     43 | pc_b0.05       |              0.3720 |                   0.0559 |                559.4275 |
| G     | Recon-VulScan           |     43 | raw_b0.01      |              0.0531 |                   0.0049 |                 49.2126 |
| G     | Recon-VulScan           |     43 | raw_b0.05      |              0.0925 |                   0.0292 |                291.5514 |
| G     | Recon-VulScan           |     43 | z_b0.01        |              0.0846 |                   0.0127 |                126.8887 |
| G     | Recon-VulScan           |     43 | z_b0.05        |              0.1319 |                   0.0276 |                275.8566 |
| G     | Recon-VulScan           |     43 | pc_b0.01       |              0.1565 |                   0.0047 |                 47.3505 |
| G     | Recon-VulScan           |     43 | pc_b0.05       |              0.3110 |                   0.0192 |                192.3282 |
| N     | Recon-VulScan           |     43 | raw_b0.01      |              0.1201 |                   0.0108 |                108.0017 |
| N     | Recon-VulScan           |     43 | raw_b0.05      |              0.2244 |                   0.0553 |                552.5112 |
| N     | Recon-VulScan           |     43 | z_b0.01        |              0.1112 |                   0.0098 |                 97.8932 |
| N     | Recon-VulScan           |     43 | z_b0.05        |              0.2293 |                   0.0545 |                544.7968 |
| N     | Recon-VulScan           |     43 | pc_b0.01       |              0.1929 |                   0.0107 |                106.9376 |
| N     | Recon-VulScan           |     43 | pc_b0.05       |              0.3839 |                   0.0512 |                512.3431 |
| P     | Recon-VulScan           |     43 | raw_b0.01      |              0.0807 |                   0.0079 |                 78.7402 |
| P     | Recon-VulScan           |     43 | raw_b0.05      |              0.1890 |                   0.0349 |                349.2764 |
| P     | Recon-VulScan           |     43 | z_b0.01        |              0.0984 |                   0.0166 |                166.2588 |
| P     | Recon-VulScan           |     43 | z_b0.05        |              0.2008 |                   0.0447 |                446.9036 |
| P     | Recon-VulScan           |     43 | pc_b0.01       |              0.1260 |                   0.0051 |                 50.8087 |
| P     | Recon-VulScan           |     43 | pc_b0.05       |              0.5138 |                   0.0300 |                299.5318 |
| base  | Recon-VulScan           |     44 | raw_b0.01      |              0.0650 |                   0.0201 |                200.5746 |
| base  | Recon-VulScan           |     44 | raw_b0.05      |              0.2598 |                   0.0713 |                713.4497 |
| base  | Recon-VulScan           |     44 | z_b0.01        |              0.1053 |                   0.0196 |                195.5203 |
| base  | Recon-VulScan           |     44 | z_b0.05        |              0.2992 |                   0.0781 |                780.7512 |
| base  | Recon-VulScan           |     44 | pc_b0.01       |              0.1161 |                   0.0217 |                217.0675 |
| base  | Recon-VulScan           |     44 | pc_b0.05       |              0.3494 |                   0.0899 |                899.3935 |
| F2    | Recon-VulScan           |     44 | raw_b0.01      |              0.1378 |                   0.0191 |                190.9981 |
| F2    | Recon-VulScan           |     44 | raw_b0.05      |              0.2913 |                   0.0696 |                696.1588 |
| F2    | Recon-VulScan           |     44 | z_b0.01        |              0.1555 |                   0.0183 |                183.0177 |
| F2    | Recon-VulScan           |     44 | z_b0.05        |              0.3386 |                   0.0792 |                791.9238 |
| F2    | Recon-VulScan           |     44 | pc_b0.01       |              0.1683 |                   0.0341 |                340.7640 |
| F2    | Recon-VulScan           |     44 | pc_b0.05       |              0.3445 |                   0.0835 |                834.7521 |
| G     | Recon-VulScan           |     44 | raw_b0.01      |              0.1181 |                   0.0082 |                 81.9323 |
| G     | Recon-VulScan           |     44 | raw_b0.05      |              0.1988 |                   0.0354 |                353.7987 |
| G     | Recon-VulScan           |     44 | z_b0.01        |              0.1201 |                   0.0073 |                 72.8878 |
| G     | Recon-VulScan           |     44 | z_b0.05        |              0.2293 |                   0.0387 |                387.0504 |
| G     | Recon-VulScan           |     44 | pc_b0.01       |              0.2313 |                   0.0074 |                 74.4839 |
| G     | Recon-VulScan           |     44 | pc_b0.05       |              0.4862 |                   0.0311 |                310.9704 |
| N     | Recon-VulScan           |     44 | raw_b0.01      |              0.1280 |                   0.0155 |                154.8202 |
| N     | Recon-VulScan           |     44 | raw_b0.05      |              0.3130 |                   0.0657 |                656.7887 |
| N     | Recon-VulScan           |     44 | z_b0.01        |              0.1457 |                   0.0168 |                168.1209 |
| N     | Recon-VulScan           |     44 | z_b0.05        |              0.3287 |                   0.0706 |                705.7353 |
| N     | Recon-VulScan           |     44 | pc_b0.01       |              0.1978 |                   0.0252 |                252.1813 |
| N     | Recon-VulScan           |     44 | pc_b0.05       |              0.3671 |                   0.0760 |                760.2681 |
| P     | Recon-VulScan           |     44 | raw_b0.01      |              0.1171 |                   0.0086 |                 85.6565 |
| P     | Recon-VulScan           |     44 | raw_b0.05      |              0.2234 |                   0.0417 |                417.3760 |
| P     | Recon-VulScan           |     44 | z_b0.01        |              0.1181 |                   0.0096 |                 96.0311 |
| P     | Recon-VulScan           |     44 | z_b0.05        |              0.2283 |                   0.0438 |                438.1251 |
| P     | Recon-VulScan           |     44 | pc_b0.01       |              0.2323 |                   0.0100 |                 99.7553 |
| P     | Recon-VulScan           |     44 | pc_b0.05       |              0.4774 |                   0.0509 |                508.8849 |
| base  | Recon-VulScan           |     45 | raw_b0.01      |              0.1467 |                   0.0342 |                341.5620 |
| base  | Recon-VulScan           |     45 | raw_b0.05      |              0.2136 |                   0.0785 |                785.2735 |
| base  | Recon-VulScan           |     45 | z_b0.01        |              0.1260 |                   0.0649 |                648.5422 |
| base  | Recon-VulScan           |     45 | z_b0.05        |              0.2156 |                   0.1111 |               1111.1407 |
| base  | Recon-VulScan           |     45 | pc_b0.01       |              0.2717 |                   0.0402 |                402.4793 |
| base  | Recon-VulScan           |     45 | pc_b0.05       |              0.4124 |                   0.1043 |               1043.0411 |
| F2    | Recon-VulScan           |     45 | raw_b0.01      |              0.0994 |                   0.0081 |                 80.8683 |
| F2    | Recon-VulScan           |     45 | raw_b0.05      |              0.2480 |                   0.0593 |                592.9453 |
| F2    | Recon-VulScan           |     45 | z_b0.01        |              0.0699 |                   0.0076 |                 76.3460 |
| F2    | Recon-VulScan           |     45 | z_b0.05        |              0.2303 |                   0.0609 |                609.1722 |
| F2    | Recon-VulScan           |     45 | pc_b0.01       |              0.2559 |                   0.0107 |                107.4697 |
| F2    | Recon-VulScan           |     45 | pc_b0.05       |              0.5246 |                   0.0822 |                821.7174 |
| G     | Recon-VulScan           |     45 | raw_b0.01      |              0.1230 |                   0.0061 |                 60.9172 |
| G     | Recon-VulScan           |     45 | raw_b0.05      |              0.1772 |                   0.0385 |                384.6563 |
| G     | Recon-VulScan           |     45 | z_b0.01        |              0.1260 |                   0.0361 |                360.9811 |
| G     | Recon-VulScan           |     45 | z_b0.05        |              0.1900 |                   0.0794 |                793.5199 |
| G     | Recon-VulScan           |     45 | pc_b0.01       |              0.3612 |                   0.0081 |                 81.4003 |
| G     | Recon-VulScan           |     45 | pc_b0.05       |              0.6791 |                   0.0589 |                589.2211 |
| N     | Recon-VulScan           |     45 | raw_b0.01      |              0.1496 |                   0.0437 |                437.3271 |
| N     | Recon-VulScan           |     45 | raw_b0.05      |              0.2323 |                   0.0899 |                898.8615 |
| N     | Recon-VulScan           |     45 | z_b0.01        |              0.1496 |                   0.0672 |                671.6855 |
| N     | Recon-VulScan           |     45 | z_b0.05        |              0.2382 |                   0.1146 |               1146.2545 |
| N     | Recon-VulScan           |     45 | pc_b0.01       |              0.2756 |                   0.0363 |                363.3752 |
| N     | Recon-VulScan           |     45 | pc_b0.05       |              0.4075 |                   0.0966 |                965.6310 |
| P     | Recon-VulScan           |     45 | raw_b0.01      |              0.1132 |                   0.0191 |                191.2641 |
| P     | Recon-VulScan           |     45 | raw_b0.05      |              0.3061 |                   0.0753 |                753.3518 |
| P     | Recon-VulScan           |     45 | z_b0.01        |              0.1112 |                   0.0541 |                541.3386 |
| P     | Recon-VulScan           |     45 | z_b0.05        |              0.2441 |                   0.1129 |               1128.6976 |
| P     | Recon-VulScan           |     45 | pc_b0.01       |              0.1929 |                   0.0128 |                128.2188 |
| P     | Recon-VulScan           |     45 | pc_b0.05       |              0.7598 |                   0.0661 |                661.3109 |
| base  | Recon-VulScan           |     46 | raw_b0.01      |              0.1447 |                   0.0077 |                 76.8781 |
| base  | Recon-VulScan           |     46 | raw_b0.05      |              0.2687 |                   0.0571 |                571.3982 |
| base  | Recon-VulScan           |     46 | z_b0.01        |              0.1171 |                   0.0072 |                 71.8238 |
| base  | Recon-VulScan           |     46 | z_b0.05        |              0.2982 |                   0.0688 |                688.4443 |
| base  | Recon-VulScan           |     46 | pc_b0.01       |              0.2037 |                   0.0054 |                 53.7348 |
| base  | Recon-VulScan           |     46 | pc_b0.05       |              0.4528 |                   0.0815 |                814.5350 |
| F2    | Recon-VulScan           |     46 | raw_b0.01      |              0.1654 |                   0.0096 |                 96.0311 |
| F2    | Recon-VulScan           |     46 | raw_b0.05      |              0.2943 |                   0.0773 |                772.7708 |
| F2    | Recon-VulScan           |     46 | z_b0.01        |              0.1575 |                   0.0102 |                102.1494 |
| F2    | Recon-VulScan           |     46 | z_b0.05        |              0.3110 |                   0.0852 |                851.7770 |
| F2    | Recon-VulScan           |     46 | pc_b0.01       |              0.2067 |                   0.0197 |                197.3824 |
| F2    | Recon-VulScan           |     46 | pc_b0.05       |              0.4439 |                   0.1128 |               1127.8996 |
| G     | Recon-VulScan           |     46 | raw_b0.01      |              0.1309 |                   0.0056 |                 56.3950 |
| G     | Recon-VulScan           |     46 | raw_b0.05      |              0.2864 |                   0.0597 |                596.6695 |
| G     | Recon-VulScan           |     46 | z_b0.01        |              0.1132 |                   0.0065 |                 64.6414 |
| G     | Recon-VulScan           |     46 | z_b0.05        |              0.3071 |                   0.0815 |                814.5350 |
| G     | Recon-VulScan           |     46 | pc_b0.01       |              0.1516 |                   0.0054 |                 54.2669 |
| G     | Recon-VulScan           |     46 | pc_b0.05       |              0.4970 |                   0.0556 |                556.2354 |
| N     | Recon-VulScan           |     46 | raw_b0.01      |              0.1781 |                   0.0114 |                114.3860 |
| N     | Recon-VulScan           |     46 | raw_b0.05      |              0.3366 |                   0.0731 |                730.7406 |
| N     | Recon-VulScan           |     46 | z_b0.01        |              0.1447 |                   0.0123 |                122.6325 |
| N     | Recon-VulScan           |     46 | z_b0.05        |              0.2894 |                   0.0749 |                749.3616 |
| N     | Recon-VulScan           |     46 | pc_b0.01       |              0.2264 |                   0.0215 |                215.4714 |
| N     | Recon-VulScan           |     46 | pc_b0.05       |              0.6575 |                   0.0994 |                994.0945 |
| P     | Recon-VulScan           |     46 | raw_b0.01      |              0.1230 |                   0.0125 |                125.2926 |
| P     | Recon-VulScan           |     46 | raw_b0.05      |              0.3179 |                   0.0729 |                728.8785 |
| P     | Recon-VulScan           |     46 | z_b0.01        |              0.1132 |                   0.0124 |                123.6965 |
| P     | Recon-VulScan           |     46 | z_b0.05        |              0.3100 |                   0.0761 |                761.3322 |
| P     | Recon-VulScan           |     46 | pc_b0.01       |              0.1043 |                   0.0053 |                 53.4688 |
| P     | Recon-VulScan           |     46 | pc_b0.05       |              0.5561 |                   0.0735 |                734.7308 |
| base  | TCP_IP-DoS-UDP          |     42 | raw_b0.01      |              0.0000 |                   0.0106 |                106.4056 |
| base  | TCP_IP-DoS-UDP          |     42 | raw_b0.05      |              0.0000 |                   0.0480 |                480.4214 |
| base  | TCP_IP-DoS-UDP          |     42 | z_b0.01        |              0.0726 |                   0.0103 |                102.6814 |
| base  | TCP_IP-DoS-UDP          |     42 | z_b0.05        |              0.3016 |                   0.0474 |                473.5050 |
| base  | TCP_IP-DoS-UDP          |     42 | pc_b0.01       |              0.0000 |                   0.0138 |                138.3273 |
| base  | TCP_IP-DoS-UDP          |     42 | pc_b0.05       |              0.0000 |                   0.0511 |                511.0130 |
| F2    | TCP_IP-DoS-UDP          |     42 | raw_b0.01      |              0.0001 |                   0.0070 |                 70.4937 |
| F2    | TCP_IP-DoS-UDP          |     42 | raw_b0.05      |              0.0001 |                   0.0298 |                297.6697 |
| F2    | TCP_IP-DoS-UDP          |     42 | z_b0.01        |              0.9989 |                   0.0065 |                 65.1734 |
| F2    | TCP_IP-DoS-UDP          |     42 | z_b0.05        |              0.9994 |                   0.0285 |                284.6350 |
| F2    | TCP_IP-DoS-UDP          |     42 | pc_b0.01       |              0.0000 |                   0.0050 |                 50.0106 |
| F2    | TCP_IP-DoS-UDP          |     42 | pc_b0.05       |              0.0000 |                   0.0542 |                541.8706 |
| G     | TCP_IP-DoS-UDP          |     42 | raw_b0.01      |              0.0000 |                   0.0044 |                 44.4243 |
| G     | TCP_IP-DoS-UDP          |     42 | raw_b0.05      |              0.0000 |                   0.0275 |                275.0585 |
| G     | TCP_IP-DoS-UDP          |     42 | z_b0.01        |              0.0058 |                   0.0056 |                 55.5969 |
| G     | TCP_IP-DoS-UDP          |     42 | z_b0.05        |              0.0108 |                   0.0283 |                283.3050 |
| G     | TCP_IP-DoS-UDP          |     42 | pc_b0.01       |              0.0000 |                   0.0026 |                 25.5373 |
| G     | TCP_IP-DoS-UDP          |     42 | pc_b0.05       |              0.0000 |                   0.0957 |                956.5865 |
| N     | TCP_IP-DoS-UDP          |     42 | raw_b0.01      |              0.0000 |                   0.0094 |                 93.9030 |
| N     | TCP_IP-DoS-UDP          |     42 | raw_b0.05      |              0.0000 |                   0.0478 |                478.0272 |
| N     | TCP_IP-DoS-UDP          |     42 | z_b0.01        |              0.0106 |                   0.0095 |                 94.7010 |
| N     | TCP_IP-DoS-UDP          |     42 | z_b0.05        |              0.0287 |                   0.0491 |                490.7959 |
| N     | TCP_IP-DoS-UDP          |     42 | pc_b0.01       |              0.0000 |                   0.0081 |                 81.1343 |
| N     | TCP_IP-DoS-UDP          |     42 | pc_b0.05       |              0.0000 |                   0.0504 |                503.8306 |
| P     | TCP_IP-DoS-UDP          |     42 | raw_b0.01      |              0.0000 |                   0.0052 |                 51.6067 |
| P     | TCP_IP-DoS-UDP          |     42 | raw_b0.05      |              0.0000 |                   0.0622 |                621.6748 |
| P     | TCP_IP-DoS-UDP          |     42 | z_b0.01        |              0.0034 |                   0.0079 |                 78.7402 |
| P     | TCP_IP-DoS-UDP          |     42 | z_b0.05        |              0.0082 |                   0.0459 |                459.4063 |
| P     | TCP_IP-DoS-UDP          |     42 | pc_b0.01       |              0.0000 |                   0.0055 |                 55.3309 |
| P     | TCP_IP-DoS-UDP          |     42 | pc_b0.05       |              0.0000 |                   0.1218 |               1218.0783 |
| base  | TCP_IP-DoS-UDP          |     43 | raw_b0.01      |              0.0000 |                   0.0235 |                234.6244 |
| base  | TCP_IP-DoS-UDP          |     43 | raw_b0.05      |              0.0000 |                   0.0704 |                703.6072 |
| base  | TCP_IP-DoS-UDP          |     43 | z_b0.01        |              0.0002 |                   0.0368 |                367.6314 |
| base  | TCP_IP-DoS-UDP          |     43 | z_b0.05        |              0.0005 |                   0.0860 |                859.7574 |
| base  | TCP_IP-DoS-UDP          |     43 | pc_b0.01       |              0.0000 |                   0.0185 |                184.6137 |
| base  | TCP_IP-DoS-UDP          |     43 | pc_b0.05       |              0.0000 |                   0.0680 |                680.4639 |
| F2    | TCP_IP-DoS-UDP          |     43 | raw_b0.01      |              0.0001 |                   0.0118 |                118.3763 |
| F2    | TCP_IP-DoS-UDP          |     43 | raw_b0.05      |              0.0002 |                   0.0503 |                502.7665 |
| F2    | TCP_IP-DoS-UDP          |     43 | z_b0.01        |              0.3459 |                   0.0122 |                121.8344 |
| F2    | TCP_IP-DoS-UDP          |     43 | z_b0.05        |              0.4434 |                   0.0509 |                508.8849 |
| F2    | TCP_IP-DoS-UDP          |     43 | pc_b0.01       |              0.0000 |                   0.0085 |                 85.1245 |
| F2    | TCP_IP-DoS-UDP          |     43 | pc_b0.05       |              0.0000 |                   0.0549 |                549.3190 |
| G     | TCP_IP-DoS-UDP          |     43 | raw_b0.01      |              0.0000 |                   0.0094 |                 94.4350 |
| G     | TCP_IP-DoS-UDP          |     43 | raw_b0.05      |              0.0000 |                   0.0383 |                382.7942 |
| G     | TCP_IP-DoS-UDP          |     43 | z_b0.01        |              0.0007 |                   0.0124 |                123.9625 |
| G     | TCP_IP-DoS-UDP          |     43 | z_b0.05        |              0.0013 |                   0.0395 |                395.2969 |
| G     | TCP_IP-DoS-UDP          |     43 | pc_b0.01       |              0.0000 |                   0.0074 |                 73.6859 |
| G     | TCP_IP-DoS-UDP          |     43 | pc_b0.05       |              0.0000 |                   0.0292 |                292.0834 |
| N     | TCP_IP-DoS-UDP          |     43 | raw_b0.01      |              0.0000 |                   0.0182 |                181.6876 |
| N     | TCP_IP-DoS-UDP          |     43 | raw_b0.05      |              0.0000 |                   0.0588 |                588.1571 |
| N     | TCP_IP-DoS-UDP          |     43 | z_b0.01        |              0.0005 |                   0.0227 |                226.9100 |
| N     | TCP_IP-DoS-UDP          |     43 | z_b0.05        |              0.0008 |                   0.0640 |                640.0298 |
| N     | TCP_IP-DoS-UDP          |     43 | pc_b0.01       |              0.0000 |                   0.0179 |                178.7614 |
| N     | TCP_IP-DoS-UDP          |     43 | pc_b0.05       |              0.0000 |                   0.0605 |                604.6499 |
| P     | TCP_IP-DoS-UDP          |     43 | raw_b0.01      |              0.0000 |                   0.0032 |                 32.1877 |
| P     | TCP_IP-DoS-UDP          |     43 | raw_b0.05      |              0.0000 |                   0.0234 |                233.5603 |
| P     | TCP_IP-DoS-UDP          |     43 | z_b0.01        |              0.0004 |                   0.0054 |                 54.2669 |
| P     | TCP_IP-DoS-UDP          |     43 | z_b0.05        |              0.0013 |                   0.0287 |                287.2952 |
| P     | TCP_IP-DoS-UDP          |     43 | pc_b0.01       |              0.0000 |                   0.0023 |                 22.6112 |
| P     | TCP_IP-DoS-UDP          |     43 | pc_b0.05       |              0.0000 |                   0.0429 |                429.0807 |
| base  | TCP_IP-DoS-UDP          |     44 | raw_b0.01      |              0.0000 |                   0.0115 |                114.6521 |
| base  | TCP_IP-DoS-UDP          |     44 | raw_b0.05      |              0.0000 |                   0.0501 |                500.6384 |
| base  | TCP_IP-DoS-UDP          |     44 | z_b0.01        |              0.0003 |                   0.0112 |                111.9919 |
| base  | TCP_IP-DoS-UDP          |     44 | z_b0.05        |              0.0007 |                   0.0496 |                496.3822 |
| base  | TCP_IP-DoS-UDP          |     44 | pc_b0.01       |              0.0000 |                   0.0089 |                 88.8487 |
| base  | TCP_IP-DoS-UDP          |     44 | pc_b0.05       |              0.0000 |                   0.0523 |                522.7176 |
| F2    | TCP_IP-DoS-UDP          |     44 | raw_b0.01      |              0.0000 |                   0.0152 |                152.4260 |
| F2    | TCP_IP-DoS-UDP          |     44 | raw_b0.05      |              0.0001 |                   0.0465 |                465.2586 |
| F2    | TCP_IP-DoS-UDP          |     44 | z_b0.01        |              0.6297 |                   0.0155 |                154.8202 |
| F2    | TCP_IP-DoS-UDP          |     44 | z_b0.05        |              0.8578 |                   0.0542 |                542.1366 |
| F2    | TCP_IP-DoS-UDP          |     44 | pc_b0.01       |              0.0000 |                   0.0193 |                193.1262 |
| F2    | TCP_IP-DoS-UDP          |     44 | pc_b0.05       |              0.0000 |                   0.0803 |                803.0964 |
| G     | TCP_IP-DoS-UDP          |     44 | raw_b0.01      |              0.0000 |                   0.0077 |                 76.8781 |
| G     | TCP_IP-DoS-UDP          |     44 | raw_b0.05      |              0.0000 |                   0.0297 |                296.6057 |
| G     | TCP_IP-DoS-UDP          |     44 | z_b0.01        |              0.0001 |                   0.0073 |                 73.4199 |
| G     | TCP_IP-DoS-UDP          |     44 | z_b0.05        |              0.0003 |                   0.0553 |                553.3092 |
| G     | TCP_IP-DoS-UDP          |     44 | pc_b0.01       |              0.0000 |                   0.0063 |                 62.7793 |
| G     | TCP_IP-DoS-UDP          |     44 | pc_b0.05       |              0.0000 |                   0.0348 |                347.6804 |
| N     | TCP_IP-DoS-UDP          |     44 | raw_b0.01      |              0.0000 |                   0.0170 |                170.2490 |
| N     | TCP_IP-DoS-UDP          |     44 | raw_b0.05      |              0.0001 |                   0.0575 |                574.8564 |
| N     | TCP_IP-DoS-UDP          |     44 | z_b0.01        |              0.0002 |                   0.0167 |                167.3228 |
| N     | TCP_IP-DoS-UDP          |     44 | z_b0.05        |              0.0005 |                   0.0598 |                598.2656 |
| N     | TCP_IP-DoS-UDP          |     44 | pc_b0.01       |              0.0000 |                   0.0188 |                188.3379 |
| N     | TCP_IP-DoS-UDP          |     44 | pc_b0.05       |              0.0000 |                   0.0703 |                702.5431 |
| P     | TCP_IP-DoS-UDP          |     44 | raw_b0.01      |              0.0000 |                   0.0057 |                 57.1930 |
| P     | TCP_IP-DoS-UDP          |     44 | raw_b0.05      |              0.0000 |                   0.0415 |                414.7159 |
| P     | TCP_IP-DoS-UDP          |     44 | z_b0.01        |              0.0002 |                   0.0082 |                 82.4644 |
| P     | TCP_IP-DoS-UDP          |     44 | z_b0.05        |              0.0010 |                   0.0494 |                494.2541 |
| P     | TCP_IP-DoS-UDP          |     44 | pc_b0.01       |              0.0000 |                   0.0048 |                 47.6165 |
| P     | TCP_IP-DoS-UDP          |     44 | pc_b0.05       |              0.0000 |                   0.0495 |                495.3182 |
| base  | TCP_IP-DoS-UDP          |     45 | raw_b0.01      |              0.0000 |                   0.0069 |                 69.4297 |
| base  | TCP_IP-DoS-UDP          |     45 | raw_b0.05      |              0.0000 |                   0.0451 |                451.4258 |
| base  | TCP_IP-DoS-UDP          |     45 | z_b0.01        |              0.0005 |                   0.0071 |                 71.2918 |
| base  | TCP_IP-DoS-UDP          |     45 | z_b0.05        |              0.0083 |                   0.0430 |                429.8787 |
| base  | TCP_IP-DoS-UDP          |     45 | pc_b0.01       |              0.0000 |                   0.0051 |                 51.0747 |
| base  | TCP_IP-DoS-UDP          |     45 | pc_b0.05       |              0.0000 |                   0.0366 |                366.3013 |
| F2    | TCP_IP-DoS-UDP          |     45 | raw_b0.01      |              0.0000 |                   0.0082 |                 82.4644 |
| F2    | TCP_IP-DoS-UDP          |     45 | raw_b0.05      |              0.0000 |                   0.0342 |                342.0941 |
| F2    | TCP_IP-DoS-UDP          |     45 | z_b0.01        |              0.0032 |                   0.0102 |                102.4154 |
| F2    | TCP_IP-DoS-UDP          |     45 | z_b0.05        |              0.0074 |                   0.0329 |                328.7934 |
| F2    | TCP_IP-DoS-UDP          |     45 | pc_b0.01       |              0.0000 |                   0.0072 |                 72.3558 |
| F2    | TCP_IP-DoS-UDP          |     45 | pc_b0.05       |              0.0000 |                   0.0335 |                334.6457 |
| G     | TCP_IP-DoS-UDP          |     45 | raw_b0.01      |              0.0000 |                   0.0092 |                 91.7748 |
| G     | TCP_IP-DoS-UDP          |     45 | raw_b0.05      |              0.0000 |                   0.0329 |                329.0594 |
| G     | TCP_IP-DoS-UDP          |     45 | z_b0.01        |              0.0003 |                   0.0095 |                 94.7010 |
| G     | TCP_IP-DoS-UDP          |     45 | z_b0.05        |              0.0040 |                   0.0348 |                347.6804 |
| G     | TCP_IP-DoS-UDP          |     45 | pc_b0.01       |              0.0000 |                   0.0085 |                 85.3905 |
| G     | TCP_IP-DoS-UDP          |     45 | pc_b0.05       |              0.0000 |                   0.0319 |                318.6848 |
| N     | TCP_IP-DoS-UDP          |     45 | raw_b0.01      |              0.0000 |                   0.0077 |                 76.6120 |
| N     | TCP_IP-DoS-UDP          |     45 | raw_b0.05      |              0.0001 |                   0.0331 |                330.9215 |
| N     | TCP_IP-DoS-UDP          |     45 | z_b0.01        |              0.0008 |                   0.0091 |                 90.9768 |
| N     | TCP_IP-DoS-UDP          |     45 | z_b0.05        |              0.0064 |                   0.0331 |                331.1875 |
| N     | TCP_IP-DoS-UDP          |     45 | pc_b0.01       |              0.0000 |                   0.0080 |                 79.5382 |
| N     | TCP_IP-DoS-UDP          |     45 | pc_b0.05       |              0.0000 |                   0.0371 |                370.8236 |
| P     | TCP_IP-DoS-UDP          |     45 | raw_b0.01      |              0.0000 |                   0.0096 |                 96.2971 |
| P     | TCP_IP-DoS-UDP          |     45 | raw_b0.05      |              0.0000 |                   0.0430 |                429.6127 |
| P     | TCP_IP-DoS-UDP          |     45 | z_b0.01        |              0.0005 |                   0.0105 |                104.5435 |
| P     | TCP_IP-DoS-UDP          |     45 | z_b0.05        |              0.0040 |                   0.0468 |                468.4507 |
| P     | TCP_IP-DoS-UDP          |     45 | pc_b0.01       |              0.0000 |                   0.0108 |                107.7357 |
| P     | TCP_IP-DoS-UDP          |     45 | pc_b0.05       |              0.0000 |                   0.0695 |                694.8287 |
| base  | TCP_IP-DoS-UDP          |     46 | raw_b0.01      |              0.0000 |                   0.0086 |                 86.4546 |
| base  | TCP_IP-DoS-UDP          |     46 | raw_b0.05      |              0.0000 |                   0.0657 |                657.0547 |
| base  | TCP_IP-DoS-UDP          |     46 | z_b0.01        |              0.0003 |                   0.0065 |                 64.6414 |
| base  | TCP_IP-DoS-UDP          |     46 | z_b0.05        |              0.0004 |                   0.0554 |                554.3733 |
| base  | TCP_IP-DoS-UDP          |     46 | pc_b0.01       |              0.0000 |                   0.0098 |                 97.8932 |
| base  | TCP_IP-DoS-UDP          |     46 | pc_b0.05       |              0.0000 |                   0.0488 |                488.4018 |
| F2    | TCP_IP-DoS-UDP          |     46 | raw_b0.01      |              0.0000 |                   0.0123 |                122.6325 |
| F2    | TCP_IP-DoS-UDP          |     46 | raw_b0.05      |              0.0000 |                   0.0526 |                526.4418 |
| F2    | TCP_IP-DoS-UDP          |     46 | z_b0.01        |              0.0185 |                   0.0076 |                 76.3460 |
| F2    | TCP_IP-DoS-UDP          |     46 | z_b0.05        |              0.0380 |                   0.0532 |                531.7621 |
| F2    | TCP_IP-DoS-UDP          |     46 | pc_b0.01       |              0.0000 |                   0.0079 |                 79.0062 |
| F2    | TCP_IP-DoS-UDP          |     46 | pc_b0.05       |              0.0000 |                   0.0616 |                615.8225 |
| G     | TCP_IP-DoS-UDP          |     46 | raw_b0.01      |              0.0000 |                   0.0107 |                107.4697 |
| G     | TCP_IP-DoS-UDP          |     46 | raw_b0.05      |              0.0000 |                   0.0314 |                313.8966 |
| G     | TCP_IP-DoS-UDP          |     46 | z_b0.01        |              0.0008 |                   0.0104 |                103.7455 |
| G     | TCP_IP-DoS-UDP          |     46 | z_b0.05        |              0.0013 |                   0.0300 |                300.3299 |
| G     | TCP_IP-DoS-UDP          |     46 | pc_b0.01       |              0.0000 |                   0.0048 |                 47.6165 |
| G     | TCP_IP-DoS-UDP          |     46 | pc_b0.05       |              0.0000 |                   0.0450 |                450.3618 |
| N     | TCP_IP-DoS-UDP          |     46 | raw_b0.01      |              0.0000 |                   0.0126 |                126.3567 |
| N     | TCP_IP-DoS-UDP          |     46 | raw_b0.05      |              0.0000 |                   0.0582 |                582.3047 |
| N     | TCP_IP-DoS-UDP          |     46 | z_b0.01        |              0.0002 |                   0.0099 |                 98.9572 |
| N     | TCP_IP-DoS-UDP          |     46 | z_b0.05        |              0.0004 |                   0.0611 |                611.3003 |
| N     | TCP_IP-DoS-UDP          |     46 | pc_b0.01       |              0.0000 |                   0.0133 |                133.0070 |
| N     | TCP_IP-DoS-UDP          |     46 | pc_b0.05       |              0.0000 |                   0.0655 |                654.6606 |
| P     | TCP_IP-DoS-UDP          |     46 | raw_b0.01      |              0.0000 |                   0.0066 |                 65.9715 |
| P     | TCP_IP-DoS-UDP          |     46 | raw_b0.05      |              0.0000 |                   0.0240 |                239.9447 |
| P     | TCP_IP-DoS-UDP          |     46 | z_b0.01        |              0.0008 |                   0.0067 |                 66.5035 |
| P     | TCP_IP-DoS-UDP          |     46 | z_b0.05        |              0.0015 |                   0.0283 |                283.3050 |
| P     | TCP_IP-DoS-UDP          |     46 | pc_b0.01       |              0.0000 |                   0.0048 |                 47.6165 |
| P     | TCP_IP-DoS-UDP          |     46 | pc_b0.05       |              0.0000 |                   0.0308 |                307.5122 |

## ODIN (reference)

| run                                                 | model       | attack                  |   seed | arm       | eps_grid_mean_val_msp                                                                                                                                                                                                                                                                                                                                                                               |   eps_chosen | eps_at_edge   |   A_pool_odin_eps0.0 |   FPR95_odin_eps0.0 |   A_pool_odin_eps0.02 |   FPR95_odin_eps0.02 |   A_pool_odin_eps0.04 |   FPR95_odin_eps0.04 |   A_pool_odin_eps0.08 |   FPR95_odin_eps0.08 |
|:----------------------------------------------------|:------------|:------------------------|-------:|:----------|:----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------:|:--------------|---------------------:|--------------------:|----------------------:|---------------------:|----------------------:|---------------------:|----------------------:|---------------------:|
| trace_moe_loao_T16_ARP_Spoofing_seed42              | trace_moe   | ARP_Spoofing            |     42 | odin      | {'0.0': 0.05422146238815039, '0.0005': 0.054228103700652716, '0.001': 0.05423459942825139, '0.002': 0.054246913709118966, '0.005': 0.05427876442223787, '0.01': 0.05431675963867456, '0.02': 0.0543694581694901}                                                                                                                                                                                    |       0.0200 | True          |               0.7474 |              0.4256 |                0.7413 |               0.4216 |              nan      |             nan      |              nan      |             nan      |
| trace_moe_loao_T16_ARP_Spoofing_seed42              | trace_moe   | ARP_Spoofing            |     42 | odin_wide | {'0.0': 0.05422146238815039, '0.0005': 0.054228103700652716, '0.001': 0.05423459942825139, '0.002': 0.054246913709118966, '0.005': 0.05427876442223787, '0.01': 0.05431675963867456, '0.02': 0.0543694581694901, '0.04': 0.05441084091924131, '0.08': 0.05439014425985515, '0.16': 0.0542387959703803, '0.32': 0.05391270721070469, '0.64': 0.05358066416885704, '1.28': 0.05335890864301473}       |       0.0400 | False         |             nan      |            nan      |                0.7413 |               0.4216 |                0.7300 |               0.4315 |              nan      |             nan      |
| trace_moe_loao_T16_ARP_Spoofing_seed43              | trace_moe   | ARP_Spoofing            |     43 | odin      | {'0.0': 0.05439985025599599, '0.0005': 0.05440424656588584, '0.001': 0.05440851992256939, '0.002': 0.054416908570006486, '0.005': 0.05443932141773403, '0.01': 0.05446996884737164, '0.02': 0.054514853760413824}                                                                                                                                                                                   |       0.0200 | True          |               0.9677 |              0.0669 |                0.9687 |               0.0526 |              nan      |             nan      |              nan      |             nan      |
| trace_moe_loao_T16_ARP_Spoofing_seed43              | trace_moe   | ARP_Spoofing            |     43 | odin_wide | {'0.0': 0.05439985025599599, '0.0005': 0.05440424656588584, '0.001': 0.05440851992256939, '0.002': 0.054416908570006486, '0.005': 0.05443932141773403, '0.01': 0.05446996884737164, '0.02': 0.054514853760413824, '0.04': 0.054570408524014055, '0.08': 0.054610112057812514, '0.16': 0.05455941126216203, '0.32': 0.05429408276304603, '0.64': 0.05405847567394376, '1.28': 0.05383506857082248}   |       0.0800 | False         |             nan      |            nan      |                0.9687 |               0.0526 |              nan      |             nan      |                0.9601 |               0.0609 |
| trace_moe_loao_T16_ARP_Spoofing_seed44              | trace_moe   | ARP_Spoofing            |     44 | odin      | {'0.0': 0.05386946485154331, '0.0005': 0.05387258569095284, '0.001': 0.05387564803995192, '0.002': 0.05388137314394116, '0.005': 0.05389740552473813, '0.01': 0.05391752271279693, '0.02': 0.05394402809850871}                                                                                                                                                                                     |       0.0200 | True          |               0.9643 |              0.2490 |                0.9605 |               0.3445 |              nan      |             nan      |              nan      |             nan      |
| trace_moe_loao_T16_ARP_Spoofing_seed44              | trace_moe   | ARP_Spoofing            |     44 | odin_wide | {'0.0': 0.05386946485154331, '0.0005': 0.05387258569095284, '0.001': 0.05387564803995192, '0.002': 0.05388137314394116, '0.005': 0.05389740552473813, '0.01': 0.05391752271279693, '0.02': 0.05394402809850871, '0.04': 0.05396716563180089, '0.08': 0.053972979183122514, '0.16': 0.05385825699809939, '0.32': 0.05362056904733181, '0.64': 0.053418699306435884, '1.28': 0.05332474763207137}     |       0.0800 | False         |             nan      |            nan      |                0.9605 |               0.3445 |              nan      |             nan      |                0.9383 |               0.5885 |
| trace_moe_loao_T16_ARP_Spoofing_seed45              | trace_moe   | ARP_Spoofing            |     45 | odin      | {'0.0': 0.05406573215033859, '0.0005': 0.05407028981614858, '0.001': 0.05407474594060332, '0.002': 0.054083354348316785, '0.005': 0.05410671002008021, '0.01': 0.054138822239823636, '0.02': 0.054184935118444265}                                                                                                                                                                                  |       0.0200 | True          |               0.8635 |              0.5242 |                0.8597 |               0.5039 |              nan      |             nan      |              nan      |             nan      |
| trace_moe_loao_T16_ARP_Spoofing_seed45              | trace_moe   | ARP_Spoofing            |     45 | odin_wide | {'0.0': 0.05406573215033859, '0.0005': 0.05407028981614858, '0.001': 0.05407474594060332, '0.002': 0.054083354348316785, '0.005': 0.05410671002008021, '0.01': 0.054138822239823636, '0.02': 0.054184935118444265, '0.04': 0.05423272906094789, '0.08': 0.05422628707177937, '0.16': 0.05405309746172279, '0.32': 0.053783295569382605, '0.64': 0.053539385537058115, '1.28': 0.05334652903415263}  |       0.0400 | False         |             nan      |            nan      |                0.8597 |               0.5039 |                0.8457 |               0.5041 |              nan      |             nan      |
| trace_moe_loao_T16_ARP_Spoofing_seed46              | trace_moe   | ARP_Spoofing            |     46 | odin      | {'0.0': 0.054365566005185245, '0.0005': 0.05437032181005925, '0.001': 0.05437499676365405, '0.002': 0.0543835556153208, '0.005': 0.05440422162935138, '0.01': 0.054428705244138835, '0.02': 0.05445946569871157}                                                                                                                                                                                    |       0.0200 | True          |               0.9508 |              0.2953 |                0.9487 |               0.2965 |              nan      |             nan      |              nan      |             nan      |
| trace_moe_loao_T16_ARP_Spoofing_seed46              | trace_moe   | ARP_Spoofing            |     46 | odin_wide | {'0.0': 0.054365566005185245, '0.0005': 0.05437032181005925, '0.001': 0.05437499676365405, '0.002': 0.0543835556153208, '0.005': 0.05440422162935138, '0.01': 0.054428705244138835, '0.02': 0.05445946569871157, '0.04': 0.054484758546389636, '0.08': 0.05444470924492925, '0.16': 0.05429448070973158, '0.32': 0.05396534245777875, '0.64': 0.05364311295337975, '1.28': 0.05344072008598596}     |       0.0400 | False         |             nan      |            nan      |                0.9487 |               0.2965 |                0.9392 |               0.3075 |              nan      |             nan      |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed42   | trace_moe   | MQTT-DDoS-Publish_Flood |     42 | odin      | {'0.0': 0.05397201110050082, '0.0005': 0.05397539317458868, '0.001': 0.05397881972268224, '0.002': 0.053985607702843844, '0.005': 0.05400441872663796, '0.01': 0.054031462864205244, '0.02': 0.054074486666545275}                                                                                                                                                                                  |       0.0200 | True          |               0.3747 |              0.7220 |                0.4141 |               0.6992 |              nan      |             nan      |              nan      |             nan      |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed42   | trace_moe   | MQTT-DDoS-Publish_Flood |     42 | odin_wide | {'0.0': 0.05397201110050082, '0.0005': 0.05397539317458868, '0.001': 0.05397881972268224, '0.002': 0.053985607702843844, '0.005': 0.05400441872663796, '0.01': 0.054031462864205244, '0.02': 0.054074486666545275, '0.04': 0.05412400564402342, '0.08': 0.05415809672344476, '0.16': 0.05408852433729917, '0.32': 0.05374253420662135, '0.64': 0.053465857716277244, '1.28': 0.05329166472926736}   |       0.0800 | False         |             nan      |            nan      |                0.4141 |               0.6992 |              nan      |             nan      |                0.3798 |               0.6789 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed43   | trace_moe   | MQTT-DDoS-Publish_Flood |     43 | odin      | {'0.0': 0.05454316443670541, '0.0005': 0.05454987351372838, '0.001': 0.054556487404741345, '0.002': 0.05456937092281878, '0.005': 0.0546046894479543, '0.01': 0.05465260411854833, '0.02': 0.0547165545668453}                                                                                                                                                                                      |       0.0200 | True          |               0.1242 |              0.9989 |                0.1739 |               0.9853 |              nan      |             nan      |              nan      |             nan      |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed43   | trace_moe   | MQTT-DDoS-Publish_Flood |     43 | odin_wide | {'0.0': 0.05454316443670541, '0.0005': 0.05454987351372838, '0.001': 0.054556487404741345, '0.002': 0.05456937092281878, '0.005': 0.0546046894479543, '0.01': 0.05465260411854833, '0.02': 0.0547165545668453, '0.04': 0.054773592097871006, '0.08': 0.05475903607904911, '0.16': 0.05455751083828509, '0.32': 0.05396724859084934, '0.64': 0.05351707773432136, '1.28': 0.05336268565822393}       |       0.0400 | False         |             nan      |            nan      |                0.1739 |               0.9853 |                0.1736 |               0.9755 |              nan      |             nan      |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed44   | trace_moe   | MQTT-DDoS-Publish_Flood |     44 | odin      | {'0.0': 0.05429675094597042, '0.0005': 0.054299561508372424, '0.001': 0.05430232944805175, '0.002': 0.05430760047342628, '0.005': 0.054322615390084684, '0.01': 0.05434444995168596, '0.02': 0.0543785135326907}                                                                                                                                                                                    |       0.0200 | True          |               0.0513 |              0.9993 |                0.0484 |               0.9993 |              nan      |             nan      |              nan      |             nan      |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed44   | trace_moe   | MQTT-DDoS-Publish_Flood |     44 | odin_wide | {'0.0': 0.05429675094597042, '0.0005': 0.054299561508372424, '0.001': 0.05430232944805175, '0.002': 0.05430760047342628, '0.005': 0.054322615390084684, '0.01': 0.05434444995168596, '0.02': 0.0543785135326907, '0.04': 0.05441623655129224, '0.08': 0.05443264200799167, '0.16': 0.05429031683858484, '0.32': 0.05401329753063619, '0.64': 0.053710765777528285, '1.28': 0.05348203491680324}     |       0.0800 | False         |             nan      |            nan      |                0.0484 |               0.9993 |              nan      |             nan      |                0.0447 |               0.9993 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed45   | trace_moe   | MQTT-DDoS-Publish_Flood |     45 | odin      | {'0.0': 0.0541105785401538, '0.0005': 0.054113502788357436, '0.001': 0.05411645255852491, '0.002': 0.05412215363457799, '0.005': 0.05413806050680578, '0.01': 0.054159413102827965, '0.02': 0.05418915344309062}                                                                                                                                                                                    |       0.0200 | True          |               0.3078 |              0.9991 |                0.3630 |               0.9931 |              nan      |             nan      |              nan      |             nan      |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed45   | trace_moe   | MQTT-DDoS-Publish_Flood |     45 | odin_wide | {'0.0': 0.0541105785401538, '0.0005': 0.054113502788357436, '0.001': 0.05411645255852491, '0.002': 0.05412215363457799, '0.005': 0.05413806050680578, '0.01': 0.054159413102827965, '0.02': 0.05418915344309062, '0.04': 0.05421835102979094, '0.08': 0.054195845117233694, '0.16': 0.05405648282524198, '0.32': 0.05383864349592477, '0.64': 0.05355618976224214, '1.28': 0.05332326498329639}     |       0.0400 | False         |             nan      |            nan      |                0.3630 |               0.9931 |                0.3565 |               0.9941 |              nan      |             nan      |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed46   | trace_moe   | MQTT-DDoS-Publish_Flood |     46 | odin      | {'0.0': 0.05411172900740057, '0.0005': 0.05411690748613328, '0.001': 0.054122054811380806, '0.002': 0.054132095198147, '0.005': 0.05416019886750728, '0.01': 0.054198955886252224, '0.02': 0.054252227267064156}                                                                                                                                                                                    |       0.0200 | True          |               0.3145 |              0.9943 |                0.3209 |               0.9743 |              nan      |             nan      |              nan      |             nan      |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed46   | trace_moe   | MQTT-DDoS-Publish_Flood |     46 | odin_wide | {'0.0': 0.05411172900740057, '0.0005': 0.05411690748613328, '0.001': 0.054122054811380806, '0.002': 0.054132095198147, '0.005': 0.05416019886750728, '0.01': 0.054198955886252224, '0.02': 0.054252227267064156, '0.04': 0.05430625253021717, '0.08': 0.05432508513648063, '0.16': 0.05419683674611151, '0.32': 0.0538172294229269, '0.64': 0.05359047571029514, '1.28': 0.05340713611226529}       |       0.0800 | False         |             nan      |            nan      |                0.3209 |               0.9743 |              nan      |             nan      |                0.2692 |               0.9783 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed42       | trace_moe   | MQTT-Malformed_Data     |     42 | odin      | {'0.0': 0.05419468065481633, '0.0005': 0.054201600752584636, '0.001': 0.0542084108158946, '0.002': 0.054221702641248704, '0.005': 0.05425867405552417, '0.01': 0.054309062337502836, '0.02': 0.05437024484295398}                                                                                                                                                                                   |       0.0200 | True          |               0.9450 |              0.2870 |                0.9376 |               0.2489 |              nan      |             nan      |              nan      |             nan      |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed42       | trace_moe   | MQTT-Malformed_Data     |     42 | odin_wide | {'0.0': 0.05419468065481633, '0.0005': 0.054201600752584636, '0.001': 0.0542084108158946, '0.002': 0.054221702641248704, '0.005': 0.05425867405552417, '0.01': 0.054309062337502836, '0.02': 0.05437024484295398, '0.04': 0.05439986816085875, '0.08': 0.05433395197056234, '0.16': 0.054138456078991294, '0.32': 0.05385351349934936, '0.64': 0.05348712392840534, '1.28': 0.05322103462871164}    |       0.0400 | False         |             nan      |            nan      |                0.9376 |               0.2489 |                0.9202 |               0.2443 |              nan      |             nan      |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed43       | trace_moe   | MQTT-Malformed_Data     |     43 | odin      | {'0.0': 0.053922238139621916, '0.0005': 0.05392604881152511, '0.001': 0.053929802359081805, '0.002': 0.05393714118078351, '0.005': 0.05395851191822439, '0.01': 0.05399020175859332, '0.02': 0.054037839042954144}                                                                                                                                                                                  |       0.0200 | True          |               0.9556 |              0.1184 |                0.9606 |               0.1912 |              nan      |             nan      |              nan      |             nan      |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed43       | trace_moe   | MQTT-Malformed_Data     |     43 | odin_wide | {'0.0': 0.053922238139621916, '0.0005': 0.05392604881152511, '0.001': 0.053929802359081805, '0.002': 0.05393714118078351, '0.005': 0.05395851191822439, '0.01': 0.05399020175859332, '0.02': 0.054037839042954144, '0.04': 0.05408244425915182, '0.08': 0.05408217238020152, '0.16': 0.0539733840636909, '0.32': 0.0537527430575341, '0.64': 0.0534319784168154, '1.28': 0.053305751408822835}      |       0.0400 | False         |             nan      |            nan      |                0.9606 |               0.1912 |                0.9474 |               0.3276 |              nan      |             nan      |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed44       | trace_moe   | MQTT-Malformed_Data     |     44 | odin      | {'0.0': 0.054346330465003846, '0.0005': 0.054352547482587395, '0.001': 0.05435869434811175, '0.002': 0.05437057219389826, '0.005': 0.05440279693081975, '0.01': 0.0544448068190366, '0.02': 0.05449900407288223}                                                                                                                                                                                    |       0.0200 | True          |               0.9683 |              0.1379 |                0.9614 |               0.2116 |              nan      |             nan      |              nan      |             nan      |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed44       | trace_moe   | MQTT-Malformed_Data     |     44 | odin_wide | {'0.0': 0.054346330465003846, '0.0005': 0.054352547482587395, '0.001': 0.05435869434811175, '0.002': 0.05437057219389826, '0.005': 0.05440279693081975, '0.01': 0.0544448068190366, '0.02': 0.05449900407288223, '0.04': 0.0545501325648278, '0.08': 0.05456267354283482, '0.16': 0.054425089025124905, '0.32': 0.05414685425646603, '0.64': 0.05387431102991104, '1.28': 0.05364625970888883}      |       0.0800 | False         |             nan      |            nan      |                0.9614 |               0.2116 |              nan      |             nan      |                0.9508 |               0.3081 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed45       | trace_moe   | MQTT-Malformed_Data     |     45 | odin      | {'0.0': 0.05396932186298072, '0.0005': 0.05397289746589959, '0.001': 0.053976438368670644, '0.002': 0.05398345304708928, '0.005': 0.054003584383800624, '0.01': 0.054032464258186516, '0.02': 0.05407355484552681}                                                                                                                                                                                  |       0.0200 | True          |               0.8763 |              0.5747 |                0.8493 |               0.5876 |              nan      |             nan      |              nan      |             nan      |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed45       | trace_moe   | MQTT-Malformed_Data     |     45 | odin_wide | {'0.0': 0.05396932186298072, '0.0005': 0.05397289746589959, '0.001': 0.053976438368670644, '0.002': 0.05398345304708928, '0.005': 0.054003584383800624, '0.01': 0.054032464258186516, '0.02': 0.05407355484552681, '0.04': 0.054111656283959746, '0.08': 0.054108268621005116, '0.16': 0.05395144560821354, '0.32': 0.05376636742576957, '0.64': 0.05347337695043534, '1.28': 0.05326574045605958}  |       0.0400 | False         |             nan      |            nan      |                0.8493 |               0.5876 |                0.8218 |               0.5902 |              nan      |             nan      |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed46       | trace_moe   | MQTT-Malformed_Data     |     46 | odin      | {'0.0': 0.05449487289134413, '0.0005': 0.05450079777613282, '0.001': 0.05450668889489025, '0.002': 0.054518189495429394, '0.005': 0.05455024085603655, '0.01': 0.054595259962789716, '0.02': 0.05465286542940885}                                                                                                                                                                                   |       0.0200 | True          |               0.9657 |              0.1767 |                0.9581 |               0.1806 |              nan      |             nan      |              nan      |             nan      |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed46       | trace_moe   | MQTT-Malformed_Data     |     46 | odin_wide | {'0.0': 0.05449487289134413, '0.0005': 0.05450079777613282, '0.001': 0.05450668889489025, '0.002': 0.054518189495429394, '0.005': 0.05455024085603655, '0.01': 0.054595259962789716, '0.02': 0.05465286542940885, '0.04': 0.054662318837270144, '0.08': 0.05461052036453039, '0.16': 0.05442550523076206, '0.32': 0.054037282606214286, '0.64': 0.05366867770757526, '1.28': 0.053467393801920116}  |       0.0400 | False         |             nan      |            nan      |                0.9581 |               0.1806 |                0.9528 |               0.2913 |              nan      |             nan      |
| trace_moe_loao_T16_Recon-VulScan_seed42             | trace_moe   | Recon-VulScan           |     42 | odin      | {'0.0': 0.05400569329615682, '0.0005': 0.05401086194366217, '0.001': 0.05401590929329395, '0.002': 0.05402553251776844, '0.005': 0.054051536265201865, '0.01': 0.0540856214819476, '0.02': 0.054125994617678225}                                                                                                                                                                                    |       0.0200 | True          |               0.8341 |              0.4911 |                0.8198 |               0.4808 |              nan      |             nan      |              nan      |             nan      |
| trace_moe_loao_T16_Recon-VulScan_seed42             | trace_moe   | Recon-VulScan           |     42 | odin_wide | {'0.0': 0.05400569329615682, '0.0005': 0.05401086194366217, '0.001': 0.05401590929329395, '0.002': 0.05402553251776844, '0.005': 0.054051536265201865, '0.01': 0.0540856214819476, '0.02': 0.054125994617678225, '0.04': 0.05415148453842848, '0.08': 0.054132632849179206, '0.16': 0.0539581417536363, '0.32': 0.05371477100905031, '0.64': 0.05352510021962226, '1.28': 0.05334178649578244}      |       0.0400 | False         |             nan      |            nan      |                0.8198 |               0.4808 |                0.8043 |               0.4767 |              nan      |             nan      |
| trace_moe_loao_T16_Recon-VulScan_seed43             | trace_moe   | Recon-VulScan           |     43 | odin      | {'0.0': 0.05420619188547134, '0.0005': 0.054210165887139734, '0.001': 0.054214058651402594, '0.002': 0.0542215214850381, '0.005': 0.05424113980643451, '0.01': 0.05426569560356438, '0.02': 0.0542947582943365}                                                                                                                                                                                     |       0.0200 | True          |               0.8700 |              0.5152 |                0.8629 |               0.4286 |              nan      |             nan      |              nan      |             nan      |
| trace_moe_loao_T16_Recon-VulScan_seed43             | trace_moe   | Recon-VulScan           |     43 | odin_wide | {'0.0': 0.05420619188547134, '0.0005': 0.054210165887139734, '0.001': 0.054214058651402594, '0.002': 0.0542215214850381, '0.005': 0.05424113980643451, '0.01': 0.05426569560356438, '0.02': 0.0542947582943365, '0.04': 0.054312116032466294, '0.08': 0.054286843014881014, '0.16': 0.05412245016209781, '0.32': 0.05387378540914506, '0.64': 0.05360967911928892, '1.28': 0.05346947800181806}     |       0.0400 | False         |             nan      |            nan      |                0.8629 |               0.4286 |                0.8410 |               0.5444 |              nan      |             nan      |
| trace_moe_loao_T16_Recon-VulScan_seed44             | trace_moe   | Recon-VulScan           |     44 | odin      | {'0.0': 0.05430361001770943, '0.0005': 0.05430741051137447, '0.001': 0.05431135221701115, '0.002': 0.054318977539427576, '0.005': 0.05434023813102394, '0.01': 0.05436863063443452, '0.02': 0.054407944441773}                                                                                                                                                                                      |       0.0200 | True          |               0.9044 |              0.3040 |                0.9103 |               0.2840 |              nan      |             nan      |              nan      |             nan      |
| trace_moe_loao_T16_Recon-VulScan_seed44             | trace_moe   | Recon-VulScan           |     44 | odin_wide | {'0.0': 0.05430361001770943, '0.0005': 0.05430741051137447, '0.001': 0.05431135221701115, '0.002': 0.054318977539427576, '0.005': 0.05434023813102394, '0.01': 0.05436863063443452, '0.02': 0.054407944441773, '0.04': 0.05444525078274309, '0.08': 0.054445478378422556, '0.16': 0.054345773520506915, '0.32': 0.05418263005446643, '0.64': 0.05373873170819134, '1.28': 0.053495678409188986}     |       0.0800 | False         |             nan      |            nan      |                0.9103 |               0.2840 |              nan      |             nan      |                0.9110 |               0.2754 |
| trace_moe_loao_T16_Recon-VulScan_seed45             | trace_moe   | Recon-VulScan           |     45 | odin      | {'0.0': 0.05395148579590023, '0.0005': 0.05395496152415872, '0.001': 0.05395821775514632, '0.002': 0.05396467912755907, '0.005': 0.05398175766505301, '0.01': 0.054004142812639475, '0.02': 0.05403439794424921}                                                                                                                                                                                    |       0.0200 | True          |               0.7925 |              0.9073 |                0.8202 |               0.8266 |              nan      |             nan      |              nan      |             nan      |
| trace_moe_loao_T16_Recon-VulScan_seed45             | trace_moe   | Recon-VulScan           |     45 | odin_wide | {'0.0': 0.05395148579590023, '0.0005': 0.05395496152415872, '0.001': 0.05395821775514632, '0.002': 0.05396467912755907, '0.005': 0.05398175766505301, '0.01': 0.054004142812639475, '0.02': 0.05403439794424921, '0.04': 0.054060577359981835, '0.08': 0.054010367923229934, '0.16': 0.05381782348100096, '0.32': 0.05364079268369824, '0.64': 0.05345341661702842, '1.28': 0.053295335016585885}   |       0.0400 | False         |             nan      |            nan      |                0.8202 |               0.8266 |                0.8250 |               0.7887 |              nan      |             nan      |
| trace_moe_loao_T16_Recon-VulScan_seed46             | trace_moe   | Recon-VulScan           |     46 | odin      | {'0.0': 0.05455391342435032, '0.0005': 0.054560300685837865, '0.001': 0.05456660484690219, '0.002': 0.054578935388661924, '0.005': 0.054613356777839364, '0.01': 0.05466111963000148, '0.02': 0.05472502545174211}                                                                                                                                                                                  |       0.0200 | True          |               0.9356 |              0.2205 |                0.9435 |               0.2117 |              nan      |             nan      |              nan      |             nan      |
| trace_moe_loao_T16_Recon-VulScan_seed46             | trace_moe   | Recon-VulScan           |     46 | odin_wide | {'0.0': 0.05455391342435032, '0.0005': 0.054560300685837865, '0.001': 0.05456660484690219, '0.002': 0.054578935388661924, '0.005': 0.054613356777839364, '0.01': 0.05466111963000148, '0.02': 0.05472502545174211, '0.04': 0.054775053426809606, '0.08': 0.0547274000948295, '0.16': 0.054396388182789086, '0.32': 0.05387470280919224, '0.64': 0.05351012005470693, '1.28': 0.053366677224077286}  |       0.0400 | False         |             nan      |            nan      |                0.9435 |               0.2117 |                0.9415 |               0.2079 |              nan      |             nan      |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed42            | trace_moe   | TCP_IP-DoS-UDP          |     42 | odin      | {'0.0': 0.05399095009546727, '0.0005': 0.0539945976221934, '0.001': 0.053998182607628405, '0.002': 0.05400539345219731, '0.005': 0.05403328680023551, '0.01': 0.054052606571279464, '0.02': 0.05408786029201001}                                                                                                                                                                                    |       0.0200 | True          |               0.5275 |              0.6603 |                0.4073 |               0.7287 |              nan      |             nan      |              nan      |             nan      |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed42            | trace_moe   | TCP_IP-DoS-UDP          |     42 | odin_wide | {'0.0': 0.05399095009546727, '0.0005': 0.0539945976221934, '0.001': 0.053998182607628405, '0.002': 0.05400539345219731, '0.005': 0.05403328680023551, '0.01': 0.054052606571279464, '0.02': 0.05408786029201001, '0.04': 0.054123757939785716, '0.08': 0.054151390350237485, '0.16': 0.05408468997869641, '0.32': 0.053989349249377844, '0.64': 0.05368511544503272, '1.28': 0.053400294220633804}  |       0.0800 | False         |             nan      |            nan      |                0.4073 |               0.7287 |              nan      |             nan      |                0.3237 |               0.8865 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed43            | trace_moe   | TCP_IP-DoS-UDP          |     43 | odin      | {'0.0': 0.05465074271801859, '0.0005': 0.05465642803385854, '0.001': 0.054662084161117674, '0.002': 0.05467310440763831, '0.005': 0.0547034081954509, '0.01': 0.05474357048850507, '0.02': 0.054793893169984224}                                                                                                                                                                                    |       0.0200 | True          |               0.2458 |              0.7679 |                0.2442 |               0.7686 |              nan      |             nan      |              nan      |             nan      |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed43            | trace_moe   | TCP_IP-DoS-UDP          |     43 | odin_wide | {'0.0': 0.05465074271801859, '0.0005': 0.05465642803385854, '0.001': 0.054662084161117674, '0.002': 0.05467310440763831, '0.005': 0.0547034081954509, '0.01': 0.05474357048850507, '0.02': 0.054793893169984224, '0.04': 0.054832623827271165, '0.08': 0.0548081698698923, '0.16': 0.05468486937973648, '0.32': 0.05451997327972204, '0.64': 0.05421840793769807, '1.28': 0.05382305677086115}      |       0.0400 | False         |             nan      |            nan      |                0.2442 |               0.7686 |                0.2431 |               0.7661 |              nan      |             nan      |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed44            | trace_moe   | TCP_IP-DoS-UDP          |     44 | odin      | {'0.0': 0.05404165124800056, '0.0005': 0.05404763896130026, '0.001': 0.054053501396998764, '0.002': 0.054064801244065167, '0.005': 0.05409882105961442, '0.01': 0.05414960778709501, '0.02': 0.05422862612381577}                                                                                                                                                                                   |       0.0200 | True          |               0.0824 |              0.9982 |                0.1124 |               0.9944 |              nan      |             nan      |              nan      |             nan      |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed44            | trace_moe   | TCP_IP-DoS-UDP          |     44 | odin_wide | {'0.0': 0.05404165124800056, '0.0005': 0.05404763896130026, '0.001': 0.054053501396998764, '0.002': 0.054064801244065167, '0.005': 0.05409882105961442, '0.01': 0.05414960778709501, '0.02': 0.05422862612381577, '0.04': 0.05430120005402714, '0.08': 0.05422826960161328, '0.16': 0.05405535893309862, '0.32': 0.05374740076381713, '0.64': 0.053674856957234444, '1.28': 0.05351751547083258}    |       0.0400 | False         |             nan      |            nan      |                0.1124 |               0.9944 |                0.1165 |               0.9935 |              nan      |             nan      |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed45            | trace_moe   | TCP_IP-DoS-UDP          |     45 | odin      | {'0.0': 0.05391586320325732, '0.0005': 0.0539175076989457, '0.001': 0.0539191482655704, '0.002': 0.05392242515254766, '0.005': 0.05393123736064881, '0.01': 0.05394190120715648, '0.02': 0.05394301582742483}                                                                                                                                                                                       |       0.0200 | True          |               0.4582 |              0.5747 |                0.5098 |               0.5082 |              nan      |             nan      |              nan      |             nan      |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed45            | trace_moe   | TCP_IP-DoS-UDP          |     45 | odin_wide | {'0.0': 0.05391586320325732, '0.0005': 0.0539175076989457, '0.001': 0.0539191482655704, '0.002': 0.05392242515254766, '0.005': 0.05393123736064881, '0.01': 0.05394190120715648, '0.02': 0.05394301582742483, '0.04': 0.0539515383630991, '0.08': 0.053890831942483786, '0.16': 0.053779912550002335, '0.32': 0.053667406492680314, '0.64': 0.05347231921609491, '1.28': 0.053317916925251486}      |       0.0400 | False         |             nan      |            nan      |                0.5098 |               0.5082 |                0.5239 |               0.5047 |              nan      |             nan      |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed46            | trace_moe   | TCP_IP-DoS-UDP          |     46 | odin      | {'0.0': 0.05392232566215098, '0.0005': 0.053926037999615074, '0.001': 0.05392974667903036, '0.002': 0.05393703066390008, '0.005': 0.05395787481237203, '0.01': 0.05398746812324971, '0.02': 0.05403048818167299}                                                                                                                                                                                    |       0.0200 | True          |               0.8745 |              0.2524 |                0.8601 |               0.4219 |              nan      |             nan      |              nan      |             nan      |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed46            | trace_moe   | TCP_IP-DoS-UDP          |     46 | odin_wide | {'0.0': 0.05392232566215098, '0.0005': 0.053926037999615074, '0.001': 0.05392974667903036, '0.002': 0.05393703066390008, '0.005': 0.05395787481237203, '0.01': 0.05398746812324971, '0.02': 0.05403048818167299, '0.04': 0.0540714001968503, '0.08': 0.054058933993801475, '0.16': 0.05396827035713941, '0.32': 0.05375296055208892, '0.64': 0.05344253487493843, '1.28': 0.05324435892608017}      |       0.0400 | False         |             nan      |            nan      |                0.8601 |               0.4219 |                0.8446 |               0.4200 |              nan      |             nan      |
| transformer_loao_T16_ARP_Spoofing_seed42            | transformer | ARP_Spoofing            |     42 | odin      | {'0.0': 0.05320569161660969, '0.0005': 0.053206440851278604, '0.001': 0.05320718436725438, '0.002': 0.053208653848990796, '0.005': 0.053212900579907, '0.01': 0.05321932369563728, '0.02': 0.0532298838371411}                                                                                                                                                                                      |       0.0200 | True          |               0.9466 |              0.1079 |                0.9236 |               0.9271 |              nan      |             nan      |              nan      |             nan      |
| transformer_loao_T16_ARP_Spoofing_seed42            | transformer | ARP_Spoofing            |     42 | odin_wide | {'0.0': 0.05320569161660969, '0.0005': 0.053206440851278604, '0.001': 0.05320718436725438, '0.002': 0.053208653848990796, '0.005': 0.053212900579907, '0.01': 0.05321932369563728, '0.02': 0.0532298838371411, '0.04': 0.05324243922904134, '0.08': 0.053228202999942006, '0.16': 0.053153237451985476, '0.32': 0.05312876111268997, '0.64': 0.05311026524435729, '1.28': 0.053088410921022296}     |       0.0400 | False         |             nan      |            nan      |                0.9236 |               0.9271 |                0.9071 |               0.9839 |              nan      |             nan      |
| transformer_loao_T16_ARP_Spoofing_seed43            | transformer | ARP_Spoofing            |     43 | odin      | {'0.0': 0.053282600025460126, '0.0005': 0.053283086186274885, '0.001': 0.05328356316741556, '0.002': 0.05328449017368257, '0.005': 0.053287044503726066, '0.01': 0.05329049690999091, '0.02': 0.053294555991888044}                                                                                                                                                                                 |       0.0200 | True          |               0.9221 |              0.9431 |                0.9070 |               0.9902 |              nan      |             nan      |              nan      |             nan      |
| transformer_loao_T16_ARP_Spoofing_seed43            | transformer | ARP_Spoofing            |     43 | odin_wide | {'0.0': 0.053282600025460126, '0.0005': 0.053283086186274885, '0.001': 0.05328356316741556, '0.002': 0.05328449017368257, '0.005': 0.053287044503726066, '0.01': 0.05329049690999091, '0.02': 0.053294555991888044, '0.04': 0.05329483545199037, '0.08': 0.053270725932717325, '0.16': 0.05325142889730632, '0.32': 0.05320113993398845, '0.64': 0.05313068676982075, '1.28': 0.053080770502053204} |       0.0400 | False         |             nan      |            nan      |                0.9070 |               0.9902 |                0.8923 |               0.9925 |              nan      |             nan      |
| transformer_loao_T16_ARP_Spoofing_seed44            | transformer | ARP_Spoofing            |     44 | odin      | {'0.0': 0.053232893090322614, '0.0005': 0.053233483878709374, '0.001': 0.05323406919278204, '0.002': 0.053235221313126385, '0.005': 0.05323849781174213, '0.01': 0.05324328060075641, '0.02': 0.05325051931869239}                                                                                                                                                                                  |       0.0200 | True          |               0.9343 |              0.2689 |                0.9332 |               0.7934 |              nan      |             nan      |              nan      |             nan      |
| transformer_loao_T16_ARP_Spoofing_seed44            | transformer | ARP_Spoofing            |     44 | odin_wide | {'0.0': 0.053232893090322614, '0.0005': 0.053233483878709374, '0.001': 0.05323406919278204, '0.002': 0.053235221313126385, '0.005': 0.05323849781174213, '0.01': 0.05324328060075641, '0.02': 0.05325051931869239, '0.04': 0.053256686425209046, '0.08': 0.0532391959996894, '0.16': 0.05318482211828232, '0.32': 0.05313865639604628, '0.64': 0.05312688780482858, '1.28': 0.0531137579984963}     |       0.0400 | False         |             nan      |            nan      |                0.9332 |               0.7934 |                0.9237 |               0.9861 |              nan      |             nan      |
| transformer_loao_T16_ARP_Spoofing_seed45            | transformer | ARP_Spoofing            |     45 | odin      | {'0.0': 0.05333251425772905, '0.0005': 0.05333315964732319, '0.001': 0.05333378963917494, '0.002': 0.05333499932345003, '0.005': 0.05333819209039211, '0.01': 0.0533423018399626, '0.02': 0.053347342622093855}                                                                                                                                                                                     |       0.0200 | True          |               0.9393 |              0.6715 |                0.9284 |               0.8795 |              nan      |             nan      |              nan      |             nan      |
| transformer_loao_T16_ARP_Spoofing_seed45            | transformer | ARP_Spoofing            |     45 | odin_wide | {'0.0': 0.05333251425772905, '0.0005': 0.05333315964732319, '0.001': 0.05333378963917494, '0.002': 0.05333499932345003, '0.005': 0.05333819209039211, '0.01': 0.0533423018399626, '0.02': 0.053347342622093855, '0.04': 0.053349585932120684, '0.08': 0.05333371396251023, '0.16': 0.05326737188864499, '0.32': 0.05318435426801443, '0.64': 0.05314599984381348, '1.28': 0.0531184810206294}       |       0.0400 | False         |             nan      |            nan      |                0.9284 |               0.8795 |                0.9200 |               0.9869 |              nan      |             nan      |
| transformer_loao_T16_ARP_Spoofing_seed46            | transformer | ARP_Spoofing            |     46 | odin      | {'0.0': 0.053287680815719066, '0.0005': 0.05328828940689564, '0.001': 0.053288887337222694, '0.002': 0.053290049777925015, '0.005': 0.0532932586748153, '0.01': 0.05329768415950239, '0.02': 0.05330366678610444}                                                                                                                                                                                   |       0.0200 | True          |               0.9716 |              0.0288 |                0.9651 |               0.0288 |              nan      |             nan      |              nan      |             nan      |
| transformer_loao_T16_ARP_Spoofing_seed46            | transformer | ARP_Spoofing            |     46 | odin_wide | {'0.0': 0.053287680815719066, '0.0005': 0.05328828940689564, '0.001': 0.053288887337222694, '0.002': 0.053290049777925015, '0.005': 0.0532932586748153, '0.01': 0.05329768415950239, '0.02': 0.05330366678610444, '0.04': 0.05330520056709647, '0.08': 0.05324662461411208, '0.16': 0.05315550186801702, '0.32': 0.05316278891786933, '0.64': 0.05314044636134058, '1.28': 0.0531183682249859}      |       0.0400 | False         |             nan      |            nan      |                0.9651 |               0.0288 |                0.9561 |               0.2209 |              nan      |             nan      |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed42 | transformer | MQTT-DDoS-Publish_Flood |     42 | odin      | {'0.0': 0.05328659226950258, '0.0005': 0.05328749304953963, '0.001': 0.05328838615529239, '0.002': 0.05329014867972583, '0.005': 0.05329522511698306, '0.01': 0.053302844292484226, '0.02': 0.05331457600761205}                                                                                                                                                                                    |       0.0200 | True          |               0.0700 |              0.9996 |                0.0750 |               0.9996 |              nan      |             nan      |              nan      |             nan      |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed42 | transformer | MQTT-DDoS-Publish_Flood |     42 | odin_wide | {'0.0': 0.05328659226950258, '0.0005': 0.05328749304953963, '0.001': 0.05328838615529239, '0.002': 0.05329014867972583, '0.005': 0.05329522511698306, '0.01': 0.053302844292484226, '0.02': 0.05331457600761205, '0.04': 0.053323942979611454, '0.08': 0.053284153821878136, '0.16': 0.05313487658239901, '0.32': 0.053085546102374793, '0.64': 0.05306597135532647, '1.28': 0.053047262377478185}  |       0.0400 | False         |             nan      |            nan      |                0.0750 |               0.9996 |                0.0701 |               0.9996 |              nan      |             nan      |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed43 | transformer | MQTT-DDoS-Publish_Flood |     43 | odin      | {'0.0': 0.05328083911370486, '0.0005': 0.05328171763718128, '0.001': 0.053282583706453446, '0.002': 0.05328427953422069, '0.005': 0.05328904854319989, '0.01': 0.053295757519453764, '0.02': 0.05330383543036878}                                                                                                                                                                                   |       0.0200 | True          |               0.0144 |              0.9998 |                0.0135 |               0.9998 |              nan      |             nan      |              nan      |             nan      |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed43 | transformer | MQTT-DDoS-Publish_Flood |     43 | odin_wide | {'0.0': 0.05328083911370486, '0.0005': 0.05328171763718128, '0.001': 0.053282583706453446, '0.002': 0.05328427953422069, '0.005': 0.05328904854319989, '0.01': 0.053295757519453764, '0.02': 0.05330383543036878, '0.04': 0.053296149379201234, '0.08': 0.053296272849291566, '0.16': 0.0532130010355264, '0.32': 0.053170351875573396, '0.64': 0.05313510825168341, '1.28': 0.053105549222975966}  |       0.0200 | False         |             nan      |            nan      |                0.0135 |               0.9998 |              nan      |             nan      |              nan      |             nan      |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed44 | transformer | MQTT-DDoS-Publish_Flood |     44 | odin      | {'0.0': 0.05330702080260962, '0.0005': 0.05330785791128874, '0.001': 0.053308676963299516, '0.002': 0.053310259823687374, '0.005': 0.05331452744733542, '0.01': 0.05332003007587045, '0.02': 0.053326210683584216}                                                                                                                                                                                  |       0.0200 | True          |               0.1144 |              0.9994 |                0.1487 |               0.9933 |              nan      |             nan      |              nan      |             nan      |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed44 | transformer | MQTT-DDoS-Publish_Flood |     44 | odin_wide | {'0.0': 0.05330702080260962, '0.0005': 0.05330785791128874, '0.001': 0.053308676963299516, '0.002': 0.053310259823687374, '0.005': 0.05331452744733542, '0.01': 0.05332003007587045, '0.02': 0.053326210683584216, '0.04': 0.05332588764112443, '0.08': 0.053291972292400895, '0.16': 0.05325413080640137, '0.32': 0.053201351590454575, '0.64': 0.05312855369094759, '1.28': 0.053100262674316764} |       0.0200 | False         |             nan      |            nan      |                0.1487 |               0.9933 |              nan      |             nan      |              nan      |             nan      |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed45 | transformer | MQTT-DDoS-Publish_Flood |     45 | odin      | {'0.0': 0.05340367570053786, '0.0005': 0.05340449798218906, '0.001': 0.05340530827790499, '0.002': 0.05340689016394317, '0.005': 0.05341129967868328, '0.01': 0.053417412676289674, '0.02': 0.05342536646761}                                                                                                                                                                                       |       0.0200 | True          |               0.0575 |              0.9995 |                0.0546 |               0.9994 |              nan      |             nan      |              nan      |             nan      |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed45 | transformer | MQTT-DDoS-Publish_Flood |     45 | odin_wide | {'0.0': 0.05340367570053786, '0.0005': 0.05340449798218906, '0.001': 0.05340530827790499, '0.002': 0.05340689016394317, '0.005': 0.05341129967868328, '0.01': 0.053417412676289674, '0.02': 0.05342536646761, '0.04': 0.05342947300672531, '0.08': 0.05339461470581591, '0.16': 0.05326288736555725, '0.32': 0.053257837515510616, '0.64': 0.05322748948503286, '1.28': 0.053208856658637525}       |       0.0400 | False         |             nan      |            nan      |                0.0546 |               0.9994 |                0.0432 |               0.9993 |              nan      |             nan      |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed46 | transformer | MQTT-DDoS-Publish_Flood |     46 | odin      | {'0.0': 0.0534058346670121, '0.0005': 0.05340661677960307, '0.001': 0.05340738282799721, '0.002': 0.05340886339135468, '0.005': 0.0534128478474915, '0.01': 0.05341798013132065, '0.02': 0.05342416517753154}                                                                                                                                                                                       |       0.0200 | True          |               0.0786 |              0.9992 |                0.0727 |               0.9990 |              nan      |             nan      |              nan      |             nan      |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed46 | transformer | MQTT-DDoS-Publish_Flood |     46 | odin_wide | {'0.0': 0.0534058346670121, '0.0005': 0.05340661677960307, '0.001': 0.05340738282799721, '0.002': 0.05340886339135468, '0.005': 0.0534128478474915, '0.01': 0.05341798013132065, '0.02': 0.05342416517753154, '0.04': 0.05342619315776974, '0.08': 0.05339869650304317, '0.16': 0.05335299986973405, '0.32': 0.05329771819338203, '0.64': 0.05322439617644995, '1.28': 0.05319986340906471}         |       0.0400 | False         |             nan      |            nan      |                0.0727 |               0.9990 |                0.0623 |               0.9989 |              nan      |             nan      |
| transformer_loao_T16_MQTT-Malformed_Data_seed42     | transformer | MQTT-Malformed_Data     |     42 | odin      | {'0.0': 0.05327355933617801, '0.0005': 0.05327441218364984, '0.001': 0.05327525233067572, '0.002': 0.05327689388766885, '0.005': 0.05328148687351495, '0.01': 0.05328809561673552, '0.02': 0.05329766591582447}                                                                                                                                                                                     |       0.0200 | True          |               0.8750 |              0.6344 |                0.8565 |               0.6779 |              nan      |             nan      |              nan      |             nan      |
| transformer_loao_T16_MQTT-Malformed_Data_seed42     | transformer | MQTT-Malformed_Data     |     42 | odin_wide | {'0.0': 0.05327355933617801, '0.0005': 0.05327441218364984, '0.001': 0.05327525233067572, '0.002': 0.05327689388766885, '0.005': 0.05328148687351495, '0.01': 0.05328809561673552, '0.02': 0.05329766591582447, '0.04': 0.0533034222073853, '0.08': 0.053259969078190625, '0.16': 0.05313269675280899, '0.32': 0.05309260838981718, '0.64': 0.05306735293772072, '1.28': 0.05305168733913451}       |       0.0400 | False         |             nan      |            nan      |                0.8565 |               0.6779 |                0.8332 |               0.8254 |              nan      |             nan      |
| transformer_loao_T16_MQTT-Malformed_Data_seed43     | transformer | MQTT-Malformed_Data     |     43 | odin      | {'0.0': 0.053242339222691955, '0.0005': 0.053243565542437137, '0.001': 0.0532447788676247, '0.002': 0.053247161876410244, '0.005': 0.05325391250476241, '0.01': 0.053263402743265034, '0.02': 0.053275368814729156}                                                                                                                                                                                 |       0.0200 | True          |               0.8394 |              0.7345 |                0.8355 |               0.7549 |              nan      |             nan      |              nan      |             nan      |
| transformer_loao_T16_MQTT-Malformed_Data_seed43     | transformer | MQTT-Malformed_Data     |     43 | odin_wide | {'0.0': 0.053242339222691955, '0.0005': 0.053243565542437137, '0.001': 0.0532447788676247, '0.002': 0.053247161876410244, '0.005': 0.05325391250476241, '0.01': 0.053263402743265034, '0.02': 0.053275368814729156, '0.04': 0.05327576375436038, '0.08': 0.05321662639658898, '0.16': 0.053195112312212585, '0.32': 0.05315060890708119, '0.64': 0.05307404515203089, '1.28': 0.053047936301119626} |       0.0400 | False         |             nan      |            nan      |                0.8355 |               0.7549 |                0.8010 |               0.8552 |              nan      |             nan      |
| transformer_loao_T16_MQTT-Malformed_Data_seed44     | transformer | MQTT-Malformed_Data     |     44 | odin      | {'0.0': 0.05322526949699968, '0.0005': 0.05322633740492165, '0.001': 0.0532273893436417, '0.002': 0.05322943893261254, '0.005': 0.05323507082667202, '0.01': 0.05324249884597957, '0.02': 0.053251270675845445}                                                                                                                                                                                     |       0.0200 | True          |               0.7751 |              0.9416 |                0.7286 |               0.9864 |              nan      |             nan      |              nan      |             nan      |
| transformer_loao_T16_MQTT-Malformed_Data_seed44     | transformer | MQTT-Malformed_Data     |     44 | odin_wide | {'0.0': 0.05322526949699968, '0.0005': 0.05322633740492165, '0.001': 0.0532273893436417, '0.002': 0.05322943893261254, '0.005': 0.05323507082667202, '0.01': 0.05324249884597957, '0.02': 0.053251270675845445, '0.04': 0.05325231079664081, '0.08': 0.05320046952944249, '0.16': 0.053145224490202966, '0.32': 0.0531453495176509, '0.64': 0.05312415598370135, '1.28': 0.05311682345941663}       |       0.0400 | False         |             nan      |            nan      |                0.7286 |               0.9864 |                0.6968 |               0.9864 |              nan      |             nan      |
| transformer_loao_T16_MQTT-Malformed_Data_seed45     | transformer | MQTT-Malformed_Data     |     45 | odin      | {'0.0': 0.05344593440387398, '0.0005': 0.05344684339668602, '0.001': 0.053447743189148605, '0.002': 0.05344951363690197, '0.005': 0.05345456548966467, '0.01': 0.05346193129271269, '0.02': 0.053472976344451306}                                                                                                                                                                                   |       0.0200 | True          |               0.8790 |              0.8431 |                0.8421 |               0.7461 |              nan      |             nan      |              nan      |             nan      |
| transformer_loao_T16_MQTT-Malformed_Data_seed45     | transformer | MQTT-Malformed_Data     |     45 | odin_wide | {'0.0': 0.05344593440387398, '0.0005': 0.05344684339668602, '0.001': 0.053447743189148605, '0.002': 0.05344951363690197, '0.005': 0.05345456548966467, '0.01': 0.05346193129271269, '0.02': 0.053472976344451306, '0.04': 0.05348322213701904, '0.08': 0.053440257952734826, '0.16': 0.05327852269615978, '0.32': 0.05324414467997849, '0.64': 0.05325251130145043, '1.28': 0.053222165659070016}   |       0.0400 | False         |             nan      |            nan      |                0.8421 |               0.7461 |                0.8518 |               0.6538 |              nan      |             nan      |
| transformer_loao_T16_MQTT-Malformed_Data_seed46     | transformer | MQTT-Malformed_Data     |     46 | odin      | {'0.0': 0.0533322359925136, '0.0005': 0.053333297936618326, '0.001': 0.053334342790953816, '0.002': 0.053336376020126045, '0.005': 0.053341959890164437, '0.01': 0.05334949880354106, '0.02': 0.05335943612828851}                                                                                                                                                                                  |       0.0200 | True          |               0.9430 |              0.4093 |                0.9277 |               0.3703 |              nan      |             nan      |              nan      |             nan      |
| transformer_loao_T16_MQTT-Malformed_Data_seed46     | transformer | MQTT-Malformed_Data     |     46 | odin_wide | {'0.0': 0.0533322359925136, '0.0005': 0.053333297936618326, '0.001': 0.053334342790953816, '0.002': 0.053336376020126045, '0.005': 0.053341959890164437, '0.01': 0.05334949880354106, '0.02': 0.05335943612828851, '0.04': 0.053367662710696456, '0.08': 0.05335712122414261, '0.16': 0.05326474018674344, '0.32': 0.05316429861523211, '0.64': 0.05312098432667554, '1.28': 0.05308299012985081}   |       0.0400 | False         |             nan      |            nan      |                0.9277 |               0.3703 |                0.9158 |               0.3724 |              nan      |             nan      |
| transformer_loao_T16_Recon-VulScan_seed42           | transformer | Recon-VulScan           |     42 | odin      | {'0.0': 0.053319013987667856, '0.0005': 0.05331972302682698, '0.001': 0.05332042342629284, '0.002': 0.053321797911822795, '0.005': 0.05332569508366287, '0.01': 0.0533313713317737, '0.02': 0.05333976555764675}                                                                                                                                                                                    |       0.0200 | True          |               0.7985 |              0.8308 |                0.7763 |               0.8296 |              nan      |             nan      |              nan      |             nan      |
| transformer_loao_T16_Recon-VulScan_seed42           | transformer | Recon-VulScan           |     42 | odin_wide | {'0.0': 0.053319013987667856, '0.0005': 0.05331972302682698, '0.001': 0.05332042342629284, '0.002': 0.053321797911822795, '0.005': 0.05332569508366287, '0.01': 0.0533313713317737, '0.02': 0.05333976555764675, '0.04': 0.053346614082343875, '0.08': 0.05332402657475323, '0.16': 0.05323137743156403, '0.32': 0.053209963347762824, '0.64': 0.05319532287120819, '1.28': 0.053171805704943835}   |       0.0400 | False         |             nan      |            nan      |                0.7763 |               0.8296 |                0.7630 |               0.8312 |              nan      |             nan      |
| transformer_loao_T16_Recon-VulScan_seed43           | transformer | Recon-VulScan           |     43 | odin      | {'0.0': 0.05328194529209286, '0.0005': 0.05328298593536019, '0.001': 0.05328399329818785, '0.002': 0.0532859065996483, '0.005': 0.053290846046060325, '0.01': 0.05329688766617328, '0.02': 0.053303540940396486}                                                                                                                                                                                    |       0.0200 | True          |               0.8102 |              0.9868 |                0.7889 |               0.9416 |              nan      |             nan      |              nan      |             nan      |
| transformer_loao_T16_Recon-VulScan_seed43           | transformer | Recon-VulScan           |     43 | odin_wide | {'0.0': 0.05328194529209286, '0.0005': 0.05328298593536019, '0.001': 0.05328399329818785, '0.002': 0.0532859065996483, '0.005': 0.053290846046060325, '0.01': 0.05329688766617328, '0.02': 0.053303540940396486, '0.04': 0.05330685385297984, '0.08': 0.05328771125115454, '0.16': 0.05322828138489276, '0.32': 0.05316842125207186, '0.64': 0.053103036280535164, '1.28': 0.053066381170228126}    |       0.0400 | False         |             nan      |            nan      |                0.7889 |               0.9416 |                0.7534 |               0.9837 |              nan      |             nan      |
| transformer_loao_T16_Recon-VulScan_seed44           | transformer | Recon-VulScan           |     44 | odin      | {'0.0': 0.05331446721218527, '0.0005': 0.053315409453958275, '0.001': 0.053316322849504647, '0.002': 0.05331806107088923, '0.005': 0.05332256994824856, '0.01': 0.05332800611667335, '0.02': 0.053333748519979414}                                                                                                                                                                                  |       0.0200 | True          |               0.8355 |              0.7458 |                0.8277 |               0.6920 |              nan      |             nan      |              nan      |             nan      |
| transformer_loao_T16_Recon-VulScan_seed44           | transformer | Recon-VulScan           |     44 | odin_wide | {'0.0': 0.05331446721218527, '0.0005': 0.053315409453958275, '0.001': 0.053316322849504647, '0.002': 0.05331806107088923, '0.005': 0.05332256994824856, '0.01': 0.05332800611667335, '0.02': 0.053333748519979414, '0.04': 0.05333391288537532, '0.08': 0.05330383125450462, '0.16': 0.05321063889916986, '0.32': 0.05316471062116325, '0.64': 0.053109383504092694, '1.28': 0.05308807827942073}   |       0.0400 | False         |             nan      |            nan      |                0.8277 |               0.6920 |                0.7992 |               0.6861 |              nan      |             nan      |
| transformer_loao_T16_Recon-VulScan_seed45           | transformer | Recon-VulScan           |     45 | odin      | {'0.0': 0.05335678181629628, '0.0005': 0.053357608168199656, '0.001': 0.05335842742808163, '0.002': 0.05336004200056195, '0.005': 0.053364645695872605, '0.01': 0.05337133404314518, '0.02': 0.05338097704015672}                                                                                                                                                                                   |       0.0200 | True          |               0.8244 |              0.7872 |                0.7896 |               0.8018 |              nan      |             nan      |              nan      |             nan      |
| transformer_loao_T16_Recon-VulScan_seed45           | transformer | Recon-VulScan           |     45 | odin_wide | {'0.0': 0.05335678181629628, '0.0005': 0.053357608168199656, '0.001': 0.05335842742808163, '0.002': 0.05336004200056195, '0.005': 0.053364645695872605, '0.01': 0.05337133404314518, '0.02': 0.05338097704015672, '0.04': 0.053390514766611157, '0.08': 0.0533890187934041, '0.16': 0.05326403183508664, '0.32': 0.0532017280664295, '0.64': 0.053173377702757714, '1.28': 0.053146409712918105}    |       0.0400 | False         |             nan      |            nan      |                0.7896 |               0.8018 |                0.7730 |               0.7987 |              nan      |             nan      |
| transformer_loao_T16_Recon-VulScan_seed46           | transformer | Recon-VulScan           |     46 | odin      | {'0.0': 0.053310800145938995, '0.0005': 0.05331157487425953, '0.001': 0.05331233778633177, '0.002': 0.053313826559111474, '0.005': 0.05331797177847475, '0.01': 0.05332372485101223, '0.02': 0.05333099842444062}                                                                                                                                                                                   |       0.0200 | True          |               0.8243 |              0.7802 |                0.8170 |               0.7670 |              nan      |             nan      |              nan      |             nan      |
| transformer_loao_T16_Recon-VulScan_seed46           | transformer | Recon-VulScan           |     46 | odin_wide | {'0.0': 0.053310800145938995, '0.0005': 0.05331157487425953, '0.001': 0.05331233778633177, '0.002': 0.053313826559111474, '0.005': 0.05331797177847475, '0.01': 0.05332372485101223, '0.02': 0.05333099842444062, '0.04': 0.05333103401940316, '0.08': 0.05327679649684578, '0.16': 0.05320818209722638, '0.32': 0.05315855570808053, '0.64': 0.05311513228006661, '1.28': 0.053093607529811564}    |       0.0400 | False         |             nan      |            nan      |                0.8170 |               0.7670 |                0.7885 |               0.7711 |              nan      |             nan      |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed42          | transformer | TCP_IP-DoS-UDP          |     42 | odin      | {'0.0': 0.05325347564853728, '0.0005': 0.053254166049323974, '0.001': 0.053254847390390936, '0.002': 0.0532561805093661, '0.005': 0.0532599165616557, '0.01': 0.05326515729688108, '0.02': 0.053271622320450844}                                                                                                                                                                                    |       0.0200 | True          |               0.8623 |              0.2824 |                0.8250 |               0.2952 |              nan      |             nan      |              nan      |             nan      |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed42          | transformer | TCP_IP-DoS-UDP          |     42 | odin_wide | {'0.0': 0.05325347564853728, '0.0005': 0.053254166049323974, '0.001': 0.053254847390390936, '0.002': 0.0532561805093661, '0.005': 0.0532599165616557, '0.01': 0.05326515729688108, '0.02': 0.053271622320450844, '0.04': 0.053269472659192976, '0.08': 0.053270607054047285, '0.16': 0.05325233276318759, '0.32': 0.05316158601343632, '0.64': 0.05308942219633609, '1.28': 0.053072463300451636}   |       0.0200 | False         |             nan      |            nan      |                0.8250 |               0.2952 |              nan      |             nan      |              nan      |             nan      |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed43          | transformer | TCP_IP-DoS-UDP          |     43 | odin      | {'0.0': 0.05327721129413694, '0.0005': 0.053278179536759854, '0.001': 0.05327913722097874, '0.002': 0.0532810176577419, '0.005': 0.05328630588315427, '0.01': 0.05329373400527984, '0.02': 0.05330426166448742}                                                                                                                                                                                     |       0.0200 | True          |               0.7137 |              0.2968 |                0.7091 |               0.3082 |              nan      |             nan      |              nan      |             nan      |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed43          | transformer | TCP_IP-DoS-UDP          |     43 | odin_wide | {'0.0': 0.05327721129413694, '0.0005': 0.053278179536759854, '0.001': 0.05327913722097874, '0.002': 0.0532810176577419, '0.005': 0.05328630588315427, '0.01': 0.05329373400527984, '0.02': 0.05330426166448742, '0.04': 0.05331245880909264, '0.08': 0.053290499727614224, '0.16': 0.053225977002456785, '0.32': 0.053132034946978095, '0.64': 0.05312399114239961, '1.28': 0.053105807363055646}   |       0.0400 | False         |             nan      |            nan      |                0.7091 |               0.3082 |                0.6964 |               0.3226 |              nan      |             nan      |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed44          | transformer | TCP_IP-DoS-UDP          |     44 | odin      | {'0.0': 0.053237808693945406, '0.0005': 0.05323861491512507, '0.001': 0.05323940842282027, '0.002': 0.05324095382150262, '0.005': 0.053245233686827126, '0.01': 0.05325116648990661, '0.02': 0.0532595099048689}                                                                                                                                                                                    |       0.0200 | True          |               0.6922 |              0.3352 |                0.7087 |               0.3032 |              nan      |             nan      |              nan      |             nan      |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed44          | transformer | TCP_IP-DoS-UDP          |     44 | odin_wide | {'0.0': 0.053237808693945406, '0.0005': 0.05323861491512507, '0.001': 0.05323940842282027, '0.002': 0.05324095382150262, '0.005': 0.053245233686827126, '0.01': 0.05325116648990661, '0.02': 0.0532595099048689, '0.04': 0.05326373170483857, '0.08': 0.053227290434390305, '0.16': 0.053212738016992805, '0.32': 0.0531155418375507, '0.64': 0.05308927150312811, '1.28': 0.053075080556608735}    |       0.0400 | False         |             nan      |            nan      |                0.7087 |               0.3032 |                0.7077 |               0.2985 |              nan      |             nan      |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed45          | transformer | TCP_IP-DoS-UDP          |     45 | odin      | {'0.0': 0.05324883178453892, '0.0005': 0.05324970675893128, '0.001': 0.05325056803990155, '0.002': 0.053252248835191134, '0.005': 0.05325696884077042, '0.01': 0.05326373852491379, '0.02': 0.05327295798547566}                                                                                                                                                                                    |       0.0200 | True          |               0.8132 |              0.2961 |                0.8354 |               0.2837 |              nan      |             nan      |              nan      |             nan      |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed45          | transformer | TCP_IP-DoS-UDP          |     45 | odin_wide | {'0.0': 0.05324883178453892, '0.0005': 0.05324970675893128, '0.001': 0.05325056803990155, '0.002': 0.053252248835191134, '0.005': 0.05325696884077042, '0.01': 0.05326373852491379, '0.02': 0.05327295798547566, '0.04': 0.05326118780709803, '0.08': 0.05320907300412655, '0.16': 0.05323520617429167, '0.32': 0.0532080504020676, '0.64': 0.05314638957325369, '1.28': 0.05308684945553541}       |       0.0200 | False         |             nan      |            nan      |                0.8354 |               0.2837 |              nan      |             nan      |              nan      |             nan      |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed46          | transformer | TCP_IP-DoS-UDP          |     46 | odin      | {'0.0': 0.0532544094344601, '0.0005': 0.05325520727075636, '0.001': 0.0532559989688918, '0.002': 0.05325756205171347, '0.005': 0.05326205269042403, '0.01': 0.05326872687172145, '0.02': 0.0532791392819956}                                                                                                                                                                                        |       0.0200 | True          |               0.4699 |              0.5899 |                0.4479 |               0.5927 |              nan      |             nan      |              nan      |             nan      |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed46          | transformer | TCP_IP-DoS-UDP          |     46 | odin_wide | {'0.0': 0.0532544094344601, '0.0005': 0.05325520727075636, '0.001': 0.0532559989688918, '0.002': 0.05325756205171347, '0.005': 0.05326205269042403, '0.01': 0.05326872687172145, '0.02': 0.0532791392819956, '0.04': 0.053290941690653564, '0.08': 0.05328852549660951, '0.16': 0.05325661732275039, '0.32': 0.053171689351834354, '0.64': 0.05311097385790199, '1.28': 0.05309601865317672}        |       0.0400 | False         |             nan      |            nan      |                0.4479 |               0.5927 |                0.4150 |               0.6227 |              nan      |             nan      |

## H5 / H6 (plan v7)

- H5: {'n_runs': 200, 'spearman': -0.7789161515663199, 'lo': -0.8470982478632827, 'hi': -0.6904489470518654, 'verdict': 'SUPPORTED'}
- H6: {'arm': 'G', 'n_seeds': 5, 'mean': 0.1169679658746341, 'lo': -0.08323588727906141, 'hi': 0.38370301926440453, 'benign_test_alert_rate': 0.016612577144073208, 'alert_within_2x_budget': True, 'verdict': 'INCONCLUSIVE'}
