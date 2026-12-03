# Paper 8 Stage 2 summary (final, test subset: eval)

## Per arm

| run                                                 | model       | attack                  |   seed | arm   |   A_pool_pc |   A_sib_pc |   A_pool_raw |   A_pool_z |   A_sib_raw |   A_sib_z |   A_pool_msp |   FPR95_pool_raw |   known_macro_f1_19 |   absorbed_by_sibling |   heldout_called_attack | absorber               |   absorber_share |   absorber_val_pct |   seconds |
|:----------------------------------------------------|:------------|:------------------------|-------:|:------|------------:|-----------:|-------------:|-----------:|------------:|----------:|-------------:|-----------------:|--------------------:|----------------------:|------------------------:|:-----------------------|-----------------:|-------------------:|----------:|
| trace_moe_loao_T16_ARP_Spoofing_seed42              | trace_moe   | ARP_Spoofing            |     42 | base  |      0.9762 |     0.8263 |       0.9164 |     0.7728 |      0.7468 |    0.8310 |       0.9646 |           0.2092 |              0.8432 |                0.6416 |                  0.2590 | Benign                 |           0.6416 |             0.1642 |   63.6000 |
| trace_moe_loao_T16_ARP_Spoofing_seed42              | trace_moe   | ARP_Spoofing            |     42 | F2    |      0.9376 |     0.8051 |       0.8368 |     0.6635 |      0.7485 |    0.7862 |       0.8988 |           0.4201 |              0.8441 |                0.6509 |                  0.3029 | Benign                 |           0.6509 |             0.2883 |  357.6000 |
| trace_moe_loao_T16_ARP_Spoofing_seed42              | trace_moe   | ARP_Spoofing            |     42 | G     |      0.9802 |     0.4420 |       0.9535 |     0.5426 |      0.3886 |    0.5426 |       0.8137 |           0.2335 |              0.8456 |                0.6520 |                  0.3029 | Benign                 |           0.6520 |             0.0194 |  293.4000 |
| trace_moe_loao_T16_ARP_Spoofing_seed42              | trace_moe   | ARP_Spoofing            |     42 | N     |      0.9848 |     0.7614 |       0.9642 |     0.7772 |      0.6877 |    0.8318 |       0.9446 |           0.1013 |              0.8486 |                0.6578 |                  0.2786 | Benign                 |           0.6578 |             0.0483 |  250.3000 |
| trace_moe_loao_T16_ARP_Spoofing_seed42              | trace_moe   | ARP_Spoofing            |     42 | P     |      0.9899 |     0.8155 |       0.9879 |     0.9108 |      0.7783 |    0.9467 |       0.8833 |           0.0406 |              0.8481 |                0.6104 |                  0.3121 | Benign                 |           0.6104 |             0.0384 |  239.6000 |
| trace_moe_loao_T16_ARP_Spoofing_seed43              | trace_moe   | ARP_Spoofing            |     43 | base  |      0.9827 |     0.4453 |       0.9799 |     0.5847 |      0.3315 |    0.5494 |       0.9784 |           0.0305 |              0.8491 |                0.6740 |                  0.2821 | Benign                 |           0.6740 |             0.0164 |   54.4000 |
| trace_moe_loao_T16_ARP_Spoofing_seed43              | trace_moe   | ARP_Spoofing            |     43 | F2    |      0.9795 |     0.3734 |       0.9788 |     0.4794 |      0.3468 |    0.4980 |       0.9795 |           0.0356 |              0.8481 |                0.6636 |                  0.2832 | Benign                 |           0.6636 |             0.0159 |  384.4000 |
| trace_moe_loao_T16_ARP_Spoofing_seed43              | trace_moe   | ARP_Spoofing            |     43 | G     |      0.9781 |     0.2356 |       0.9781 |     0.4111 |      0.1767 |    0.3920 |       0.9699 |           0.0284 |              0.8497 |                0.6798 |                  0.3168 | Benign                 |           0.6798 |             0.0162 |  238.7000 |
| trace_moe_loao_T16_ARP_Spoofing_seed43              | trace_moe   | ARP_Spoofing            |     43 | N     |      0.9861 |     0.5455 |       0.9811 |     0.6243 |      0.4112 |    0.6161 |       0.9806 |           0.0274 |              0.8488 |                0.6925 |                  0.2798 | Benign                 |           0.6925 |             0.0173 |  287.6000 |
| trace_moe_loao_T16_ARP_Spoofing_seed43              | trace_moe   | ARP_Spoofing            |     43 | P     |      0.9911 |     0.7645 |       0.9916 |     0.9321 |      0.7469 |    0.9649 |       0.8799 |           0.0284 |              0.8488 |                0.6983 |                  0.2821 | Benign                 |           0.6983 |             0.0171 |  256.3000 |
| trace_moe_loao_T16_ARP_Spoofing_seed44              | trace_moe   | ARP_Spoofing            |     44 | base  |      0.9958 |     0.9573 |       0.9886 |     0.9294 |      0.9086 |    0.9359 |       0.9867 |           0.0190 |              0.8520 |                0.6208 |                  0.2994 | Benign                 |           0.6208 |             0.0204 |   31.0000 |
| trace_moe_loao_T16_ARP_Spoofing_seed44              | trace_moe   | ARP_Spoofing            |     44 | F2    |      0.9927 |     0.9402 |       0.9926 |     0.8754 |      0.9264 |    0.9495 |       0.9865 |           0.0152 |              0.8516 |                0.6358 |                  0.2913 | Benign                 |           0.6358 |             0.0238 |  231.0000 |
| trace_moe_loao_T16_ARP_Spoofing_seed44              | trace_moe   | ARP_Spoofing            |     44 | G     |      0.9877 |     0.6979 |       0.9880 |     0.7422 |      0.6520 |    0.8124 |       0.9705 |           0.0355 |              0.8477 |                0.6150 |                  0.3017 | Benign                 |           0.6150 |             0.0181 |  143.9000 |
| trace_moe_loao_T16_ARP_Spoofing_seed44              | trace_moe   | ARP_Spoofing            |     44 | N     |      0.9930 |     0.9616 |       0.9900 |     0.9176 |      0.9398 |    0.9564 |       0.9913 |           0.0230 |              0.8521 |                0.6659 |                  0.2879 | Benign                 |           0.6659 |             0.0496 |  142.6000 |
| trace_moe_loao_T16_ARP_Spoofing_seed44              | trace_moe   | ARP_Spoofing            |     44 | P     |      0.9887 |     0.7195 |       0.9881 |     0.7621 |      0.6385 |    0.7702 |       0.9712 |           0.0338 |              0.8525 |                0.6705 |                  0.2809 | Benign                 |           0.6705 |             0.0175 |  148.3000 |
| trace_moe_loao_T16_ARP_Spoofing_seed45              | trace_moe   | ARP_Spoofing            |     45 | base  |      0.9848 |     0.7170 |       0.9734 |     0.7429 |      0.6041 |    0.7763 |       0.9519 |           0.0556 |              0.8427 |                0.5815 |                  0.3225 | Benign                 |           0.5815 |             0.0272 |   30.1000 |
| trace_moe_loao_T16_ARP_Spoofing_seed45              | trace_moe   | ARP_Spoofing            |     45 | F2    |      0.9837 |     0.6465 |       0.9751 |     0.6818 |      0.5579 |    0.7375 |       0.9652 |           0.0997 |              0.8342 |                0.5919 |                  0.3121 | Benign                 |           0.5919 |             0.0177 |  214.3000 |
| trace_moe_loao_T16_ARP_Spoofing_seed45              | trace_moe   | ARP_Spoofing            |     45 | G     |      0.9915 |     0.8429 |       0.9912 |     0.8461 |      0.7435 |    0.8904 |       0.9575 |           0.0324 |              0.8490 |                0.6393 |                  0.2960 | Benign                 |           0.6393 |             0.0179 |  142.1000 |
| trace_moe_loao_T16_ARP_Spoofing_seed45              | trace_moe   | ARP_Spoofing            |     45 | N     |      0.9704 |     0.7742 |       0.9390 |     0.7644 |      0.6731 |    0.8107 |       0.9482 |           0.1913 |              0.8492 |                0.6312 |                  0.3017 | Benign                 |           0.6312 |             0.0577 |  137.7000 |
| trace_moe_loao_T16_ARP_Spoofing_seed45              | trace_moe   | ARP_Spoofing            |     45 | P     |      0.9934 |     0.9585 |       0.9934 |     0.8500 |      0.9037 |    0.9015 |       0.8688 |           0.0265 |              0.8483 |                0.6220 |                  0.3283 | Benign                 |           0.6220 |             0.0286 |  141.4000 |
| trace_moe_loao_T16_ARP_Spoofing_seed46              | trace_moe   | ARP_Spoofing            |     46 | base  |      0.9901 |     0.9004 |       0.9890 |     0.8333 |      0.8365 |    0.8841 |       0.9872 |           0.0406 |              0.8468 |                0.6832 |                  0.2578 | Benign                 |           0.6832 |             0.0215 |   32.6000 |
| trace_moe_loao_T16_ARP_Spoofing_seed46              | trace_moe   | ARP_Spoofing            |     46 | F2    |      0.9857 |     0.7343 |       0.9806 |     0.7983 |      0.6888 |    0.9147 |       0.9552 |           0.1049 |              0.8492 |                0.6636 |                  0.2902 | Benign                 |           0.6636 |             0.0177 |  210.6000 |
| trace_moe_loao_T16_ARP_Spoofing_seed46              | trace_moe   | ARP_Spoofing            |     46 | G     |      0.9824 |     0.4582 |       0.9816 |     0.5723 |      0.3595 |    0.5466 |       0.9904 |           0.0330 |              0.8497 |                0.6324 |                  0.3168 | Benign                 |           0.6324 |             0.0163 |  140.1000 |
| trace_moe_loao_T16_ARP_Spoofing_seed46              | trace_moe   | ARP_Spoofing            |     46 | N     |      0.9847 |     0.7051 |       0.9789 |     0.7283 |      0.6627 |    0.7759 |       0.9682 |           0.1003 |              0.8505 |                0.6543 |                  0.3029 | Benign                 |           0.6543 |             0.0175 |  146.6000 |
| trace_moe_loao_T16_ARP_Spoofing_seed46              | trace_moe   | ARP_Spoofing            |     46 | P     |      0.9855 |     0.6485 |       0.9842 |     0.7630 |      0.6078 |    0.7681 |       0.9397 |           0.0585 |              0.8482 |                0.6601 |                  0.2821 | Benign                 |           0.6601 |             0.0181 |  143.9000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed42   | trace_moe   | MQTT-DDoS-Publish_Flood |     42 | base  |      0.6850 |     0.5690 |       0.4775 |     0.5372 |      0.5690 |    0.5690 |       0.3485 |           0.7290 |              0.8770 |                1.0000 |                  1.0000 | MQTT-DoS-Publish_Flood |           1.0000 |             0.5075 |   49.0000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed42   | trace_moe   | MQTT-DDoS-Publish_Flood |     42 | F2    |      0.4513 |     0.5850 |       0.4387 |     0.4942 |      0.5850 |    0.5850 |       0.2645 |           0.5882 |              0.8712 |                0.9983 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9983 |             0.5940 |  372.3000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed42   | trace_moe   | MQTT-DDoS-Publish_Flood |     42 | G     |      0.4292 |     0.5773 |       0.4279 |     0.5414 |      0.5773 |    0.5773 |       0.2419 |           0.5773 |              0.8764 |                1.0000 |                  1.0000 | MQTT-DoS-Publish_Flood |           1.0000 |             0.5459 |  255.2000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed42   | trace_moe   | MQTT-DDoS-Publish_Flood |     42 | N     |      0.6002 |     0.5107 |       0.4592 |     0.5165 |      0.5107 |    0.5107 |       0.3096 |           0.7611 |              0.8780 |                1.0000 |                  1.0000 | MQTT-DoS-Publish_Flood |           1.0000 |             0.4547 |  249.7000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed42   | trace_moe   | MQTT-DDoS-Publish_Flood |     42 | P     |      0.3420 |     0.5276 |       0.3414 |     0.3967 |      0.5276 |    0.5276 |       0.3734 |           0.6617 |              0.8748 |                1.0000 |                  1.0000 | MQTT-DoS-Publish_Flood |           1.0000 |             0.6292 |  272.7000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed43   | trace_moe   | MQTT-DDoS-Publish_Flood |     43 | base  |      0.2217 |     0.5829 |       0.1088 |     0.5300 |      0.5829 |    0.5829 |       0.4360 |           0.9994 |              0.8729 |                1.0000 |                  1.0000 | MQTT-DoS-Publish_Flood |           1.0000 |             0.9943 |   56.5000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed43   | trace_moe   | MQTT-DDoS-Publish_Flood |     43 | F2    |      0.3431 |     0.5799 |       0.3128 |     0.4829 |      0.5799 |    0.5799 |       0.4643 |           0.7721 |              0.8758 |                1.0000 |                  1.0000 | MQTT-DoS-Publish_Flood |           1.0000 |             0.6387 |  398.4000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed43   | trace_moe   | MQTT-DDoS-Publish_Flood |     43 | G     |      0.5600 |     0.5797 |       0.5595 |     0.6120 |      0.5797 |    0.5797 |       0.2955 |           0.4436 |              0.8802 |                1.0000 |                  1.0000 | MQTT-DoS-Publish_Flood |           1.0000 |             0.4418 |  257.9000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed43   | trace_moe   | MQTT-DDoS-Publish_Flood |     43 | N     |      0.6316 |     0.4147 |       0.5206 |     0.4932 |      0.4147 |    0.4147 |       0.4557 |           0.9947 |              0.8733 |                1.0000 |                  1.0000 | MQTT-DoS-Publish_Flood |           1.0000 |             0.4214 |  262.1000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed43   | trace_moe   | MQTT-DDoS-Publish_Flood |     43 | P     |      0.5603 |     0.6412 |       0.5597 |     0.6472 |      0.6412 |    0.6412 |       0.4013 |           0.4436 |              0.8778 |                1.0000 |                  1.0000 | MQTT-DoS-Publish_Flood |           1.0000 |             0.4421 |  251.7000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed44   | trace_moe   | MQTT-DDoS-Publish_Flood |     44 | base  |      0.2253 |     0.5960 |       0.2180 |     0.3906 |      0.5960 |    0.5960 |       0.3470 |           0.7949 |              0.8866 |                1.0000 |                  1.0000 | MQTT-DoS-Publish_Flood |           1.0000 |             0.7650 |   73.3000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed44   | trace_moe   | MQTT-DDoS-Publish_Flood |     44 | F2    |      0.2511 |     0.6264 |       0.2491 |     0.5609 |      0.6264 |    0.6264 |       0.3879 |           0.7698 |              0.8856 |                0.9955 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9955 |             0.7360 |  398.5000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed44   | trace_moe   | MQTT-DDoS-Publish_Flood |     44 | G     |      0.2585 |     0.6902 |       0.2437 |     0.7028 |      0.6902 |    0.6902 |       0.3264 |           0.7692 |              0.8846 |                1.0000 |                  1.0000 | MQTT-DoS-Publish_Flood |           1.0000 |             0.7359 |  267.8000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed44   | trace_moe   | MQTT-DDoS-Publish_Flood |     44 | N     |      0.2295 |     0.5996 |       0.1995 |     0.4353 |      0.5996 |    0.5996 |       0.3516 |           0.8165 |              0.8841 |                1.0000 |                  1.0000 | MQTT-DoS-Publish_Flood |           1.0000 |             0.7767 |  262.5000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed44   | trace_moe   | MQTT-DDoS-Publish_Flood |     44 | P     |      0.2333 |     0.6684 |       0.2333 |     0.6998 |      0.6684 |    0.6684 |       0.4109 |           0.7693 |              0.8874 |                1.0000 |                  1.0000 | MQTT-DoS-Publish_Flood |           1.0000 |             0.7359 |  289.4000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed45   | trace_moe   | MQTT-DDoS-Publish_Flood |     45 | base  |      0.4146 |     0.6044 |       0.2985 |     0.5951 |      0.6044 |    0.6044 |       0.4277 |           0.8375 |              0.8758 |                0.9738 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9738 |             0.8982 |   31.7000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed45   | trace_moe   | MQTT-DDoS-Publish_Flood |     45 | F2    |      0.4402 |     0.5887 |       0.3469 |     0.5401 |      0.5887 |    0.5887 |       0.4541 |           0.7696 |              0.8714 |                0.9688 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9688 |             0.6475 |  214.2000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed45   | trace_moe   | MQTT-DDoS-Publish_Flood |     45 | G     |      0.3504 |     0.5905 |       0.3415 |     0.5866 |      0.5905 |    0.5905 |       0.2613 |           0.6759 |              0.8790 |                0.9986 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9986 |             0.7038 |  140.5000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed45   | trace_moe   | MQTT-DDoS-Publish_Flood |     45 | N     |      0.1598 |     0.6065 |       0.0648 |     0.6624 |      0.6065 |    0.6065 |       0.4730 |           0.9998 |              0.8754 |                0.9698 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9698 |             0.9957 |  138.6000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed45   | trace_moe   | MQTT-DDoS-Publish_Flood |     45 | P     |      0.4347 |     0.4585 |       0.2962 |     0.5302 |      0.4585 |    0.4585 |       0.2530 |           0.7769 |              0.8776 |                0.9983 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9983 |             0.7603 |  143.0000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed46   | trace_moe   | MQTT-DDoS-Publish_Flood |     46 | base  |      0.4915 |     0.5975 |       0.4097 |     0.7470 |      0.5975 |    0.5975 |       0.2610 |           0.7586 |              0.8737 |                0.9983 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9983 |             0.6113 |   30.3000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed46   | trace_moe   | MQTT-DDoS-Publish_Flood |     46 | F2    |      0.3629 |     0.6022 |       0.3571 |     0.7061 |      0.6022 |    0.6022 |       0.2445 |           0.6778 |              0.8780 |                0.9912 |                  0.9998 | MQTT-DoS-Publish_Flood |           0.9912 |             0.6302 |  233.5000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed46   | trace_moe   | MQTT-DDoS-Publish_Flood |     46 | G     |      0.3128 |     0.6979 |       0.2914 |     0.7638 |      0.6979 |    0.6979 |       0.3483 |           0.7795 |              0.8766 |                1.0000 |                  1.0000 | MQTT-DoS-Publish_Flood |           1.0000 |             0.7383 |  157.1000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed46   | trace_moe   | MQTT-DDoS-Publish_Flood |     46 | N     |      0.4429 |     0.6474 |       0.3544 |     0.6931 |      0.6474 |    0.6474 |       0.3487 |           0.8006 |              0.8739 |                0.9983 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9983 |             0.7224 |  138.1000 |
| trace_moe_loao_T16_MQTT-DDoS-Publish_Flood_seed46   | trace_moe   | MQTT-DDoS-Publish_Flood |     46 | P     |      0.3648 |     0.6443 |       0.3550 |     0.7169 |      0.6443 |    0.6443 |       0.3075 |           0.7695 |              0.8746 |                0.9995 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9995 |             0.6316 |  146.5000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed42       | trace_moe   | MQTT-Malformed_Data     |     42 | base  |      0.9936 |     0.9783 |       0.9907 |     0.8014 |      0.8502 |    0.8832 |       0.9899 |           0.0370 |              0.8142 |                0.3984 |                  0.4769 | Benign                 |           0.3984 |             0.0268 |   58.5000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed42       | trace_moe   | MQTT-Malformed_Data     |     42 | F2    |      0.9955 |     0.9716 |       0.9938 |     0.7662 |      0.8726 |    0.9050 |       0.9837 |           0.0330 |              0.8165 |                0.3684 |                  0.5543 | Benign                 |           0.3684 |             0.0220 |  393.3000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed42       | trace_moe   | MQTT-Malformed_Data     |     42 | G     |      0.9952 |     0.9418 |       0.9960 |     0.8312 |      0.9279 |    0.9085 |       0.9919 |           0.0172 |              0.8174 |                0.4723 |                  0.4677 | Benign                 |           0.4723 |             0.0214 |  272.4000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed42       | trace_moe   | MQTT-Malformed_Data     |     42 | N     |      0.9925 |     0.9441 |       0.9873 |     0.7826 |      0.7855 |    0.8607 |       0.9862 |           0.0401 |              0.8149 |                0.3995 |                  0.5242 | Benign                 |           0.3995 |             0.0264 |  242.0000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed42       | trace_moe   | MQTT-Malformed_Data     |     42 | P     |      0.9950 |     0.9747 |       0.9960 |     0.7810 |      0.9738 |    0.8948 |       0.9956 |           0.0129 |              0.8173 |                0.4942 |                  0.4677 | Benign                 |           0.4942 |             0.0282 |  258.1000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed43       | trace_moe   | MQTT-Malformed_Data     |     43 | base  |      0.9937 |     0.9669 |       0.9856 |     0.8673 |      0.9153 |    0.9212 |       0.9886 |           0.0345 |              0.8153 |                0.5104 |                  0.2864 | Benign                 |           0.5104 |             0.0549 |   55.2000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed43       | trace_moe   | MQTT-Malformed_Data     |     43 | F2    |      0.9497 |     0.9064 |       0.8530 |     0.7707 |      0.8503 |    0.8769 |       0.9592 |           0.2419 |              0.8165 |                0.5081 |                  0.3684 | Benign                 |           0.5081 |             0.1822 |  413.8000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed43       | trace_moe   | MQTT-Malformed_Data     |     43 | G     |      0.9953 |     0.9288 |       0.9962 |     0.8322 |      0.9075 |    0.9084 |       0.9937 |           0.0160 |              0.8250 |                0.5785 |                  0.3464 | Benign                 |           0.5785 |             0.0200 |  257.2000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed43       | trace_moe   | MQTT-Malformed_Data     |     43 | N     |      0.9892 |     0.9471 |       0.9533 |     0.8259 |      0.9064 |    0.9162 |       0.9632 |           0.1854 |              0.8200 |                0.5958 |                  0.2702 | Benign                 |           0.5958 |             0.1757 |  270.1000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed43       | trace_moe   | MQTT-Malformed_Data     |     43 | P     |      0.9924 |     0.9497 |       0.9821 |     0.7400 |      0.9478 |    0.8899 |       0.9938 |           0.0877 |              0.8213 |                0.5866 |                  0.3591 | Benign                 |           0.5866 |             0.0490 |  258.0000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed44       | trace_moe   | MQTT-Malformed_Data     |     44 | base  |      0.9886 |     0.8481 |       0.9791 |     0.8003 |      0.7192 |    0.7991 |       0.9657 |           0.0724 |              0.8151 |                0.4584 |                  0.4076 | Benign                 |           0.4584 |             0.0236 |   29.9000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed44       | trace_moe   | MQTT-Malformed_Data     |     44 | F2    |      0.9868 |     0.7710 |       0.9781 |     0.7076 |      0.6645 |    0.7689 |       0.9730 |           0.0925 |              0.8185 |                0.4550 |                  0.4550 | Benign                 |           0.4550 |             0.0183 |  201.4000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed44       | trace_moe   | MQTT-Malformed_Data     |     44 | G     |      0.9940 |     0.8927 |       0.9941 |     0.7471 |      0.8582 |    0.7836 |       0.9868 |           0.0284 |              0.8199 |                0.4769 |                  0.4723 | Benign                 |           0.4769 |             0.0191 |  136.9000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed44       | trace_moe   | MQTT-Malformed_Data     |     44 | N     |      0.9764 |     0.8105 |       0.9652 |     0.7201 |      0.6888 |    0.7592 |       0.9577 |           0.2836 |              0.8192 |                0.4677 |                  0.4758 | Benign                 |           0.4677 |             0.0229 |  134.6000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed44       | trace_moe   | MQTT-Malformed_Data     |     44 | P     |      0.9952 |     0.9741 |       0.9962 |     0.8162 |      0.9670 |    0.8962 |       0.9922 |           0.0114 |              0.8164 |                0.4942 |                  0.4492 | Benign                 |           0.4942 |             0.0276 |  139.1000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed45       | trace_moe   | MQTT-Malformed_Data     |     45 | base  |      0.9856 |     0.8043 |       0.9665 |     0.6638 |      0.6361 |    0.7357 |       0.9791 |           0.1148 |              0.8226 |                0.3684 |                  0.5173 | Benign                 |           0.3684 |             0.0435 |   30.9000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed45       | trace_moe   | MQTT-Malformed_Data     |     45 | F2    |      0.9675 |     0.8741 |       0.8527 |     0.6592 |      0.6666 |    0.8007 |       0.9464 |           0.2734 |              0.8205 |                0.4538 |                  0.4573 | Benign                 |           0.4538 |             0.1634 |  207.7000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed45       | trace_moe   | MQTT-Malformed_Data     |     45 | G     |      0.9924 |     0.8723 |       0.9893 |     0.6743 |      0.7202 |    0.7660 |       0.9264 |           0.0309 |              0.8221 |                0.4457 |                  0.4492 | Benign                 |           0.4457 |             0.0192 |  145.3000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed45       | trace_moe   | MQTT-Malformed_Data     |     45 | N     |      0.9886 |     0.9174 |       0.9710 |     0.7321 |      0.7754 |    0.8395 |       0.9833 |           0.1311 |              0.8205 |                0.5104 |                  0.4076 | Benign                 |           0.5104 |             0.0382 |  134.4000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed45       | trace_moe   | MQTT-Malformed_Data     |     45 | P     |      0.9909 |     0.9759 |       0.9913 |     0.7603 |      0.9753 |    0.8282 |       0.9429 |           0.0439 |              0.8229 |                0.4781 |                  0.4642 | Benign                 |           0.4781 |             0.0589 |  139.0000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed46       | trace_moe   | MQTT-Malformed_Data     |     46 | base  |      0.9915 |     0.9171 |       0.9888 |     0.7519 |      0.7745 |    0.8433 |       0.9795 |           0.0401 |              0.8108 |                0.4203 |                  0.4804 | Benign                 |           0.4203 |             0.0271 |   30.7000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed46       | trace_moe   | MQTT-Malformed_Data     |     46 | F2    |      0.9958 |     0.9452 |       0.9938 |     0.7505 |      0.8493 |    0.8956 |       0.9784 |           0.0356 |              0.8131 |                0.5012 |                  0.3799 | Benign                 |           0.5012 |             0.0223 |  280.5000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed46       | trace_moe   | MQTT-Malformed_Data     |     46 | G     |      0.9945 |     0.8910 |       0.9922 |     0.7951 |      0.7450 |    0.8861 |       0.9896 |           0.0297 |              0.8180 |                0.5485 |                  0.4711 | Benign                 |           0.5485 |             0.0171 |  142.5000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed46       | trace_moe   | MQTT-Malformed_Data     |     46 | N     |      0.9907 |     0.9279 |       0.9816 |     0.6805 |      0.8092 |    0.8321 |       0.9604 |           0.1327 |              0.8146 |                0.4584 |                  0.4827 | Benign                 |           0.4584 |             0.0280 |  137.5000 |
| trace_moe_loao_T16_MQTT-Malformed_Data_seed46       | trace_moe   | MQTT-Malformed_Data     |     46 | P     |      0.9940 |     0.9101 |       0.9938 |     0.7940 |      0.8696 |    0.8928 |       0.9445 |           0.0324 |              0.8165 |                0.4734 |                  0.4677 | Benign                 |           0.4734 |             0.0227 |  144.4000 |
| trace_moe_loao_T16_Recon-VulScan_seed42             | trace_moe   | Recon-VulScan           |     42 | base  |      0.9792 |     0.4694 |       0.9620 |     0.5127 |      0.3288 |    0.6081 |       0.9635 |           0.1062 |              0.8401 |                0.2461 |                  0.6654 | Recon-Port_Scan        |           0.3209 |             0.0387 |   57.1000 |
| trace_moe_loao_T16_Recon-VulScan_seed42             | trace_moe   | Recon-VulScan           |     42 | F2    |      0.9891 |     0.7841 |       0.9742 |     0.5443 |      0.5030 |    0.7456 |       0.9208 |           0.1002 |              0.8414 |                0.3051 |                  0.6280 | Recon-OS_Scan          |           0.3189 |             0.0149 |  401.8000 |
| trace_moe_loao_T16_Recon-VulScan_seed42             | trace_moe   | Recon-VulScan           |     42 | G     |      0.9860 |     0.6010 |       0.9775 |     0.6054 |      0.2457 |    0.5634 |       0.9805 |           0.0360 |              0.8437 |                0.2441 |                  0.6949 | Recon-OS_Scan          |           0.3602 |             0.0364 |  273.0000 |
| trace_moe_loao_T16_Recon-VulScan_seed42             | trace_moe   | Recon-VulScan           |     42 | N     |      0.9791 |     0.4965 |       0.9336 |     0.5314 |      0.3861 |    0.6309 |       0.9507 |           0.2807 |              0.8445 |                0.2717 |                  0.6929 | Recon-OS_Scan          |           0.3228 |             0.0630 |  246.2000 |
| trace_moe_loao_T16_Recon-VulScan_seed42             | trace_moe   | Recon-VulScan           |     42 | P     |      0.9896 |     0.7611 |       0.9836 |     0.5871 |      0.5021 |    0.6531 |       0.9118 |           0.0348 |              0.8441 |                0.2500 |                  0.7106 | Recon-OS_Scan          |           0.3622 |             0.0079 |  257.1000 |
| trace_moe_loao_T16_Recon-VulScan_seed43             | trace_moe   | Recon-VulScan           |     43 | base  |      0.9812 |     0.5312 |       0.9287 |     0.5432 |      0.4385 |    0.6173 |       0.9437 |           0.2069 |              0.8426 |                0.3228 |                  0.6083 | Benign                 |           0.3228 |             0.0169 |   54.2000 |
| trace_moe_loao_T16_Recon-VulScan_seed43             | trace_moe   | Recon-VulScan           |     43 | F2    |      0.9814 |     0.5026 |       0.9586 |     0.5582 |      0.4265 |    0.6813 |       0.9126 |           0.1460 |              0.8415 |                0.3228 |                  0.6240 | Benign                 |           0.3228 |             0.0172 |  400.0000 |
| trace_moe_loao_T16_Recon-VulScan_seed43             | trace_moe   | Recon-VulScan           |     43 | G     |      0.9863 |     0.7894 |       0.9738 |     0.4122 |      0.3005 |    0.5028 |       0.9591 |           0.0415 |              0.8428 |                0.3327 |                  0.6024 | Benign                 |           0.3327 |             0.0185 |  253.2000 |
| trace_moe_loao_T16_Recon-VulScan_seed43             | trace_moe   | Recon-VulScan           |     43 | N     |      0.9695 |     0.5015 |       0.9242 |     0.5121 |      0.4315 |    0.6042 |       0.9425 |           0.1721 |              0.8441 |                0.3661 |                  0.5866 | Benign                 |           0.3661 |             0.0172 |  275.4000 |
| trace_moe_loao_T16_Recon-VulScan_seed43             | trace_moe   | Recon-VulScan           |     43 | P     |      0.9895 |     0.7582 |       0.9888 |     0.6323 |      0.7133 |    0.6920 |       0.8669 |           0.0370 |              0.8438 |                0.3622 |                  0.5906 | Benign                 |           0.3622 |             0.0190 |  254.9000 |
| trace_moe_loao_T16_Recon-VulScan_seed44             | trace_moe   | Recon-VulScan           |     44 | base  |      0.9825 |     0.7792 |       0.9691 |     0.5920 |      0.6078 |    0.6247 |       0.9755 |           0.1151 |              0.8391 |                0.2697 |                  0.6772 | Recon-Port_Scan        |           0.3307 |             0.0135 |   31.5000 |
| trace_moe_loao_T16_Recon-VulScan_seed44             | trace_moe   | Recon-VulScan           |     44 | F2    |      0.9828 |     0.6141 |       0.9796 |     0.5596 |      0.5172 |    0.6061 |       0.9444 |           0.0511 |              0.8406 |                0.3228 |                  0.6201 | Benign                 |           0.3228 |             0.0219 |  213.2000 |
| trace_moe_loao_T16_Recon-VulScan_seed44             | trace_moe   | Recon-VulScan           |     44 | G     |      0.9881 |     0.7321 |       0.9873 |     0.5972 |      0.6703 |    0.6857 |       0.9443 |           0.0356 |              0.8435 |                0.3642 |                  0.5591 | Benign                 |           0.3642 |             0.0205 |  140.1000 |
| trace_moe_loao_T16_Recon-VulScan_seed44             | trace_moe   | Recon-VulScan           |     44 | N     |      0.9753 |     0.7924 |       0.9353 |     0.6388 |      0.7561 |    0.7187 |       0.9742 |           0.2866 |              0.8416 |                0.2835 |                  0.6791 | Recon-Port_Scan        |           0.3445 |             0.0108 |  140.1000 |
| trace_moe_loao_T16_Recon-VulScan_seed44             | trace_moe   | Recon-VulScan           |     44 | P     |      0.9897 |     0.7420 |       0.9898 |     0.7029 |      0.7378 |    0.7951 |       0.9708 |           0.0332 |              0.8431 |                0.3327 |                  0.6024 | Benign                 |           0.3327 |             0.0210 |  147.2000 |
| trace_moe_loao_T16_Recon-VulScan_seed45             | trace_moe   | Recon-VulScan           |     45 | base  |      0.9871 |     0.7337 |       0.9808 |     0.7302 |      0.5182 |    0.7444 |       0.9708 |           0.0501 |              0.8387 |                0.2776 |                  0.6594 | Recon-Port_Scan        |           0.3701 |             0.0393 |   30.8000 |
| trace_moe_loao_T16_Recon-VulScan_seed45             | trace_moe   | Recon-VulScan           |     45 | F2    |      0.9836 |     0.6208 |       0.9812 |     0.5749 |      0.5309 |    0.6555 |       0.8976 |           0.0451 |              0.8382 |                0.2776 |                  0.6752 | Recon-Port_Scan        |           0.3622 |             0.0416 |  214.1000 |
| trace_moe_loao_T16_Recon-VulScan_seed45             | trace_moe   | Recon-VulScan           |     45 | G     |      0.9856 |     0.6094 |       0.9794 |     0.5053 |      0.3219 |    0.5070 |       0.9766 |           0.0409 |              0.8379 |                0.3071 |                  0.6555 | Recon-Port_Scan        |           0.3583 |             0.0420 |  140.7000 |
| trace_moe_loao_T16_Recon-VulScan_seed45             | trace_moe   | Recon-VulScan           |     45 | N     |      0.9867 |     0.7569 |       0.9786 |     0.7324 |      0.5547 |    0.7563 |       0.9569 |           0.0600 |              0.8378 |                0.3327 |                  0.6476 | Recon-Port_Scan        |           0.3504 |             0.0400 |  139.7000 |
| trace_moe_loao_T16_Recon-VulScan_seed45             | trace_moe   | Recon-VulScan           |     45 | P     |      0.9845 |     0.5516 |       0.9821 |     0.6043 |      0.4595 |    0.6769 |       0.9748 |           0.0400 |              0.8386 |                0.3248 |                  0.6476 | Recon-Port_Scan        |           0.3720 |             0.0426 |  143.9000 |
| trace_moe_loao_T16_Recon-VulScan_seed46             | trace_moe   | Recon-VulScan           |     46 | base  |      0.9827 |     0.5982 |       0.9781 |     0.6485 |      0.5003 |    0.6925 |       0.9798 |           0.0534 |              0.8404 |                0.3583 |                  0.5728 | Benign                 |           0.3583 |             0.0201 |   29.8000 |
| trace_moe_loao_T16_Recon-VulScan_seed46             | trace_moe   | Recon-VulScan           |     46 | F2    |      0.9825 |     0.5272 |       0.9804 |     0.6001 |      0.4479 |    0.7068 |       0.9840 |           0.0425 |              0.8400 |                0.3406 |                  0.6004 | Benign                 |           0.3406 |             0.0166 |  204.7000 |
| trace_moe_loao_T16_Recon-VulScan_seed46             | trace_moe   | Recon-VulScan           |     46 | G     |      0.9915 |     0.8212 |       0.9906 |     0.5503 |      0.7553 |    0.8072 |       0.9820 |           0.0330 |              0.8428 |                0.3957 |                  0.5531 | Benign                 |           0.3957 |             0.0187 |  141.6000 |
| trace_moe_loao_T16_Recon-VulScan_seed46             | trace_moe   | Recon-VulScan           |     46 | N     |      0.9871 |     0.6826 |       0.9717 |     0.7373 |      0.5537 |    0.7561 |       0.9793 |           0.1304 |              0.8429 |                0.3740 |                  0.5827 | Benign                 |           0.3740 |             0.0192 |  136.5000 |
| trace_moe_loao_T16_Recon-VulScan_seed46             | trace_moe   | Recon-VulScan           |     46 | P     |      0.9902 |     0.8063 |       0.9901 |     0.6540 |      0.7847 |    0.7285 |       0.9805 |           0.0347 |              0.8423 |                0.4350 |                  0.5571 | Benign                 |           0.4350 |             0.0227 |  140.6000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed42            | trace_moe   | TCP_IP-DoS-UDP          |     42 | base  |      0.1810 |     0.1813 |       0.1972 |     0.2371 |      0.1813 |    0.1813 |       0.5457 |           0.8339 |              0.7992 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.4196 |   34.5000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed42            | trace_moe   | TCP_IP-DoS-UDP          |     42 | F2    |      0.2004 |     0.3125 |       0.2042 |     0.2972 |      0.3125 |    0.3125 |       0.2858 |           0.8757 |              0.8027 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.7236 |  369.8000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed42            | trace_moe   | TCP_IP-DoS-UDP          |     42 | G     |      0.2680 |     0.5664 |       0.2784 |     0.5237 |      0.5664 |    0.5665 |       0.4170 |           0.8788 |              0.8022 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.7155 |  256.8000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed42            | trace_moe   | TCP_IP-DoS-UDP          |     42 | N     |      0.2966 |     0.7881 |       0.3001 |     0.7677 |      0.7881 |    0.7881 |       0.4424 |           0.7084 |              0.8039 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.7406 |  255.5000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed42            | trace_moe   | TCP_IP-DoS-UDP          |     42 | P     |      0.1530 |     0.1341 |       0.1535 |     0.1274 |      0.1341 |    0.1341 |       0.1566 |           0.8736 |              0.8026 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.7180 |  280.8000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed43            | trace_moe   | TCP_IP-DoS-UDP          |     43 | base  |      0.2463 |     0.9824 |       0.2463 |     0.9875 |      0.9824 |    0.9826 |       0.3147 |           0.7652 |              0.7983 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.8579 |   56.4000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed43            | trace_moe   | TCP_IP-DoS-UDP          |     43 | F2    |      0.2532 |     0.9991 |       0.2535 |     0.9991 |      0.9991 |    0.9992 |       0.3823 |           0.7503 |              0.8026 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.8578 |  381.3000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed43            | trace_moe   | TCP_IP-DoS-UDP          |     43 | G     |      0.2497 |     0.9978 |       0.2497 |     0.9988 |      0.9978 |    0.9979 |       0.3068 |           0.7514 |              0.8049 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.8578 |  273.6000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed43            | trace_moe   | TCP_IP-DoS-UDP          |     43 | N     |      0.3476 |     0.9834 |       0.3520 |     0.9867 |      0.9834 |    0.9834 |       0.3480 |           0.7553 |              0.8047 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.8579 |  247.3000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed43            | trace_moe   | TCP_IP-DoS-UDP          |     43 | P     |      0.2373 |     0.9480 |       0.2373 |     0.9227 |      0.9480 |    0.9481 |       0.3920 |           0.7996 |              0.8042 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.8578 |  253.8000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed44            | trace_moe   | TCP_IP-DoS-UDP          |     44 | base  |      0.0595 |     0.2215 |       0.0630 |     0.2893 |      0.2215 |    0.2215 |       0.1788 |           0.9985 |              0.8081 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.8576 |   59.4000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed44            | trace_moe   | TCP_IP-DoS-UDP          |     44 | F2    |      0.4794 |     0.9996 |       0.5135 |     0.9999 |      0.9996 |    0.9998 |       0.4866 |           0.6760 |              0.8039 |                0.9997 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9997 |             0.8570 |  392.7000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed44            | trace_moe   | TCP_IP-DoS-UDP          |     44 | G     |      0.2497 |     0.9978 |       0.2497 |     0.9990 |      0.9978 |    0.9978 |       0.1632 |           0.7512 |              0.8070 |                0.9998 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9998 |             0.8576 |  262.7000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed44            | trace_moe   | TCP_IP-DoS-UDP          |     44 | N     |      0.0741 |     0.2835 |       0.0742 |     0.3327 |      0.2835 |    0.2835 |       0.1987 |           0.9988 |              0.8107 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.8576 |  279.9000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed44            | trace_moe   | TCP_IP-DoS-UDP          |     44 | P     |      0.2488 |     0.9944 |       0.2488 |     0.9965 |      0.9944 |    0.9944 |       0.1909 |           0.7527 |              0.8071 |                0.9998 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9998 |             0.8576 |  281.5000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed45            | trace_moe   | TCP_IP-DoS-UDP          |     45 | base  |      0.3387 |     0.9659 |       0.3436 |     0.9846 |      0.9659 |    0.9659 |       0.2926 |           0.6579 |              0.8068 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.7478 |   32.4000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed45            | trace_moe   | TCP_IP-DoS-UDP          |     45 | F2    |      0.2519 |     0.9898 |       0.2528 |     0.9615 |      0.9898 |    0.9899 |       0.2517 |           0.7589 |              0.8049 |                0.9995 |                  0.9999 | TCP_IP-DDoS-UDP        |           0.9995 |             0.8578 |  216.8000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed45            | trace_moe   | TCP_IP-DoS-UDP          |     45 | G     |      0.2498 |     0.9981 |       0.2498 |     0.9845 |      0.9981 |    0.9981 |       0.3384 |           0.7508 |              0.8082 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.8578 |  139.0000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed45            | trace_moe   | TCP_IP-DoS-UDP          |     45 | N     |      0.2457 |     0.8805 |       0.2528 |     0.9430 |      0.8805 |    0.8805 |       0.2298 |           0.7551 |              0.8033 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.8122 |  140.7000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed45            | trace_moe   | TCP_IP-DoS-UDP          |     45 | P     |      0.1683 |     0.6727 |       0.1683 |     0.6819 |      0.6727 |    0.6727 |       0.4105 |           0.9714 |              0.8071 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.8578 |  145.2000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed46            | trace_moe   | TCP_IP-DoS-UDP          |     46 | base  |      0.6912 |     0.9381 |       0.7326 |     0.9222 |      0.9381 |    0.9381 |       0.8744 |           0.4598 |              0.7976 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.4563 |   31.3000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed46            | trace_moe   | TCP_IP-DoS-UDP          |     46 | F2    |      0.3734 |     0.9568 |       0.3771 |     0.7903 |      0.9568 |    0.9568 |       0.8296 |           0.6495 |              0.8018 |                0.9998 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9998 |             0.7322 |  214.9000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed46            | trace_moe   | TCP_IP-DoS-UDP          |     46 | G     |      0.3222 |     0.2892 |       0.3814 |     0.2217 |      0.2891 |    0.2891 |       0.8211 |           0.7066 |              0.8063 |                0.9998 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9998 |             0.5285 |  141.2000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed46            | trace_moe   | TCP_IP-DoS-UDP          |     46 | N     |      0.2555 |     0.8607 |       0.2669 |     0.5179 |      0.8607 |    0.8607 |       0.3658 |           0.7977 |              0.8060 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.8572 |  137.9000 |
| trace_moe_loao_T16_TCP_IP-DoS-UDP_seed46            | trace_moe   | TCP_IP-DoS-UDP          |     46 | P     |      0.4013 |     0.6080 |       0.4027 |     0.4894 |      0.6080 |    0.6080 |       0.6759 |           0.7442 |              0.8046 |                0.9998 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9998 |             0.5973 |  140.2000 |
| transformer_loao_T16_ARP_Spoofing_seed42            | transformer | ARP_Spoofing            |     42 | base  |      0.9941 |     0.9615 |       0.9874 |     0.8839 |      0.8102 |    0.9142 |       0.9781 |           0.0399 |              0.8257 |                0.5260 |                  0.1988 | Benign                 |           0.5260 |             0.0167 |   22.4000 |
| transformer_loao_T16_ARP_Spoofing_seed42            | transformer | ARP_Spoofing            |     42 | F2    |      0.9942 |     0.9609 |       0.9931 |     0.8281 |      0.8367 |    0.9530 |       0.9872 |           0.0294 |              0.8289 |                0.6312 |                  0.2185 | Benign                 |           0.6312 |             0.0162 |  145.6000 |
| transformer_loao_T16_ARP_Spoofing_seed42            | transformer | ARP_Spoofing            |     42 | G     |      0.9914 |     0.8269 |       0.9910 |     0.8086 |      0.6986 |    0.9193 |       0.7816 |           0.0296 |              0.8304 |                0.6058 |                  0.2705 | Benign                 |           0.6058 |             0.0157 |  118.3000 |
| transformer_loao_T16_ARP_Spoofing_seed42            | transformer | ARP_Spoofing            |     42 | N     |      0.9924 |     0.9625 |       0.9850 |     0.8187 |      0.8428 |    0.8856 |       0.9754 |           0.0304 |              0.8360 |                0.5931 |                  0.2902 | Benign                 |           0.5931 |             0.0204 |  112.3000 |
| transformer_loao_T16_ARP_Spoofing_seed42            | transformer | ARP_Spoofing            |     42 | P     |      0.9928 |     0.9612 |       0.9950 |     0.8247 |      0.8979 |    0.9266 |       0.7585 |           0.0141 |              0.8349 |                0.6266 |                  0.2775 | Benign                 |           0.6266 |             0.0201 |  126.6000 |
| transformer_loao_T16_ARP_Spoofing_seed43            | transformer | ARP_Spoofing            |     43 | base  |      0.9910 |     0.8925 |       0.9803 |     0.8162 |      0.7285 |    0.8503 |       0.9451 |           0.0697 |              0.8261 |                0.5607 |                  0.3145 | Benign                 |           0.5607 |             0.0177 |   35.2000 |
| transformer_loao_T16_ARP_Spoofing_seed43            | transformer | ARP_Spoofing            |     43 | F2    |      0.9922 |     0.8729 |       0.9889 |     0.7433 |      0.7060 |    0.8959 |       0.9833 |           0.0325 |              0.8240 |                0.6092 |                  0.2821 | Benign                 |           0.6092 |             0.0171 |  137.2000 |
| transformer_loao_T16_ARP_Spoofing_seed43            | transformer | ARP_Spoofing            |     43 | G     |      0.9898 |     0.8137 |       0.9865 |     0.7591 |      0.5885 |    0.8306 |       0.9589 |           0.0391 |              0.8308 |                0.5908 |                  0.2983 | Benign                 |           0.5908 |             0.0161 |  123.6000 |
| transformer_loao_T16_ARP_Spoofing_seed43            | transformer | ARP_Spoofing            |     43 | N     |      0.9917 |     0.9266 |       0.9877 |     0.8259 |      0.7955 |    0.8692 |       0.9733 |           0.0291 |              0.8338 |                0.6081 |                  0.2983 | Benign                 |           0.6081 |             0.0192 |  104.6000 |
| transformer_loao_T16_ARP_Spoofing_seed43            | transformer | ARP_Spoofing            |     43 | P     |      0.9911 |     0.9128 |       0.9899 |     0.8378 |      0.7518 |    0.9098 |       0.9615 |           0.0393 |              0.8328 |                0.6081 |                  0.3133 | Benign                 |           0.6081 |             0.0189 |  112.5000 |
| transformer_loao_T16_ARP_Spoofing_seed44            | transformer | ARP_Spoofing            |     44 | base  |      0.9920 |     0.9487 |       0.9873 |     0.8077 |      0.8452 |    0.8961 |       0.9633 |           0.0405 |              0.8306 |                0.5827 |                  0.2902 | Benign                 |           0.5827 |             0.0208 |   33.4000 |
| transformer_loao_T16_ARP_Spoofing_seed44            | transformer | ARP_Spoofing            |     44 | F2    |      0.9941 |     0.9269 |       0.9912 |     0.8143 |      0.7444 |    0.9143 |       0.9800 |           0.0305 |              0.8319 |                0.5514 |                  0.3110 | Benign                 |           0.5514 |             0.0178 |  144.8000 |
| transformer_loao_T16_ARP_Spoofing_seed44            | transformer | ARP_Spoofing            |     44 | G     |      0.9871 |     0.7432 |       0.9855 |     0.7160 |      0.5295 |    0.7777 |       0.7960 |           0.0415 |              0.8385 |                0.5942 |                  0.3098 | Benign                 |           0.5942 |             0.0170 |  151.7000 |
| transformer_loao_T16_ARP_Spoofing_seed44            | transformer | ARP_Spoofing            |     44 | N     |      0.9907 |     0.9651 |       0.9795 |     0.7820 |      0.8809 |    0.8719 |       0.9565 |           0.0407 |              0.8279 |                0.5538 |                  0.3445 | Benign                 |           0.5538 |             0.0307 |  127.5000 |
| transformer_loao_T16_ARP_Spoofing_seed44            | transformer | ARP_Spoofing            |     44 | P     |      0.9904 |     0.8775 |       0.9894 |     0.8267 |      0.7078 |    0.8508 |       0.9362 |           0.0416 |              0.8378 |                0.6139 |                  0.3098 | Benign                 |           0.6139 |             0.0192 |  117.7000 |
| transformer_loao_T16_ARP_Spoofing_seed45            | transformer | ARP_Spoofing            |     45 | base  |      0.9860 |     0.9476 |       0.9764 |     0.7863 |      0.9270 |    0.8351 |       0.9510 |           0.0315 |              0.8415 |                0.5954 |                  0.3376 | Benign                 |           0.5954 |             0.0319 |   35.2000 |
| transformer_loao_T16_ARP_Spoofing_seed45            | transformer | ARP_Spoofing            |     45 | F2    |      0.9865 |     0.9502 |       0.9840 |     0.7053 |      0.9267 |    0.8627 |       0.9506 |           0.0366 |              0.8387 |                0.6208 |                  0.3225 | Benign                 |           0.6208 |             0.0311 |  150.5000 |
| transformer_loao_T16_ARP_Spoofing_seed45            | transformer | ARP_Spoofing            |     45 | G     |      0.9835 |     0.9250 |       0.9847 |     0.6988 |      0.9066 |    0.7562 |       0.9587 |           0.0408 |              0.8333 |                0.6139 |                  0.2983 | Benign                 |           0.6139 |             0.0311 |  127.0000 |
| transformer_loao_T16_ARP_Spoofing_seed45            | transformer | ARP_Spoofing            |     45 | N     |      0.9860 |     0.9662 |       0.9795 |     0.7902 |      0.9415 |    0.8488 |       0.9549 |           0.0195 |              0.8448 |                0.6173 |                  0.3318 | Benign                 |           0.6173 |             0.0320 |  104.9000 |
| transformer_loao_T16_ARP_Spoofing_seed45            | transformer | ARP_Spoofing            |     45 | P     |      0.9845 |     0.9289 |       0.9860 |     0.7023 |      0.9137 |    0.7811 |       0.9577 |           0.0390 |              0.8381 |                0.6116 |                  0.3156 | Benign                 |           0.6116 |             0.0313 |  116.6000 |
| transformer_loao_T16_ARP_Spoofing_seed46            | transformer | ARP_Spoofing            |     46 | base  |      0.9865 |     0.9377 |       0.9888 |     0.8395 |      0.8937 |    0.9105 |       0.9805 |           0.0258 |              0.8408 |                0.7861 |                  0.0925 | Benign                 |           0.7861 |             0.0253 |   33.9000 |
| transformer_loao_T16_ARP_Spoofing_seed46            | transformer | ARP_Spoofing            |     46 | F2    |      0.9907 |     0.9600 |       0.9887 |     0.6545 |      0.7715 |    0.8423 |       0.9800 |           0.0417 |              0.8396 |                0.5908 |                  0.3145 | Benign                 |           0.5908 |             0.0221 |  181.1000 |
| transformer_loao_T16_ARP_Spoofing_seed46            | transformer | ARP_Spoofing            |     46 | G     |      0.9861 |     0.9045 |       0.9877 |     0.6401 |      0.8276 |    0.7824 |       0.9535 |           0.0408 |              0.8410 |                0.5688 |                  0.3017 | Benign                 |           0.5688 |             0.0308 |  116.3000 |
| transformer_loao_T16_ARP_Spoofing_seed46            | transformer | ARP_Spoofing            |     46 | N     |      0.9882 |     0.9604 |       0.9869 |     0.8044 |      0.9146 |    0.9052 |       0.9609 |           0.0221 |              0.8410 |                0.6081 |                  0.3306 | Benign                 |           0.6081 |             0.0315 |  102.7000 |
| transformer_loao_T16_ARP_Spoofing_seed46            | transformer | ARP_Spoofing            |     46 | P     |      0.9879 |     0.9568 |       0.9906 |     0.7377 |      0.9086 |    0.8660 |       0.9239 |           0.0302 |              0.8422 |                0.6231 |                  0.3017 | Benign                 |           0.6231 |             0.0316 |  138.1000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed42 | transformer | MQTT-DDoS-Publish_Flood |     42 | base  |      0.4880 |     0.4549 |       0.0456 |     0.4076 |      0.4549 |    0.4549 |       0.1172 |           0.9998 |              0.8556 |                1.0000 |                  1.0000 | MQTT-DoS-Publish_Flood |           1.0000 |             0.9965 |   36.9000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed42 | transformer | MQTT-DDoS-Publish_Flood |     42 | F2    |      0.7249 |     0.5802 |       0.2713 |     0.4715 |      0.5802 |    0.5802 |       0.0976 |           0.9999 |              0.8613 |                0.9995 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9995 |             0.7839 |  167.3000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed42 | transformer | MQTT-DDoS-Publish_Flood |     42 | G     |      0.5936 |     0.5526 |       0.0352 |     0.4992 |      0.5526 |    0.5526 |       0.0147 |           0.9998 |              0.8669 |                1.0000 |                  1.0000 | MQTT-DoS-Publish_Flood |           1.0000 |             0.9965 |  111.8000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed42 | transformer | MQTT-DDoS-Publish_Flood |     42 | N     |      0.6746 |     0.4607 |       0.1183 |     0.4251 |      0.4607 |    0.4607 |       0.3813 |           0.9997 |              0.8656 |                1.0000 |                  1.0000 | MQTT-DoS-Publish_Flood |           1.0000 |             0.9913 |  103.5000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed42 | transformer | MQTT-DDoS-Publish_Flood |     42 | P     |      0.6166 |     0.5568 |       0.0374 |     0.5019 |      0.5568 |    0.5568 |       0.0105 |           0.9998 |              0.8658 |                1.0000 |                  1.0000 | MQTT-DoS-Publish_Flood |           1.0000 |             0.9965 |  117.1000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed43 | transformer | MQTT-DDoS-Publish_Flood |     43 | base  |      0.0895 |     0.5450 |       0.0053 |     0.5244 |      0.5450 |    0.5450 |       0.0033 |           0.9996 |              0.8489 |                1.0000 |                  1.0000 | MQTT-DoS-Publish_Flood |           1.0000 |             0.9965 |   41.9000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed43 | transformer | MQTT-DDoS-Publish_Flood |     43 | F2    |      0.0984 |     0.6129 |       0.0138 |     0.5442 |      0.6129 |    0.6129 |       0.0085 |           0.9995 |              0.8298 |                1.0000 |                  1.0000 | MQTT-DoS-Publish_Flood |           1.0000 |             0.9965 |  151.7000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed43 | transformer | MQTT-DDoS-Publish_Flood |     43 | G     |      0.0140 |     0.5346 |       0.0031 |     0.4367 |      0.5346 |    0.5346 |       0.0030 |           0.9995 |              0.8688 |                1.0000 |                  1.0000 | MQTT-DoS-Publish_Flood |           1.0000 |             0.9964 |  126.1000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed43 | transformer | MQTT-DDoS-Publish_Flood |     43 | N     |      0.5630 |     0.4962 |       0.0147 |     0.4861 |      0.4962 |    0.4962 |       0.0177 |           0.9998 |              0.8688 |                1.0000 |                  1.0000 | MQTT-DoS-Publish_Flood |           1.0000 |             0.9965 |  106.7000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed43 | transformer | MQTT-DDoS-Publish_Flood |     43 | P     |      0.0366 |     0.5529 |       0.0031 |     0.4428 |      0.5529 |    0.5529 |       0.0029 |           0.9993 |              0.8698 |                1.0000 |                  1.0000 | MQTT-DoS-Publish_Flood |           1.0000 |             0.9964 |  118.8000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed44 | transformer | MQTT-DDoS-Publish_Flood |     44 | base  |      0.7711 |     0.6021 |       0.1498 |     0.5494 |      0.6021 |    0.6017 |       0.4331 |           0.9823 |              0.8666 |                0.9886 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9886 |             0.9111 |   34.7000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed44 | transformer | MQTT-DDoS-Publish_Flood |     44 | F2    |      0.6543 |     0.6083 |       0.1431 |     0.4859 |      0.6083 |    0.6047 |       0.1259 |           0.9996 |              0.8672 |                0.9776 |                  0.9974 | MQTT-DoS-Publish_Flood |           0.9776 |             0.8493 |  138.7000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed44 | transformer | MQTT-DDoS-Publish_Flood |     44 | G     |      0.3931 |     0.6718 |       0.0506 |     0.5707 |      0.6718 |    0.6715 |       0.0149 |           0.9996 |              0.8439 |                0.9945 |                  0.9998 | MQTT-DoS-Publish_Flood |           0.9945 |             0.9965 |  117.7000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed44 | transformer | MQTT-DDoS-Publish_Flood |     44 | N     |      0.6810 |     0.6105 |       0.0964 |     0.5644 |      0.6105 |    0.6102 |       0.3379 |           0.9993 |              0.8717 |                0.9900 |                  0.9998 | MQTT-DoS-Publish_Flood |           0.9900 |             0.9843 |  116.0000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed44 | transformer | MQTT-DDoS-Publish_Flood |     44 | P     |      0.4401 |     0.6837 |       0.0702 |     0.5681 |      0.6837 |    0.6826 |       0.0171 |           0.9996 |              0.8620 |                0.9938 |                  0.9998 | MQTT-DoS-Publish_Flood |           0.9938 |             0.9965 |  123.7000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed45 | transformer | MQTT-DDoS-Publish_Flood |     45 | base  |      0.3774 |     0.5384 |       0.0645 |     0.3664 |      0.5384 |    0.5384 |       0.2857 |           0.9996 |              0.8722 |                0.9998 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9998 |             0.9436 |   33.9000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed45 | transformer | MQTT-DDoS-Publish_Flood |     45 | F2    |      0.1912 |     0.6072 |       0.0505 |     0.4995 |      0.6072 |    0.6072 |       0.0485 |           0.9998 |              0.8746 |                0.9988 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9988 |             0.9965 |  151.6000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed45 | transformer | MQTT-DDoS-Publish_Flood |     45 | G     |      0.1197 |     0.6347 |       0.0171 |     0.5747 |      0.6347 |    0.6347 |       0.0104 |           0.9995 |              0.8744 |                1.0000 |                  1.0000 | MQTT-DoS-Publish_Flood |           1.0000 |             0.9965 |  151.6000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed45 | transformer | MQTT-DDoS-Publish_Flood |     45 | N     |      0.3734 |     0.5980 |       0.0463 |     0.4300 |      0.5980 |    0.5980 |       0.2938 |           0.9997 |              0.8734 |                0.9998 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9998 |             0.9957 |  126.1000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed45 | transformer | MQTT-DDoS-Publish_Flood |     45 | P     |      0.1438 |     0.6404 |       0.0209 |     0.5912 |      0.6404 |    0.6404 |       0.0144 |           0.9995 |              0.8748 |                1.0000 |                  1.0000 | MQTT-DoS-Publish_Flood |           1.0000 |             0.9965 |  114.9000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed46 | transformer | MQTT-DDoS-Publish_Flood |     46 | base  |      0.4819 |     0.6670 |       0.1376 |     0.6630 |      0.6670 |    0.6668 |       0.5373 |           0.9768 |              0.8774 |                0.9943 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9943 |             0.8831 |   35.5000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed46 | transformer | MQTT-DDoS-Publish_Flood |     46 | F2    |      0.3199 |     0.6391 |       0.1036 |     0.5703 |      0.6391 |    0.6386 |       0.0873 |           0.9997 |              0.8733 |                0.9888 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9888 |             0.9945 |  146.0000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed46 | transformer | MQTT-DDoS-Publish_Flood |     46 | G     |      0.1283 |     0.5908 |       0.0208 |     0.5719 |      0.5908 |    0.5908 |       0.0216 |           0.9997 |              0.8709 |                0.9969 |                  0.9983 | MQTT-DoS-Publish_Flood |           0.9969 |             0.9965 |  121.1000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed46 | transformer | MQTT-DDoS-Publish_Flood |     46 | N     |      0.4041 |     0.6590 |       0.0950 |     0.6498 |      0.6590 |    0.6588 |       0.4354 |           0.9994 |              0.8768 |                0.9957 |                  1.0000 | MQTT-DoS-Publish_Flood |           0.9957 |             0.9599 |  117.9000 |
| transformer_loao_T16_MQTT-DDoS-Publish_Flood_seed46 | transformer | MQTT-DDoS-Publish_Flood |     46 | P     |      0.1563 |     0.5885 |       0.0224 |     0.5849 |      0.5885 |    0.5884 |       0.0231 |           0.9997 |              0.8711 |                0.9964 |                  0.9993 | MQTT-DoS-Publish_Flood |           0.9964 |             0.9965 |  129.2000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed42     | transformer | MQTT-Malformed_Data     |     42 | base  |      0.9912 |     0.8308 |       0.9835 |     0.6571 |      0.5507 |    0.7081 |       0.9762 |           0.0416 |              0.7988 |                0.4388 |                  0.3730 | Benign                 |           0.4388 |             0.0152 |   41.4000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed42     | transformer | MQTT-Malformed_Data     |     42 | F2    |      0.9890 |     0.7512 |       0.9845 |     0.6335 |      0.5850 |    0.7403 |       0.9519 |           0.0415 |              0.8130 |                0.4734 |                  0.3684 | Benign                 |           0.4734 |             0.0154 |  147.8000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed42     | transformer | MQTT-Malformed_Data     |     42 | G     |      0.9957 |     0.9216 |       0.9860 |     0.7459 |      0.5367 |    0.8237 |       0.8236 |           0.0398 |              0.8122 |                0.3915 |                  0.4342 | Benign                 |           0.3915 |             0.0151 |  118.1000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed42     | transformer | MQTT-Malformed_Data     |     42 | N     |      0.9932 |     0.8916 |       0.9857 |     0.7516 |      0.6170 |    0.8044 |       0.9613 |           0.0413 |              0.8079 |                0.4457 |                  0.3915 | Benign                 |           0.4457 |             0.0164 |  110.2000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed42     | transformer | MQTT-Malformed_Data     |     42 | P     |      0.9962 |     0.9742 |       0.9955 |     0.7835 |      0.8933 |    0.8544 |       0.9545 |           0.0126 |              0.8131 |                0.4030 |                  0.4596 | Benign                 |           0.4030 |             0.0195 |  128.5000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed43     | transformer | MQTT-Malformed_Data     |     43 | base  |      0.9940 |     0.8702 |       0.9860 |     0.6903 |      0.5750 |    0.8058 |       0.9669 |           0.0418 |              0.8145 |                0.4007 |                  0.3279 | Benign                 |           0.4007 |             0.0147 |   39.8000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed43     | transformer | MQTT-Malformed_Data     |     43 | F2    |      0.9956 |     0.9280 |       0.9877 |     0.6406 |      0.6588 |    0.7789 |       0.9781 |           0.0416 |              0.8140 |                0.4215 |                  0.4007 | Recon-OS_Scan          |           0.4596 |             0.0336 |  138.9000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed43     | transformer | MQTT-Malformed_Data     |     43 | G     |      0.9964 |     0.9554 |       0.9916 |     0.7956 |      0.7353 |    0.8647 |       0.9733 |           0.0400 |              0.8076 |                0.5312 |                  0.3291 | Benign                 |           0.5312 |             0.0161 |  116.5000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed43     | transformer | MQTT-Malformed_Data     |     43 | N     |      0.9954 |     0.9483 |       0.9919 |     0.7826 |      0.7903 |    0.8662 |       0.9786 |           0.0414 |              0.8161 |                0.5693 |                  0.2898 | Benign                 |           0.5693 |             0.0179 |  106.0000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed43     | transformer | MQTT-Malformed_Data     |     43 | P     |      0.9959 |     0.9713 |       0.9959 |     0.7725 |      0.9162 |    0.8533 |       0.9824 |           0.0130 |              0.8138 |                0.5554 |                  0.3741 | Benign                 |           0.5554 |             0.0213 |  124.4000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed44     | transformer | MQTT-Malformed_Data     |     44 | base  |      0.9886 |     0.7700 |       0.9571 |     0.5840 |      0.5089 |    0.6888 |       0.8426 |           0.2181 |              0.8185 |                0.3418 |                  0.5104 | Recon-OS_Scan          |           0.3672 |             0.0347 |   33.8000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed44     | transformer | MQTT-Malformed_Data     |     44 | F2    |      0.9892 |     0.7135 |       0.9827 |     0.5587 |      0.5156 |    0.6837 |       0.9711 |           0.0420 |              0.8116 |                0.4238 |                  0.4388 | Benign                 |           0.4238 |             0.0156 |  145.2000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed44     | transformer | MQTT-Malformed_Data     |     44 | G     |      0.9945 |     0.9432 |       0.9808 |     0.5682 |      0.4812 |    0.6731 |       0.8610 |           0.0413 |              0.8154 |                0.3233 |                  0.5185 | Recon-OS_Scan          |           0.3891 |             0.0334 |  154.3000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed44     | transformer | MQTT-Malformed_Data     |     44 | N     |      0.9926 |     0.9312 |       0.9766 |     0.6071 |      0.6001 |    0.6952 |       0.8348 |           0.0897 |              0.8191 |                0.3707 |                  0.5462 | Benign                 |           0.3707 |             0.0186 |  128.1000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed44     | transformer | MQTT-Malformed_Data     |     44 | P     |      0.9949 |     0.9538 |       0.9866 |     0.5968 |      0.5716 |    0.7113 |       0.8586 |           0.0311 |              0.8162 |                0.3661 |                  0.5219 | Benign                 |           0.3661 |             0.0183 |  121.5000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed45     | transformer | MQTT-Malformed_Data     |     45 | base  |      0.9893 |     0.9567 |       0.9865 |     0.6794 |      0.7362 |    0.7547 |       0.9576 |           0.0416 |              0.8186 |                0.5982 |                  0.3545 | Benign                 |           0.5982 |             0.0294 |   40.8000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed45     | transformer | MQTT-Malformed_Data     |     45 | F2    |      0.9894 |     0.9619 |       0.9856 |     0.6344 |      0.7001 |    0.7355 |       0.9811 |           0.0422 |              0.8161 |                0.4711 |                  0.4342 | Benign                 |           0.4711 |             0.0282 |  158.4000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed45     | transformer | MQTT-Malformed_Data     |     45 | G     |      0.9903 |     0.9811 |       0.9886 |     0.6792 |      0.8764 |    0.7648 |       0.9647 |           0.0408 |              0.8188 |                0.5450 |                  0.3095 | Benign                 |           0.5450 |             0.0307 |  118.4000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed45     | transformer | MQTT-Malformed_Data     |     45 | N     |      0.9882 |     0.9547 |       0.9842 |     0.6347 |      0.7220 |    0.7262 |       0.9640 |           0.0416 |              0.8199 |                0.5912 |                  0.3533 | Benign                 |           0.5912 |             0.0318 |  104.3000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed45     | transformer | MQTT-Malformed_Data     |     45 | P     |      0.9904 |     0.9765 |       0.9902 |     0.6575 |      0.9245 |    0.7417 |       0.9639 |           0.0219 |              0.8205 |                0.5600 |                  0.3083 | Benign                 |           0.5600 |             0.0314 |  128.3000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed46     | transformer | MQTT-Malformed_Data     |     46 | base  |      0.9938 |     0.9512 |       0.9863 |     0.7235 |      0.6556 |    0.7773 |       0.9769 |           0.0410 |              0.8218 |                0.4330 |                  0.4192 | Benign                 |           0.4330 |             0.0185 |   34.2000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed46     | transformer | MQTT-Malformed_Data     |     46 | F2    |      0.9961 |     0.9758 |       0.9887 |     0.6556 |      0.7101 |    0.7972 |       0.9859 |           0.0409 |              0.8166 |                0.4654 |                  0.4042 | Benign                 |           0.4654 |             0.0186 |  175.8000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed46     | transformer | MQTT-Malformed_Data     |     46 | G     |      0.9941 |     0.9491 |       0.9897 |     0.7761 |      0.7327 |    0.8408 |       0.9801 |           0.0404 |              0.8181 |                0.4527 |                  0.3580 | Benign                 |           0.4527 |             0.0183 |  116.4000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed46     | transformer | MQTT-Malformed_Data     |     46 | N     |      0.9933 |     0.9651 |       0.9874 |     0.7165 |      0.7073 |    0.7888 |       0.9573 |           0.0412 |              0.8182 |                0.4630 |                  0.4296 | Benign                 |           0.4630 |             0.0202 |  105.1000 |
| transformer_loao_T16_MQTT-Malformed_Data_seed46     | transformer | MQTT-Malformed_Data     |     46 | P     |      0.9945 |     0.9702 |       0.9945 |     0.7542 |      0.8890 |    0.8364 |       0.9792 |           0.0359 |              0.8192 |                0.4734 |                  0.3718 | Benign                 |           0.4734 |             0.0212 |  128.5000 |
| transformer_loao_T16_Recon-VulScan_seed42           | transformer | Recon-VulScan           |     42 | base  |      0.9865 |     0.8042 |       0.9835 |     0.5805 |      0.6616 |    0.6826 |       0.8635 |           0.0422 |              0.8424 |                0.3130 |                  0.5866 | Recon-Port_Scan        |           0.3760 |             0.0231 |   35.0000 |
| transformer_loao_T16_Recon-VulScan_seed42           | transformer | Recon-VulScan           |     42 | F2    |      0.9899 |     0.9182 |       0.9835 |     0.5426 |      0.6103 |    0.7023 |       0.9588 |           0.0422 |              0.8428 |                0.3780 |                  0.5413 | Benign                 |           0.3780 |             0.0195 |  159.9000 |
| transformer_loao_T16_Recon-VulScan_seed42           | transformer | Recon-VulScan           |     42 | G     |      0.9912 |     0.8786 |       0.9796 |     0.5579 |      0.4565 |    0.6714 |       0.9407 |           0.0410 |              0.8248 |                0.3799 |                  0.5197 | Benign                 |           0.3799 |             0.0153 |  112.5000 |
| transformer_loao_T16_Recon-VulScan_seed42           | transformer | Recon-VulScan           |     42 | N     |      0.9882 |     0.9144 |       0.9843 |     0.5921 |      0.6912 |    0.6750 |       0.9223 |           0.0421 |              0.8443 |                0.3819 |                  0.5472 | Benign                 |           0.3819 |             0.0305 |  115.5000 |
| transformer_loao_T16_Recon-VulScan_seed42           | transformer | Recon-VulScan           |     42 | P     |      0.9914 |     0.9060 |       0.9817 |     0.5616 |      0.4988 |    0.6588 |       0.9074 |           0.0405 |              0.8331 |                0.3780 |                  0.5354 | Benign                 |           0.3780 |             0.0169 |  113.3000 |
| transformer_loao_T16_Recon-VulScan_seed43           | transformer | Recon-VulScan           |     43 | base  |      0.9870 |     0.7722 |       0.9773 |     0.5926 |      0.4155 |    0.6534 |       0.9497 |           0.0419 |              0.8368 |                0.2382 |                  0.6929 | Recon-Port_Scan        |           0.2835 |             0.0383 |   42.1000 |
| transformer_loao_T16_Recon-VulScan_seed43           | transformer | Recon-VulScan           |     43 | F2    |      0.9872 |     0.7111 |       0.9766 |     0.5238 |      0.3633 |    0.6578 |       0.9716 |           0.0420 |              0.8386 |                0.2264 |                  0.6890 | Recon-Port_Scan        |           0.2559 |             0.0396 |  150.0000 |
| transformer_loao_T16_Recon-VulScan_seed43           | transformer | Recon-VulScan           |     43 | G     |      0.9883 |     0.7379 |       0.9753 |     0.5208 |      0.3009 |    0.6386 |       0.9669 |           0.0414 |              0.8366 |                0.2362 |                  0.6634 | Recon-Port_Scan        |           0.2933 |             0.0383 |  121.5000 |
| transformer_loao_T16_Recon-VulScan_seed43           | transformer | Recon-VulScan           |     43 | N     |      0.9882 |     0.8435 |       0.9780 |     0.5983 |      0.4977 |    0.6703 |       0.9139 |           0.0521 |              0.8409 |                0.2756 |                  0.6772 | Recon-Port_Scan        |           0.3287 |             0.0371 |  133.1000 |
| transformer_loao_T16_Recon-VulScan_seed43           | transformer | Recon-VulScan           |     43 | P     |      0.9911 |     0.9503 |       0.9815 |     0.5308 |      0.5914 |    0.6534 |       0.9650 |           0.0417 |              0.8385 |                0.2697 |                  0.6693 | Recon-Port_Scan        |           0.2874 |             0.0263 |  115.5000 |
| transformer_loao_T16_Recon-VulScan_seed44           | transformer | Recon-VulScan           |     44 | base  |      0.9867 |     0.7822 |       0.9779 |     0.5962 |      0.6576 |    0.6537 |       0.9679 |           0.0993 |              0.8371 |                0.3484 |                  0.5472 | Benign                 |           0.3484 |             0.0287 |   35.1000 |
| transformer_loao_T16_Recon-VulScan_seed44           | transformer | Recon-VulScan           |     44 | F2    |      0.9874 |     0.7562 |       0.9813 |     0.5395 |      0.4985 |    0.6790 |       0.9737 |           0.0421 |              0.8419 |                0.3425 |                  0.5689 | Recon-Port_Scan        |           0.3583 |             0.0388 |  136.6000 |
| transformer_loao_T16_Recon-VulScan_seed44           | transformer | Recon-VulScan           |     44 | G     |      0.9901 |     0.7837 |       0.9806 |     0.6519 |      0.4368 |    0.7042 |       0.9607 |           0.0409 |              0.8414 |                0.3287 |                  0.6024 | Recon-Port_Scan        |           0.3386 |             0.0391 |  117.3000 |
| transformer_loao_T16_Recon-VulScan_seed44           | transformer | Recon-VulScan           |     44 | N     |      0.9882 |     0.8462 |       0.9753 |     0.6350 |      0.7141 |    0.7025 |       0.9274 |           0.1272 |              0.8434 |                0.3327 |                  0.5748 | Recon-Port_Scan        |           0.3740 |             0.0152 |  115.5000 |
| transformer_loao_T16_Recon-VulScan_seed44           | transformer | Recon-VulScan           |     44 | P     |      0.9926 |     0.9730 |       0.9885 |     0.6236 |      0.7800 |    0.6926 |       0.9539 |           0.0395 |              0.8392 |                0.3465 |                  0.5965 | Benign                 |           0.3465 |             0.0278 |  125.3000 |
| transformer_loao_T16_Recon-VulScan_seed45           | transformer | Recon-VulScan           |     45 | base  |      0.9849 |     0.7963 |       0.9811 |     0.5549 |      0.5496 |    0.6439 |       0.9202 |           0.0425 |              0.8225 |                0.2362 |                  0.7087 | Recon-Port_Scan        |           0.3799 |             0.0221 |   33.6000 |
| transformer_loao_T16_Recon-VulScan_seed45           | transformer | Recon-VulScan           |     45 | F2    |      0.9909 |     0.9540 |       0.9795 |     0.4701 |      0.5054 |    0.5872 |       0.9782 |           0.0417 |              0.8344 |                0.2323 |                  0.7500 | Recon-Port_Scan        |           0.4803 |             0.0309 |  146.3000 |
| transformer_loao_T16_Recon-VulScan_seed45           | transformer | Recon-VulScan           |     45 | G     |      0.9900 |     0.9665 |       0.9808 |     0.5077 |      0.5571 |    0.6613 |       0.9588 |           0.0409 |              0.8358 |                0.2224 |                  0.6929 | Recon-Port_Scan        |           0.4173 |             0.0209 |  139.3000 |
| transformer_loao_T16_Recon-VulScan_seed45           | transformer | Recon-VulScan           |     45 | N     |      0.9847 |     0.8078 |       0.9821 |     0.5385 |      0.6031 |    0.6319 |       0.9057 |           0.0423 |              0.8407 |                0.2421 |                  0.7146 | Recon-Port_Scan        |           0.4154 |             0.0217 |  111.1000 |
| transformer_loao_T16_Recon-VulScan_seed45           | transformer | Recon-VulScan           |     45 | P     |      0.9891 |     0.9649 |       0.9849 |     0.4780 |      0.7964 |    0.5508 |       0.9624 |           0.0412 |              0.8366 |                0.2500 |                  0.6831 | Recon-Port_Scan        |           0.4193 |             0.0126 |  147.1000 |
| transformer_loao_T16_Recon-VulScan_seed46           | transformer | Recon-VulScan           |     46 | base  |      0.9863 |     0.8123 |       0.9750 |     0.5323 |      0.4431 |    0.5790 |       0.9445 |           0.0472 |              0.8389 |                0.1673 |                  0.7972 | Recon-Port_Scan        |           0.3583 |             0.0273 |   35.5000 |
| transformer_loao_T16_Recon-VulScan_seed46           | transformer | Recon-VulScan           |     46 | F2    |      0.9836 |     0.6236 |       0.9806 |     0.5489 |      0.5048 |    0.6435 |       0.9418 |           0.0425 |              0.8402 |                0.2008 |                  0.7500 | Recon-Port_Scan        |           0.4094 |             0.0390 |  178.3000 |
| transformer_loao_T16_Recon-VulScan_seed46           | transformer | Recon-VulScan           |     46 | G     |      0.9896 |     0.7560 |       0.9815 |     0.6368 |      0.4927 |    0.6979 |       0.9637 |           0.0407 |              0.7571 |                0.0394 |                  0.7382 | Recon-Port_Scan        |           0.3799 |             0.0385 |  129.6000 |
| transformer_loao_T16_Recon-VulScan_seed46           | transformer | Recon-VulScan           |     46 | N     |      0.9870 |     0.8722 |       0.9836 |     0.5717 |      0.6898 |    0.6636 |       0.9167 |           0.0420 |              0.8403 |                0.2047 |                  0.7618 | Recon-Port_Scan        |           0.4311 |             0.0152 |  110.6000 |
| transformer_loao_T16_Recon-VulScan_seed46           | transformer | Recon-VulScan           |     46 | P     |      0.9938 |     0.9696 |       0.9862 |     0.6644 |      0.6326 |    0.7953 |       0.9660 |           0.0395 |              0.8351 |                0.2067 |                  0.7323 | Recon-Port_Scan        |           0.3898 |             0.0397 |  123.2000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed42          | transformer | TCP_IP-DoS-UDP          |     42 | base  |      0.7263 |     0.8116 |       0.8434 |     0.8361 |      0.8118 |    0.8119 |       0.8372 |           0.3224 |              0.7959 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.2517 |   35.9000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed42          | transformer | TCP_IP-DoS-UDP          |     42 | F2    |      0.8981 |     0.9994 |       0.9330 |     0.9606 |      0.9995 |    0.9996 |       0.8872 |           0.1391 |              0.7999 |                0.9999 |                  0.9999 | TCP_IP-DDoS-UDP        |           0.9999 |             0.4202 |  153.2000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed42          | transformer | TCP_IP-DoS-UDP          |     42 | G     |      0.2902 |     0.1603 |       0.4283 |     0.2900 |      0.1602 |    0.1603 |       0.2607 |           0.6470 |              0.7961 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.3975 |  129.0000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed42          | transformer | TCP_IP-DoS-UDP          |     42 | N     |      0.3513 |     0.4159 |       0.4778 |     0.5377 |      0.4161 |    0.4162 |       0.6415 |           0.6384 |              0.7993 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.4244 |  108.4000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed42          | transformer | TCP_IP-DoS-UDP          |     42 | P     |      0.2762 |     0.0960 |       0.4750 |     0.1635 |      0.0959 |    0.0960 |       0.5843 |           0.6218 |              0.7954 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.3883 |  117.6000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed43          | transformer | TCP_IP-DoS-UDP          |     43 | base  |      0.5321 |     0.0061 |       0.6476 |     0.0076 |      0.0061 |    0.0061 |       0.6687 |           0.3942 |              0.8020 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.2179 |   35.9000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed43          | transformer | TCP_IP-DoS-UDP          |     43 | F2    |      0.7328 |     0.2812 |       0.9349 |     0.6737 |      0.9880 |    0.7388 |       0.9926 |           0.0936 |              0.7170 |                0.7660 |                  0.9996 | TCP_IP-DDoS-UDP        |           0.7660 |             0.0593 |  146.4000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed43          | transformer | TCP_IP-DoS-UDP          |     43 | G     |      0.1442 |     0.0220 |       0.5572 |     0.0212 |      0.0220 |    0.0220 |       0.1618 |           0.5020 |              0.8068 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.3018 |  123.2000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed43          | transformer | TCP_IP-DoS-UDP          |     43 | N     |      0.3396 |     0.0128 |       0.5908 |     0.0182 |      0.0128 |    0.0128 |       0.6679 |           0.5079 |              0.8077 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.2149 |  105.6000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed43          | transformer | TCP_IP-DoS-UDP          |     43 | P     |      0.3387 |     0.0454 |       0.5949 |     0.0495 |      0.0454 |    0.0454 |       0.5857 |           0.4497 |              0.8083 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.2376 |  113.6000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed44          | transformer | TCP_IP-DoS-UDP          |     44 | base  |      0.5513 |     0.0102 |       0.6879 |     0.0116 |      0.0102 |    0.0102 |       0.5695 |           0.3315 |              0.7991 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.1981 |   41.4000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed44          | transformer | TCP_IP-DoS-UDP          |     44 | F2    |      0.8750 |     0.9315 |       0.9282 |     0.8874 |      0.9313 |    0.9313 |       0.9569 |           0.1744 |              0.8037 |                0.9998 |                  0.9999 | TCP_IP-DDoS-UDP        |           0.9998 |             0.2315 |  149.3000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed44          | transformer | TCP_IP-DoS-UDP          |     44 | G     |      0.3463 |     0.0192 |       0.5138 |     0.0170 |      0.0192 |    0.0192 |       0.0689 |           0.5156 |              0.7950 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.2590 |  127.0000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed44          | transformer | TCP_IP-DoS-UDP          |     44 | N     |      0.6043 |     0.0119 |       0.6958 |     0.0116 |      0.0119 |    0.0119 |       0.6203 |           0.3232 |              0.8034 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.1978 |  134.8000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed44          | transformer | TCP_IP-DoS-UDP          |     44 | P     |      0.3589 |     0.0977 |       0.5993 |     0.1263 |      0.0976 |    0.0976 |       0.3103 |           0.5179 |              0.8001 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.3027 |  127.6000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed45          | transformer | TCP_IP-DoS-UDP          |     45 | base  |      0.6644 |     0.4236 |       0.7883 |     0.3904 |      0.4236 |    0.4236 |       0.4814 |           0.3238 |              0.8033 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.2126 |   35.7000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed45          | transformer | TCP_IP-DoS-UDP          |     45 | F2    |      0.4962 |     0.2987 |       0.5994 |     0.2435 |      0.2982 |    0.2982 |       0.8886 |           0.5120 |              0.8073 |                0.9998 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9998 |             0.2449 |  151.4000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed45          | transformer | TCP_IP-DoS-UDP          |     45 | G     |      0.6252 |     0.2863 |       0.7452 |     0.2175 |      0.2863 |    0.2863 |       0.3729 |           0.3316 |              0.7932 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.2257 |  127.6000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed45          | transformer | TCP_IP-DoS-UDP          |     45 | N     |      0.7058 |     0.4766 |       0.8174 |     0.3874 |      0.4766 |    0.4766 |       0.6113 |           0.3035 |              0.8088 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.2025 |  105.9000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed45          | transformer | TCP_IP-DoS-UDP          |     45 | P     |      0.6582 |     0.3407 |       0.7544 |     0.2833 |      0.3406 |    0.3406 |       0.4381 |           0.3368 |              0.8070 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.2284 |  117.1000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed46          | transformer | TCP_IP-DoS-UDP          |     46 | base  |      0.1194 |     0.0038 |       0.3734 |     0.0031 |      0.0038 |    0.0038 |       0.3366 |           0.6793 |              0.7817 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.3645 |   35.3000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed46          | transformer | TCP_IP-DoS-UDP          |     46 | F2    |      0.1358 |     0.1111 |       0.1930 |     0.1011 |      0.1111 |    0.1111 |       0.3008 |           0.8765 |              0.7918 |                0.9998 |                  0.9992 | TCP_IP-DDoS-UDP        |           0.9998 |             0.5655 |  175.0000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed46          | transformer | TCP_IP-DoS-UDP          |     46 | G     |      0.1101 |     0.0391 |       0.1459 |     0.0444 |      0.0389 |    0.0389 |       0.2723 |           0.8678 |              0.7943 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.6978 |  140.0000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed46          | transformer | TCP_IP-DoS-UDP          |     46 | N     |      0.1250 |     0.0064 |       0.3987 |     0.0052 |      0.0064 |    0.0064 |       0.4694 |           0.6581 |              0.7931 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.4083 |  107.0000 |
| transformer_loao_T16_TCP_IP-DoS-UDP_seed46          | transformer | TCP_IP-DoS-UDP          |     46 | P     |      0.1258 |     0.0372 |       0.2398 |     0.0370 |      0.0371 |    0.0371 |       0.2731 |           0.8115 |              0.7925 |                0.9999 |                  1.0000 | TCP_IP-DDoS-UDP        |           0.9999 |             0.2833 |  152.5000 |

## Hypotheses H3/H4 (Protocol v2 contrasts)

| hypothesis   | model       | group   | contrast   | metric            |   n_seeds |   seeds_positive |    mean |      lo |      hi | verdict                  |
|:-------------|:------------|:--------|:-----------|:------------------|----------:|-----------------:|--------:|--------:|--------:|:-------------------------|
| H3a          | trace_moe   | flood   | G - N      | A_sib_raw         |         5 |                3 |  0.0410 | -0.1360 |  0.2361 | INCONCLUSIVE             |
| H3a          | transformer | flood   | G - N      | A_sib_raw         |         5 |                2 | -0.0237 | -0.0671 |  0.0197 | INCONCLUSIVE             |
| H3b          | trace_moe   | flood   | G - base   | A_sib_raw         |         5 |                4 |  0.0746 | -0.1240 |  0.2648 | INCONCLUSIVE             |
| H3b          | transformer | flood   | G - base   | A_sib_raw         |         5 |                2 | -0.0552 | -0.1697 |  0.0154 | INCONCLUSIVE             |
| H3c          | trace_moe   | benign  | P - N      | A_sib_raw         |         5 |                4 |  0.1056 |  0.0338 |  0.1730 | SUPPORTED                |
| H3c          | transformer | benign  | P - N      | A_sib_raw         |         5 |                4 |  0.0444 | -0.0075 |  0.0921 | INCONCLUSIVE             |
| H3d          | trace_moe   | benign  | G - N      | A_sib_raw         |         5 |                0 | -0.0833 | -0.1038 | -0.0638 | NOT SUPPORTED (opposite) |
| H3d          | transformer | benign  | G - N      | A_sib_raw         |         5 |                1 | -0.1234 | -0.1974 | -0.0419 | NOT SUPPORTED (opposite) |
| H3e          | trace_moe   | flood   | F2 - G     | A_sib_raw         |         5 |                2 |  0.0255 | -0.0747 |  0.1655 | INCONCLUSIVE             |
| H3e          | transformer | flood   | F2 - G     | A_sib_raw         |         5 |                4 |  0.2865 |  0.0941 |  0.4671 | SUPPORTED                |
| H4a          | trace_moe   | all     | G - base   | known_macro_f1_19 |         5 |                5 |  0.0029 |  0.0014 |  0.0043 | SUPPORTED (non-inferior) |
| H4a          | transformer | all     | G - base   | known_macro_f1_19 |         5 |                2 | -0.0026 | -0.0093 |  0.0026 | SUPPORTED (non-inferior) |
| H4b          | trace_moe   | all     | P - base   | known_macro_f1_19 |         5 |                5 |  0.0025 |  0.0016 |  0.0033 | SUPPORTED (non-inferior) |
| H4b          | transformer | all     | P - base   | known_macro_f1_19 |         5 |                4 |  0.0032 |  0.0010 |  0.0055 | SUPPORTED (non-inferior) |

## Stage 3 (thresholds on Benign validation windows)

| arm   | attack                  |   seed | score_budget   |   heldout_detection |   benign_test_alert_rate |   benign_alerts_per_10k |
|:------|:------------------------|-------:|:---------------|--------------------:|-------------------------:|------------------------:|
| base  | ARP_Spoofing            |     42 | raw_b0.01      |              0.1422 |                   0.0030 |                 29.7936 |
| base  | ARP_Spoofing            |     42 | raw_b0.05      |              0.2925 |                   0.0272 |                271.8664 |
| base  | ARP_Spoofing            |     42 | z_b0.01        |              0.0879 |                   0.0029 |                 28.7295 |
| base  | ARP_Spoofing            |     42 | z_b0.05        |              0.1954 |                   0.0275 |                275.0585 |
| base  | ARP_Spoofing            |     42 | pc_b0.01       |              0.2104 |                   0.0028 |                 28.1975 |
| base  | ARP_Spoofing            |     42 | pc_b0.05       |              0.3676 |                   0.0261 |                260.6938 |
| F2    | ARP_Spoofing            |     42 | raw_b0.01      |              0.2347 |                   0.0092 |                 91.5088 |
| F2    | ARP_Spoofing            |     42 | raw_b0.05      |              0.3942 |                   0.0319 |                319.2169 |
| F2    | ARP_Spoofing            |     42 | z_b0.01        |              0.1688 |                   0.0122 |                121.8344 |
| F2    | ARP_Spoofing            |     42 | z_b0.05        |              0.3225 |                   0.0319 |                318.6848 |
| F2    | ARP_Spoofing            |     42 | pc_b0.01       |              0.2590 |                   0.0077 |                 77.1441 |
| F2    | ARP_Spoofing            |     42 | pc_b0.05       |              0.4220 |                   0.0319 |                319.2169 |
| G     | ARP_Spoofing            |     42 | raw_b0.01      |              0.0647 |                   0.0016 |                 15.9608 |
| G     | ARP_Spoofing            |     42 | raw_b0.05      |              0.1595 |                   0.0126 |                126.0907 |
| G     | ARP_Spoofing            |     42 | z_b0.01        |              0.0266 |                   0.0016 |                 15.9608 |
| G     | ARP_Spoofing            |     42 | z_b0.05        |              0.1399 |                   0.0126 |                126.0907 |
| G     | ARP_Spoofing            |     42 | pc_b0.01       |              0.1191 |                   0.0014 |                 13.8327 |
| G     | ARP_Spoofing            |     42 | pc_b0.05       |              0.2173 |                   0.0127 |                127.1547 |
| N     | ARP_Spoofing            |     42 | raw_b0.01      |              0.2023 |                   0.0049 |                 49.4786 |
| N     | ARP_Spoofing            |     42 | raw_b0.05      |              0.3225 |                   0.0310 |                310.1724 |
| N     | ARP_Spoofing            |     42 | z_b0.01        |              0.1931 |                   0.0048 |                 48.4146 |
| N     | ARP_Spoofing            |     42 | z_b0.05        |              0.3711 |                   0.0303 |                303.2560 |
| N     | ARP_Spoofing            |     42 | pc_b0.01       |              0.2566 |                   0.0041 |                 41.4982 |
| N     | ARP_Spoofing            |     42 | pc_b0.05       |              0.3792 |                   0.0305 |                304.8521 |
| P     | ARP_Spoofing            |     42 | raw_b0.01      |              0.3052 |                   0.0026 |                 25.5373 |
| P     | ARP_Spoofing            |     42 | raw_b0.05      |              0.6185 |                   0.0163 |                162.8006 |
| P     | ARP_Spoofing            |     42 | z_b0.01        |              0.2578 |                   0.0031 |                 30.8576 |
| P     | ARP_Spoofing            |     42 | z_b0.05        |              0.6150 |                   0.0163 |                162.8006 |
| P     | ARP_Spoofing            |     42 | pc_b0.01       |              0.3480 |                   0.0026 |                 25.5373 |
| P     | ARP_Spoofing            |     42 | pc_b0.05       |              0.6382 |                   0.0157 |                157.4803 |
| base  | ARP_Spoofing            |     43 | raw_b0.01      |              0.1133 |                   0.0049 |                 48.9466 |
| base  | ARP_Spoofing            |     43 | raw_b0.05      |              0.1838 |                   0.0194 |                193.6582 |
| base  | ARP_Spoofing            |     43 | z_b0.01        |              0.1168 |                   0.0048 |                 47.8825 |
| base  | ARP_Spoofing            |     43 | z_b0.05        |              0.2497 |                   0.0187 |                186.7419 |
| base  | ARP_Spoofing            |     43 | pc_b0.01       |              0.1792 |                   0.0038 |                 37.7740 |
| base  | ARP_Spoofing            |     43 | pc_b0.05       |              0.2717 |                   0.0186 |                185.6778 |
| F2    | ARP_Spoofing            |     43 | raw_b0.01      |              0.1561 |                   0.0081 |                 80.8683 |
| F2    | ARP_Spoofing            |     43 | raw_b0.05      |              0.2289 |                   0.0343 |                343.1581 |
| F2    | ARP_Spoofing            |     43 | z_b0.01        |              0.1827 |                   0.0078 |                 77.6761 |
| F2    | ARP_Spoofing            |     43 | z_b0.05        |              0.2763 |                   0.0325 |                324.5371 |
| F2    | ARP_Spoofing            |     43 | pc_b0.01       |              0.1746 |                   0.0059 |                 58.5231 |
| F2    | ARP_Spoofing            |     43 | pc_b0.05       |              0.2543 |                   0.0325 |                325.0692 |
| G     | ARP_Spoofing            |     43 | raw_b0.01      |              0.0925 |                   0.0138 |                138.3273 |
| G     | ARP_Spoofing            |     43 | raw_b0.05      |              0.1017 |                   0.0868 |                868.2698 |
| G     | ARP_Spoofing            |     43 | z_b0.01        |              0.2393 |                   0.0132 |                132.4750 |
| G     | ARP_Spoofing            |     43 | z_b0.05        |              0.2948 |                   0.0857 |                857.0973 |
| G     | ARP_Spoofing            |     43 | pc_b0.01       |              0.1202 |                   0.0134 |                133.5391 |
| G     | ARP_Spoofing            |     43 | pc_b0.05       |              0.1364 |                   0.0863 |                863.4816 |
| N     | ARP_Spoofing            |     43 | raw_b0.01      |              0.1838 |                   0.0063 |                 62.7793 |
| N     | ARP_Spoofing            |     43 | raw_b0.05      |              0.2451 |                   0.0180 |                180.3575 |
| N     | ARP_Spoofing            |     43 | z_b0.01        |              0.1769 |                   0.0062 |                 62.2473 |
| N     | ARP_Spoofing            |     43 | z_b0.05        |              0.3098 |                   0.0177 |                176.6333 |
| N     | ARP_Spoofing            |     43 | pc_b0.01       |              0.2150 |                   0.0054 |                 53.7348 |
| N     | ARP_Spoofing            |     43 | pc_b0.05       |              0.3145 |                   0.0178 |                178.2294 |
| P     | ARP_Spoofing            |     43 | raw_b0.01      |              0.3803 |                   0.0013 |                 13.3007 |
| P     | ARP_Spoofing            |     43 | raw_b0.05      |              0.4705 |                   0.0043 |                 43.0943 |
| P     | ARP_Spoofing            |     43 | z_b0.01        |              0.3850 |                   0.0013 |                 12.7687 |
| P     | ARP_Spoofing            |     43 | z_b0.05        |              0.5052 |                   0.0043 |                 43.0943 |
| P     | ARP_Spoofing            |     43 | pc_b0.01       |              0.3988 |                   0.0014 |                 14.3648 |
| P     | ARP_Spoofing            |     43 | pc_b0.05       |              0.4821 |                   0.0044 |                 44.1583 |
| base  | ARP_Spoofing            |     44 | raw_b0.01      |              0.2867 |                   0.0028 |                 27.6655 |
| base  | ARP_Spoofing            |     44 | raw_b0.05      |              0.6162 |                   0.0229 |                228.7721 |
| base  | ARP_Spoofing            |     44 | z_b0.01        |              0.2370 |                   0.0029 |                 28.7295 |
| base  | ARP_Spoofing            |     44 | z_b0.05        |              0.5873 |                   0.0211 |                210.6831 |
| base  | ARP_Spoofing            |     44 | pc_b0.01       |              0.3376 |                   0.0027 |                 27.1334 |
| base  | ARP_Spoofing            |     44 | pc_b0.05       |              0.7387 |                   0.0222 |                222.3877 |
| F2    | ARP_Spoofing            |     44 | raw_b0.01      |              0.2486 |                   0.0023 |                 23.4092 |
| F2    | ARP_Spoofing            |     44 | raw_b0.05      |              0.5746 |                   0.0207 |                207.4910 |
| F2    | ARP_Spoofing            |     44 | z_b0.01        |              0.1850 |                   0.0021 |                 20.7491 |
| F2    | ARP_Spoofing            |     44 | z_b0.05        |              0.5110 |                   0.0202 |                201.6386 |
| F2    | ARP_Spoofing            |     44 | pc_b0.01       |              0.3803 |                   0.0026 |                 26.0694 |
| F2    | ARP_Spoofing            |     44 | pc_b0.05       |              0.6243 |                   0.0219 |                219.1956 |
| G     | ARP_Spoofing            |     44 | raw_b0.01      |              0.1884 |                   0.0018 |                 18.0890 |
| G     | ARP_Spoofing            |     44 | raw_b0.05      |              0.3387 |                   0.0226 |                225.5799 |
| G     | ARP_Spoofing            |     44 | z_b0.01        |              0.1121 |                   0.0013 |                 12.7687 |
| G     | ARP_Spoofing            |     44 | z_b0.05        |              0.2844 |                   0.0241 |                241.0087 |
| G     | ARP_Spoofing            |     44 | pc_b0.01       |              0.2439 |                   0.0019 |                 19.1530 |
| G     | ARP_Spoofing            |     44 | pc_b0.05       |              0.4023 |                   0.0213 |                212.8112 |
| N     | ARP_Spoofing            |     44 | raw_b0.01      |              0.4393 |                   0.0027 |                 27.1334 |
| N     | ARP_Spoofing            |     44 | raw_b0.05      |              0.7526 |                   0.0187 |                186.7419 |
| N     | ARP_Spoofing            |     44 | z_b0.01        |              0.2601 |                   0.0024 |                 23.9413 |
| N     | ARP_Spoofing            |     44 | z_b0.05        |              0.6590 |                   0.0184 |                183.5497 |
| N     | ARP_Spoofing            |     44 | pc_b0.01       |              0.4867 |                   0.0024 |                 24.4733 |
| N     | ARP_Spoofing            |     44 | pc_b0.05       |              0.7757 |                   0.0185 |                184.6137 |
| P     | ARP_Spoofing            |     44 | raw_b0.01      |              0.1723 |                   0.0016 |                 15.9608 |
| P     | ARP_Spoofing            |     44 | raw_b0.05      |              0.3792 |                   0.0164 |                164.3967 |
| P     | ARP_Spoofing            |     44 | z_b0.01        |              0.1653 |                   0.0018 |                 17.5569 |
| P     | ARP_Spoofing            |     44 | z_b0.05        |              0.4370 |                   0.0163 |                162.8006 |
| P     | ARP_Spoofing            |     44 | pc_b0.01       |              0.2116 |                   0.0021 |                 21.2811 |
| P     | ARP_Spoofing            |     44 | pc_b0.05       |              0.4347 |                   0.0163 |                162.8006 |
| base  | ARP_Spoofing            |     45 | raw_b0.01      |              0.0439 |                   0.0029 |                 28.7295 |
| base  | ARP_Spoofing            |     45 | raw_b0.05      |              0.1931 |                   0.0165 |                164.9287 |
| base  | ARP_Spoofing            |     45 | z_b0.01        |              0.0289 |                   0.0026 |                 26.0694 |
| base  | ARP_Spoofing            |     45 | z_b0.05        |              0.1607 |                   0.0149 |                149.4999 |
| base  | ARP_Spoofing            |     45 | pc_b0.01       |              0.1572 |                   0.0044 |                 43.6263 |
| base  | ARP_Spoofing            |     45 | pc_b0.05       |              0.2913 |                   0.0171 |                170.7810 |
| F2    | ARP_Spoofing            |     45 | raw_b0.01      |              0.0647 |                   0.0016 |                 15.9608 |
| F2    | ARP_Spoofing            |     45 | raw_b0.05      |              0.1850 |                   0.0097 |                 96.8291 |
| F2    | ARP_Spoofing            |     45 | z_b0.01        |              0.0335 |                   0.0012 |                 11.7046 |
| F2    | ARP_Spoofing            |     45 | z_b0.05        |              0.1780 |                   0.0088 |                 88.3167 |
| F2    | ARP_Spoofing            |     45 | pc_b0.01       |              0.1630 |                   0.0029 |                 29.2615 |
| F2    | ARP_Spoofing            |     45 | pc_b0.05       |              0.2971 |                   0.0124 |                124.4946 |
| G     | ARP_Spoofing            |     45 | raw_b0.01      |              0.2092 |                   0.0055 |                 55.3309 |
| G     | ARP_Spoofing            |     45 | raw_b0.05      |              0.4948 |                   0.0286 |                285.6991 |
| G     | ARP_Spoofing            |     45 | z_b0.01        |              0.1769 |                   0.0060 |                 59.5871 |
| G     | ARP_Spoofing            |     45 | z_b0.05        |              0.5064 |                   0.0287 |                287.2952 |
| G     | ARP_Spoofing            |     45 | pc_b0.01       |              0.2624 |                   0.0053 |                 53.2028 |
| G     | ARP_Spoofing            |     45 | pc_b0.05       |              0.5919 |                   0.0288 |                287.8272 |
| N     | ARP_Spoofing            |     45 | raw_b0.01      |              0.1364 |                   0.0037 |                 36.7099 |
| N     | ARP_Spoofing            |     45 | raw_b0.05      |              0.2705 |                   0.0208 |                208.0230 |
| N     | ARP_Spoofing            |     45 | z_b0.01        |              0.1064 |                   0.0040 |                 40.4341 |
| N     | ARP_Spoofing            |     45 | z_b0.05        |              0.2486 |                   0.0206 |                205.8949 |
| N     | ARP_Spoofing            |     45 | pc_b0.01       |              0.1861 |                   0.0039 |                 39.3701 |
| N     | ARP_Spoofing            |     45 | pc_b0.05       |              0.3434 |                   0.0212 |                212.2792 |
| P     | ARP_Spoofing            |     45 | raw_b0.01      |              0.4520 |                   0.0057 |                 56.9270 |
| P     | ARP_Spoofing            |     45 | raw_b0.05      |              0.6543 |                   0.0262 |                261.7578 |
| P     | ARP_Spoofing            |     45 | z_b0.01        |              0.3884 |                   0.0064 |                 63.8434 |
| P     | ARP_Spoofing            |     45 | z_b0.05        |              0.5676 |                   0.0258 |                258.0336 |
| P     | ARP_Spoofing            |     45 | pc_b0.01       |              0.4948 |                   0.0057 |                 57.4590 |
| P     | ARP_Spoofing            |     45 | pc_b0.05       |              0.7040 |                   0.0261 |                260.6938 |
| base  | ARP_Spoofing            |     46 | raw_b0.01      |              0.5480 |                   0.0077 |                 76.6120 |
| base  | ARP_Spoofing            |     46 | raw_b0.05      |              0.6844 |                   0.0262 |                262.2898 |
| base  | ARP_Spoofing            |     46 | z_b0.01        |              0.5561 |                   0.0063 |                 63.3113 |
| base  | ARP_Spoofing            |     46 | z_b0.05        |              0.7260 |                   0.0261 |                260.6938 |
| base  | ARP_Spoofing            |     46 | pc_b0.01       |              0.6000 |                   0.0061 |                 60.6512 |
| base  | ARP_Spoofing            |     46 | pc_b0.05       |              0.7387 |                   0.0254 |                254.3094 |
| F2    | ARP_Spoofing            |     46 | raw_b0.01      |              0.2497 |                   0.0026 |                 26.0694 |
| F2    | ARP_Spoofing            |     46 | raw_b0.05      |              0.4555 |                   0.0148 |                147.9038 |
| F2    | ARP_Spoofing            |     46 | z_b0.01        |              0.2116 |                   0.0026 |                 25.5373 |
| F2    | ARP_Spoofing            |     46 | z_b0.05        |              0.5075 |                   0.0147 |                147.3718 |
| F2    | ARP_Spoofing            |     46 | pc_b0.01       |              0.2775 |                   0.0026 |                 26.0694 |
| F2    | ARP_Spoofing            |     46 | pc_b0.05       |              0.4971 |                   0.0148 |                147.9038 |
| G     | ARP_Spoofing            |     46 | raw_b0.01      |              0.0220 |                   0.0013 |                 13.3007 |
| G     | ARP_Spoofing            |     46 | raw_b0.05      |              0.1422 |                   0.0432 |                432.0068 |
| G     | ARP_Spoofing            |     46 | z_b0.01        |              0.0358 |                   0.0013 |                 12.7687 |
| G     | ARP_Spoofing            |     46 | z_b0.05        |              0.1965 |                   0.0397 |                396.8930 |
| G     | ARP_Spoofing            |     46 | pc_b0.01       |              0.1214 |                   0.0014 |                 13.8327 |
| G     | ARP_Spoofing            |     46 | pc_b0.05       |              0.2486 |                   0.0387 |                387.3165 |
| N     | ARP_Spoofing            |     46 | raw_b0.01      |              0.4405 |                   0.0062 |                 61.7153 |
| N     | ARP_Spoofing            |     46 | raw_b0.05      |              0.5630 |                   0.0483 |                482.5495 |
| N     | ARP_Spoofing            |     46 | z_b0.01        |              0.5156 |                   0.0062 |                 61.7153 |
| N     | ARP_Spoofing            |     46 | z_b0.05        |              0.6543 |                   0.0483 |                482.5495 |
| N     | ARP_Spoofing            |     46 | pc_b0.01       |              0.4879 |                   0.0062 |                 62.2473 |
| N     | ARP_Spoofing            |     46 | pc_b0.05       |              0.6116 |                   0.0472 |                472.4409 |
| P     | ARP_Spoofing            |     46 | raw_b0.01      |              0.2266 |                   0.0023 |                 22.8772 |
| P     | ARP_Spoofing            |     46 | raw_b0.05      |              0.3480 |                   0.0163 |                163.3326 |
| P     | ARP_Spoofing            |     46 | z_b0.01        |              0.1549 |                   0.0027 |                 27.1334 |
| P     | ARP_Spoofing            |     46 | z_b0.05        |              0.3272 |                   0.0163 |                163.3326 |
| P     | ARP_Spoofing            |     46 | pc_b0.01       |              0.2925 |                   0.0022 |                 22.3452 |
| P     | ARP_Spoofing            |     46 | pc_b0.05       |              0.4069 |                   0.0161 |                161.2045 |
| base  | MQTT-DDoS-Publish_Flood |     42 | raw_b0.01      |              0.0021 |                   0.0027 |                 26.6014 |
| base  | MQTT-DDoS-Publish_Flood |     42 | raw_b0.05      |              0.0026 |                   0.0157 |                157.4803 |
| base  | MQTT-DDoS-Publish_Flood |     42 | z_b0.01        |              0.0290 |                   0.0032 |                 31.9217 |
| base  | MQTT-DDoS-Publish_Flood |     42 | z_b0.05        |              0.1031 |                   0.0162 |                161.7365 |
| base  | MQTT-DDoS-Publish_Flood |     42 | pc_b0.01       |              0.0021 |                   0.0009 |                  9.0445 |
| base  | MQTT-DDoS-Publish_Flood |     42 | pc_b0.05       |              0.0036 |                   0.0135 |                134.6031 |
| F2    | MQTT-DDoS-Publish_Flood |     42 | raw_b0.01      |              0.0079 |                   0.0045 |                 44.6904 |
| F2    | MQTT-DDoS-Publish_Flood |     42 | raw_b0.05      |              0.0088 |                   0.0180 |                180.3575 |
| F2    | MQTT-DDoS-Publish_Flood |     42 | z_b0.01        |              0.0926 |                   0.0045 |                 44.6904 |
| F2    | MQTT-DDoS-Publish_Flood |     42 | z_b0.05        |              0.1395 |                   0.0179 |                178.7614 |
| F2    | MQTT-DDoS-Publish_Flood |     42 | pc_b0.01       |              0.0088 |                   0.0024 |                 24.4733 |
| F2    | MQTT-DDoS-Publish_Flood |     42 | pc_b0.05       |              0.0117 |                   0.0143 |                142.5835 |
| G     | MQTT-DDoS-Publish_Flood |     42 | raw_b0.01      |              0.0000 |                   0.0020 |                 20.2171 |
| G     | MQTT-DDoS-Publish_Flood |     42 | raw_b0.05      |              0.0000 |                   0.0133 |                133.0070 |
| G     | MQTT-DDoS-Publish_Flood |     42 | z_b0.01        |              0.1362 |                   0.0023 |                 23.4092 |
| G     | MQTT-DDoS-Publish_Flood |     42 | z_b0.05        |              0.2199 |                   0.0134 |                133.5391 |
| G     | MQTT-DDoS-Publish_Flood |     42 | pc_b0.01       |              0.0000 |                   0.0008 |                  7.9804 |
| G     | MQTT-DDoS-Publish_Flood |     42 | pc_b0.05       |              0.0000 |                   0.0099 |                 99.4893 |
| N     | MQTT-DDoS-Publish_Flood |     42 | raw_b0.01      |              0.0005 |                   0.0020 |                 19.6850 |
| N     | MQTT-DDoS-Publish_Flood |     42 | raw_b0.05      |              0.0005 |                   0.0098 |                 97.8932 |
| N     | MQTT-DDoS-Publish_Flood |     42 | z_b0.01        |              0.0098 |                   0.0022 |                 22.3452 |
| N     | MQTT-DDoS-Publish_Flood |     42 | z_b0.05        |              0.0762 |                   0.0101 |                101.0853 |
| N     | MQTT-DDoS-Publish_Flood |     42 | pc_b0.01       |              0.0005 |                   0.0012 |                 11.7046 |
| N     | MQTT-DDoS-Publish_Flood |     42 | pc_b0.05       |              0.0007 |                   0.0084 |                 84.0604 |
| P     | MQTT-DDoS-Publish_Flood |     42 | raw_b0.01      |              0.0000 |                   0.0018 |                 18.0890 |
| P     | MQTT-DDoS-Publish_Flood |     42 | raw_b0.05      |              0.0000 |                   0.0165 |                164.9287 |
| P     | MQTT-DDoS-Publish_Flood |     42 | z_b0.01        |              0.0745 |                   0.0016 |                 15.9608 |
| P     | MQTT-DDoS-Publish_Flood |     42 | z_b0.05        |              0.1493 |                   0.0173 |                172.9091 |
| P     | MQTT-DDoS-Publish_Flood |     42 | pc_b0.01       |              0.0000 |                   0.0011 |                 11.1726 |
| P     | MQTT-DDoS-Publish_Flood |     42 | pc_b0.05       |              0.0000 |                   0.0096 |                 96.2971 |
| base  | MQTT-DDoS-Publish_Flood |     43 | raw_b0.01      |              0.0007 |                   0.0033 |                 32.9857 |
| base  | MQTT-DDoS-Publish_Flood |     43 | raw_b0.05      |              0.0007 |                   0.0138 |                137.7953 |
| base  | MQTT-DDoS-Publish_Flood |     43 | z_b0.01        |              0.1212 |                   0.0032 |                 32.4537 |
| base  | MQTT-DDoS-Publish_Flood |     43 | z_b0.05        |              0.1550 |                   0.0145 |                145.2437 |
| base  | MQTT-DDoS-Publish_Flood |     43 | pc_b0.01       |              0.0007 |                   0.0020 |                 19.6850 |
| base  | MQTT-DDoS-Publish_Flood |     43 | pc_b0.05       |              0.0007 |                   0.0125 |                125.0266 |
| F2    | MQTT-DDoS-Publish_Flood |     43 | raw_b0.01      |              0.0002 |                   0.0015 |                 15.4288 |
| F2    | MQTT-DDoS-Publish_Flood |     43 | raw_b0.05      |              0.0002 |                   0.0109 |                108.5337 |
| F2    | MQTT-DDoS-Publish_Flood |     43 | z_b0.01        |              0.0571 |                   0.0016 |                 15.9608 |
| F2    | MQTT-DDoS-Publish_Flood |     43 | z_b0.05        |              0.1145 |                   0.0107 |                107.4697 |
| F2    | MQTT-DDoS-Publish_Flood |     43 | pc_b0.01       |              0.0002 |                   0.0012 |                 12.2366 |
| F2    | MQTT-DDoS-Publish_Flood |     43 | pc_b0.05       |              0.0002 |                   0.0085 |                 84.5925 |
| G     | MQTT-DDoS-Publish_Flood |     43 | raw_b0.01      |              0.0000 |                   0.0012 |                 11.7046 |
| G     | MQTT-DDoS-Publish_Flood |     43 | raw_b0.05      |              0.0000 |                   0.0060 |                 60.1192 |
| G     | MQTT-DDoS-Publish_Flood |     43 | z_b0.01        |              0.0279 |                   0.0011 |                 11.1726 |
| G     | MQTT-DDoS-Publish_Flood |     43 | z_b0.05        |              0.0664 |                   0.0051 |                 50.5427 |
| G     | MQTT-DDoS-Publish_Flood |     43 | pc_b0.01       |              0.0000 |                   0.0012 |                 11.7046 |
| G     | MQTT-DDoS-Publish_Flood |     43 | pc_b0.05       |              0.0000 |                   0.0065 |                 65.4395 |
| N     | MQTT-DDoS-Publish_Flood |     43 | raw_b0.01      |              0.0002 |                   0.0017 |                 17.0249 |
| N     | MQTT-DDoS-Publish_Flood |     43 | raw_b0.05      |              0.0002 |                   0.0098 |                 98.4252 |
| N     | MQTT-DDoS-Publish_Flood |     43 | z_b0.01        |              0.0002 |                   0.0017 |                 17.0249 |
| N     | MQTT-DDoS-Publish_Flood |     43 | z_b0.05        |              0.0024 |                   0.0110 |                110.1298 |
| N     | MQTT-DDoS-Publish_Flood |     43 | pc_b0.01       |              0.0002 |                   0.0011 |                 11.1726 |
| N     | MQTT-DDoS-Publish_Flood |     43 | pc_b0.05       |              0.0002 |                   0.0085 |                 85.1245 |
| P     | MQTT-DDoS-Publish_Flood |     43 | raw_b0.01      |              0.0000 |                   0.0011 |                 11.1726 |
| P     | MQTT-DDoS-Publish_Flood |     43 | raw_b0.05      |              0.0000 |                   0.0079 |                 78.7402 |
| P     | MQTT-DDoS-Publish_Flood |     43 | z_b0.01        |              0.0190 |                   0.0007 |                  6.9164 |
| P     | MQTT-DDoS-Publish_Flood |     43 | z_b0.05        |              0.0681 |                   0.0079 |                 79.2722 |
| P     | MQTT-DDoS-Publish_Flood |     43 | pc_b0.01       |              0.0000 |                   0.0007 |                  6.9164 |
| P     | MQTT-DDoS-Publish_Flood |     43 | pc_b0.05       |              0.0000 |                   0.0073 |                 72.8878 |
| base  | MQTT-DDoS-Publish_Flood |     44 | raw_b0.01      |              0.0005 |                   0.0049 |                 49.4786 |
| base  | MQTT-DDoS-Publish_Flood |     44 | raw_b0.05      |              0.0005 |                   0.0187 |                186.7419 |
| base  | MQTT-DDoS-Publish_Flood |     44 | z_b0.01        |              0.0038 |                   0.0053 |                 53.2028 |
| base  | MQTT-DDoS-Publish_Flood |     44 | z_b0.05        |              0.0536 |                   0.0173 |                173.4412 |
| base  | MQTT-DDoS-Publish_Flood |     44 | pc_b0.01       |              0.0005 |                   0.0030 |                 30.3256 |
| base  | MQTT-DDoS-Publish_Flood |     44 | pc_b0.05       |              0.0005 |                   0.0148 |                147.9038 |
| F2    | MQTT-DDoS-Publish_Flood |     44 | raw_b0.01      |              0.0064 |                   0.0043 |                 43.0943 |
| F2    | MQTT-DDoS-Publish_Flood |     44 | raw_b0.05      |              0.0067 |                   0.0256 |                256.4375 |
| F2    | MQTT-DDoS-Publish_Flood |     44 | z_b0.01        |              0.0990 |                   0.0045 |                 44.6904 |
| F2    | MQTT-DDoS-Publish_Flood |     44 | z_b0.05        |              0.1485 |                   0.0231 |                231.4322 |
| F2    | MQTT-DDoS-Publish_Flood |     44 | pc_b0.01       |              0.0071 |                   0.0043 |                 43.0943 |
| F2    | MQTT-DDoS-Publish_Flood |     44 | pc_b0.05       |              0.0071 |                   0.0230 |                229.8361 |
| G     | MQTT-DDoS-Publish_Flood |     44 | raw_b0.01      |              0.0000 |                   0.0013 |                 12.7687 |
| G     | MQTT-DDoS-Publish_Flood |     44 | raw_b0.05      |              0.0000 |                   0.0206 |                206.4269 |
| G     | MQTT-DDoS-Publish_Flood |     44 | z_b0.01        |              0.1607 |                   0.0014 |                 13.8327 |
| G     | MQTT-DDoS-Publish_Flood |     44 | z_b0.05        |              0.2311 |                   0.0207 |                206.9589 |
| G     | MQTT-DDoS-Publish_Flood |     44 | pc_b0.01       |              0.0000 |                   0.0014 |                 13.8327 |
| G     | MQTT-DDoS-Publish_Flood |     44 | pc_b0.05       |              0.0000 |                   0.0184 |                184.0817 |
| N     | MQTT-DDoS-Publish_Flood |     44 | raw_b0.01      |              0.0000 |                   0.0025 |                 25.0053 |
| N     | MQTT-DDoS-Publish_Flood |     44 | raw_b0.05      |              0.0000 |                   0.0162 |                161.7365 |
| N     | MQTT-DDoS-Publish_Flood |     44 | z_b0.01        |              0.0010 |                   0.0023 |                 22.8772 |
| N     | MQTT-DDoS-Publish_Flood |     44 | z_b0.05        |              0.1062 |                   0.0160 |                160.1405 |
| N     | MQTT-DDoS-Publish_Flood |     44 | pc_b0.01       |              0.0000 |                   0.0022 |                 22.3452 |
| N     | MQTT-DDoS-Publish_Flood |     44 | pc_b0.05       |              0.0000 |                   0.0107 |                106.9376 |
| P     | MQTT-DDoS-Publish_Flood |     44 | raw_b0.01      |              0.0000 |                   0.0022 |                 21.8132 |
| P     | MQTT-DDoS-Publish_Flood |     44 | raw_b0.05      |              0.0000 |                   0.0190 |                190.4661 |
| P     | MQTT-DDoS-Publish_Flood |     44 | z_b0.01        |              0.1312 |                   0.0022 |                 21.8132 |
| P     | MQTT-DDoS-Publish_Flood |     44 | z_b0.05        |              0.1995 |                   0.0190 |                190.4661 |
| P     | MQTT-DDoS-Publish_Flood |     44 | pc_b0.01       |              0.0000 |                   0.0016 |                 15.9608 |
| P     | MQTT-DDoS-Publish_Flood |     44 | pc_b0.05       |              0.0000 |                   0.0168 |                167.5888 |
| base  | MQTT-DDoS-Publish_Flood |     45 | raw_b0.01      |              0.0119 |                   0.0024 |                 24.4733 |
| base  | MQTT-DDoS-Publish_Flood |     45 | raw_b0.05      |              0.0188 |                   0.0138 |                138.3273 |
| base  | MQTT-DDoS-Publish_Flood |     45 | z_b0.01        |              0.0333 |                   0.0026 |                 25.5373 |
| base  | MQTT-DDoS-Publish_Flood |     45 | z_b0.05        |              0.1071 |                   0.0176 |                176.1013 |
| base  | MQTT-DDoS-Publish_Flood |     45 | pc_b0.01       |              0.0010 |                   0.0011 |                 10.6406 |
| base  | MQTT-DDoS-Publish_Flood |     45 | pc_b0.05       |              0.0079 |                   0.0100 |                100.0213 |
| F2    | MQTT-DDoS-Publish_Flood |     45 | raw_b0.01      |              0.0029 |                   0.0020 |                 20.2171 |
| F2    | MQTT-DDoS-Publish_Flood |     45 | raw_b0.05      |              0.0045 |                   0.0114 |                113.8540 |
| F2    | MQTT-DDoS-Publish_Flood |     45 | z_b0.01        |              0.0852 |                   0.0018 |                 18.0890 |
| F2    | MQTT-DDoS-Publish_Flood |     45 | z_b0.05        |              0.1509 |                   0.0115 |                115.4501 |
| F2    | MQTT-DDoS-Publish_Flood |     45 | pc_b0.01       |              0.0010 |                   0.0020 |                 20.2171 |
| F2    | MQTT-DDoS-Publish_Flood |     45 | pc_b0.05       |              0.0040 |                   0.0103 |                103.2134 |
| G     | MQTT-DDoS-Publish_Flood |     45 | raw_b0.01      |              0.0000 |                   0.0018 |                 18.0890 |
| G     | MQTT-DDoS-Publish_Flood |     45 | raw_b0.05      |              0.0000 |                   0.0076 |                 75.5480 |
| G     | MQTT-DDoS-Publish_Flood |     45 | z_b0.01        |              0.0307 |                   0.0018 |                 17.5569 |
| G     | MQTT-DDoS-Publish_Flood |     45 | z_b0.05        |              0.0359 |                   0.0073 |                 73.4199 |
| G     | MQTT-DDoS-Publish_Flood |     45 | pc_b0.01       |              0.0000 |                   0.0022 |                 22.3452 |
| G     | MQTT-DDoS-Publish_Flood |     45 | pc_b0.05       |              0.0000 |                   0.0079 |                 78.7402 |
| N     | MQTT-DDoS-Publish_Flood |     45 | raw_b0.01      |              0.0081 |                   0.0015 |                 15.4288 |
| N     | MQTT-DDoS-Publish_Flood |     45 | raw_b0.05      |              0.0121 |                   0.0109 |                109.0658 |
| N     | MQTT-DDoS-Publish_Flood |     45 | z_b0.01        |              0.0617 |                   0.0020 |                 19.6850 |
| N     | MQTT-DDoS-Publish_Flood |     45 | z_b0.05        |              0.1521 |                   0.0133 |                133.0070 |
| N     | MQTT-DDoS-Publish_Flood |     45 | pc_b0.01       |              0.0021 |                   0.0015 |                 15.4288 |
| N     | MQTT-DDoS-Publish_Flood |     45 | pc_b0.05       |              0.0083 |                   0.0099 |                 98.9572 |
| P     | MQTT-DDoS-Publish_Flood |     45 | raw_b0.01      |              0.0000 |                   0.0022 |                 21.8132 |
| P     | MQTT-DDoS-Publish_Flood |     45 | raw_b0.05      |              0.0000 |                   0.0177 |                177.1654 |
| P     | MQTT-DDoS-Publish_Flood |     45 | z_b0.01        |              0.0231 |                   0.0022 |                 22.3452 |
| P     | MQTT-DDoS-Publish_Flood |     45 | z_b0.05        |              0.0876 |                   0.0199 |                198.9785 |
| P     | MQTT-DDoS-Publish_Flood |     45 | pc_b0.01       |              0.0000 |                   0.0030 |                 29.7936 |
| P     | MQTT-DDoS-Publish_Flood |     45 | pc_b0.05       |              0.0000 |                   0.0148 |                148.4358 |
| base  | MQTT-DDoS-Publish_Flood |     46 | raw_b0.01      |              0.0031 |                   0.0057 |                 57.4590 |
| base  | MQTT-DDoS-Publish_Flood |     46 | raw_b0.05      |              0.0040 |                   0.0210 |                209.6191 |
| base  | MQTT-DDoS-Publish_Flood |     46 | z_b0.01        |              0.0045 |                   0.0057 |                 56.9270 |
| base  | MQTT-DDoS-Publish_Flood |     46 | z_b0.05        |              0.0086 |                   0.0205 |                204.8308 |
| base  | MQTT-DDoS-Publish_Flood |     46 | pc_b0.01       |              0.0040 |                   0.0045 |                 44.6904 |
| base  | MQTT-DDoS-Publish_Flood |     46 | pc_b0.05       |              0.0040 |                   0.0143 |                142.5835 |
| F2    | MQTT-DDoS-Publish_Flood |     46 | raw_b0.01      |              0.0119 |                   0.0045 |                 44.6904 |
| F2    | MQTT-DDoS-Publish_Flood |     46 | raw_b0.05      |              0.0131 |                   0.0209 |                208.5550 |
| F2    | MQTT-DDoS-Publish_Flood |     46 | z_b0.01        |              0.0474 |                   0.0053 |                 53.2028 |
| F2    | MQTT-DDoS-Publish_Flood |     46 | z_b0.05        |              0.0776 |                   0.0192 |                192.0621 |
| F2    | MQTT-DDoS-Publish_Flood |     46 | pc_b0.01       |              0.0136 |                   0.0036 |                 35.6459 |
| F2    | MQTT-DDoS-Publish_Flood |     46 | pc_b0.05       |              0.0150 |                   0.0123 |                122.8985 |
| G     | MQTT-DDoS-Publish_Flood |     46 | raw_b0.01      |              0.0005 |                   0.0017 |                 17.0249 |
| G     | MQTT-DDoS-Publish_Flood |     46 | raw_b0.05      |              0.0005 |                   0.0192 |                191.5301 |
| G     | MQTT-DDoS-Publish_Flood |     46 | z_b0.01        |              0.1383 |                   0.0070 |                 70.2277 |
| G     | MQTT-DDoS-Publish_Flood |     46 | z_b0.05        |              0.2311 |                   0.0205 |                205.3628 |
| G     | MQTT-DDoS-Publish_Flood |     46 | pc_b0.01       |              0.0005 |                   0.0012 |                 11.7046 |
| G     | MQTT-DDoS-Publish_Flood |     46 | pc_b0.05       |              0.0005 |                   0.0144 |                143.6476 |
| N     | MQTT-DDoS-Publish_Flood |     46 | raw_b0.01      |              0.0048 |                   0.0033 |                 32.9857 |
| N     | MQTT-DDoS-Publish_Flood |     46 | raw_b0.05      |              0.0055 |                   0.0147 |                147.3718 |
| N     | MQTT-DDoS-Publish_Flood |     46 | z_b0.01        |              0.0050 |                   0.0034 |                 34.0498 |
| N     | MQTT-DDoS-Publish_Flood |     46 | z_b0.05        |              0.0212 |                   0.0151 |                151.0960 |
| N     | MQTT-DDoS-Publish_Flood |     46 | pc_b0.01       |              0.0052 |                   0.0021 |                 21.2811 |
| N     | MQTT-DDoS-Publish_Flood |     46 | pc_b0.05       |              0.0057 |                   0.0109 |                109.0658 |
| P     | MQTT-DDoS-Publish_Flood |     46 | raw_b0.01      |              0.0007 |                   0.0013 |                 13.3007 |
| P     | MQTT-DDoS-Publish_Flood |     46 | raw_b0.05      |              0.0012 |                   0.0070 |                 70.2277 |
| P     | MQTT-DDoS-Publish_Flood |     46 | z_b0.01        |              0.0017 |                   0.0012 |                 12.2366 |
| P     | MQTT-DDoS-Publish_Flood |     46 | z_b0.05        |              0.0188 |                   0.0098 |                 98.4252 |
| P     | MQTT-DDoS-Publish_Flood |     46 | pc_b0.01       |              0.0007 |                   0.0011 |                 11.1726 |
| P     | MQTT-DDoS-Publish_Flood |     46 | pc_b0.05       |              0.0012 |                   0.0060 |                 59.5871 |
| base  | MQTT-Malformed_Data     |     42 | raw_b0.01      |              0.2506 |                   0.0034 |                 34.0498 |
| base  | MQTT-Malformed_Data     |     42 | raw_b0.05      |              0.5219 |                   0.0190 |                189.9340 |
| base  | MQTT-Malformed_Data     |     42 | z_b0.01        |              0.0843 |                   0.0036 |                 35.6459 |
| base  | MQTT-Malformed_Data     |     42 | z_b0.05        |              0.3233 |                   0.0188 |                187.8059 |
| base  | MQTT-Malformed_Data     |     42 | pc_b0.01       |              0.4781 |                   0.0039 |                 39.3701 |
| base  | MQTT-Malformed_Data     |     42 | pc_b0.05       |              0.7102 |                   0.0135 |                134.6031 |
| F2    | MQTT-Malformed_Data     |     42 | raw_b0.01      |              0.1732 |                   0.0021 |                 20.7491 |
| F2    | MQTT-Malformed_Data     |     42 | raw_b0.05      |              0.3522 |                   0.0111 |                111.1939 |
| F2    | MQTT-Malformed_Data     |     42 | z_b0.01        |              0.0751 |                   0.0026 |                 26.0694 |
| F2    | MQTT-Malformed_Data     |     42 | z_b0.05        |              0.2471 |                   0.0117 |                117.0462 |
| F2    | MQTT-Malformed_Data     |     42 | pc_b0.01       |              0.2229 |                   0.0019 |                 18.6210 |
| F2    | MQTT-Malformed_Data     |     42 | pc_b0.05       |              0.5647 |                   0.0105 |                105.3416 |
| G     | MQTT-Malformed_Data     |     42 | raw_b0.01      |              0.5866 |                   0.0040 |                 40.4341 |
| G     | MQTT-Malformed_Data     |     42 | raw_b0.05      |              0.7286 |                   0.0190 |                189.9340 |
| G     | MQTT-Malformed_Data     |     42 | z_b0.01        |              0.3487 |                   0.0050 |                 50.0106 |
| G     | MQTT-Malformed_Data     |     42 | z_b0.05        |              0.6201 |                   0.0197 |                196.8504 |
| G     | MQTT-Malformed_Data     |     42 | pc_b0.01       |              0.5312 |                   0.0028 |                 28.1975 |
| G     | MQTT-Malformed_Data     |     42 | pc_b0.05       |              0.7494 |                   0.0154 |                153.7561 |
| N     | MQTT-Malformed_Data     |     42 | raw_b0.01      |              0.2945 |                   0.0034 |                 34.0498 |
| N     | MQTT-Malformed_Data     |     42 | raw_b0.05      |              0.5058 |                   0.0171 |                170.7810 |
| N     | MQTT-Malformed_Data     |     42 | z_b0.01        |              0.0924 |                   0.0031 |                 31.3897 |
| N     | MQTT-Malformed_Data     |     42 | z_b0.05        |              0.3730 |                   0.0181 |                181.4216 |
| N     | MQTT-Malformed_Data     |     42 | pc_b0.01       |              0.4330 |                   0.0032 |                 32.4537 |
| N     | MQTT-Malformed_Data     |     42 | pc_b0.05       |              0.6732 |                   0.0145 |                144.7116 |
| P     | MQTT-Malformed_Data     |     42 | raw_b0.01      |              0.4238 |                   0.0023 |                 23.4092 |
| P     | MQTT-Malformed_Data     |     42 | raw_b0.05      |              0.6986 |                   0.0097 |                 97.3611 |
| P     | MQTT-Malformed_Data     |     42 | z_b0.01        |              0.1894 |                   0.0021 |                 20.7491 |
| P     | MQTT-Malformed_Data     |     42 | z_b0.05        |              0.4988 |                   0.0109 |                109.0658 |
| P     | MQTT-Malformed_Data     |     42 | pc_b0.01       |              0.4099 |                   0.0017 |                 17.0249 |
| P     | MQTT-Malformed_Data     |     42 | pc_b0.05       |              0.7125 |                   0.0087 |                 87.2526 |
| base  | MQTT-Malformed_Data     |     43 | raw_b0.01      |              0.2552 |                   0.0032 |                 32.4537 |
| base  | MQTT-Malformed_Data     |     43 | raw_b0.05      |              0.5208 |                   0.0139 |                139.3914 |
| base  | MQTT-Malformed_Data     |     43 | z_b0.01        |              0.1721 |                   0.0025 |                 25.0053 |
| base  | MQTT-Malformed_Data     |     43 | z_b0.05        |              0.4111 |                   0.0167 |                166.5248 |
| base  | MQTT-Malformed_Data     |     43 | pc_b0.01       |              0.2875 |                   0.0023 |                 22.8772 |
| base  | MQTT-Malformed_Data     |     43 | pc_b0.05       |              0.6270 |                   0.0128 |                128.2188 |
| F2    | MQTT-Malformed_Data     |     43 | raw_b0.01      |              0.2344 |                   0.0038 |                 37.7740 |
| F2    | MQTT-Malformed_Data     |     43 | raw_b0.05      |              0.4503 |                   0.0198 |                197.9144 |
| F2    | MQTT-Malformed_Data     |     43 | z_b0.01        |              0.1686 |                   0.0039 |                 38.8381 |
| F2    | MQTT-Malformed_Data     |     43 | z_b0.05        |              0.4053 |                   0.0205 |                205.3628 |
| F2    | MQTT-Malformed_Data     |     43 | pc_b0.01       |              0.2171 |                   0.0020 |                 20.2171 |
| F2    | MQTT-Malformed_Data     |     43 | pc_b0.05       |              0.5577 |                   0.0165 |                165.4607 |
| G     | MQTT-Malformed_Data     |     43 | raw_b0.01      |              0.3741 |                   0.0018 |                 18.0890 |
| G     | MQTT-Malformed_Data     |     43 | raw_b0.05      |              0.5323 |                   0.0086 |                 85.6565 |
| G     | MQTT-Malformed_Data     |     43 | z_b0.01        |              0.3349 |                   0.0022 |                 22.3452 |
| G     | MQTT-Malformed_Data     |     43 | z_b0.05        |              0.5012 |                   0.0085 |                 84.5925 |
| G     | MQTT-Malformed_Data     |     43 | pc_b0.01       |              0.3303 |                   0.0015 |                 14.8968 |
| G     | MQTT-Malformed_Data     |     43 | pc_b0.05       |              0.5762 |                   0.0072 |                 71.8238 |
| N     | MQTT-Malformed_Data     |     43 | raw_b0.01      |              0.2540 |                   0.0022 |                 22.3452 |
| N     | MQTT-Malformed_Data     |     43 | raw_b0.05      |              0.4607 |                   0.0187 |                187.2739 |
| N     | MQTT-Malformed_Data     |     43 | z_b0.01        |              0.1928 |                   0.0032 |                 32.4537 |
| N     | MQTT-Malformed_Data     |     43 | z_b0.05        |              0.3972 |                   0.0193 |                193.1262 |
| N     | MQTT-Malformed_Data     |     43 | pc_b0.01       |              0.2644 |                   0.0017 |                 17.0249 |
| N     | MQTT-Malformed_Data     |     43 | pc_b0.05       |              0.5404 |                   0.0161 |                161.2045 |
| P     | MQTT-Malformed_Data     |     43 | raw_b0.01      |              0.1074 |                   0.0009 |                  9.0445 |
| P     | MQTT-Malformed_Data     |     43 | raw_b0.05      |              0.4376 |                   0.0081 |                 80.8683 |
| P     | MQTT-Malformed_Data     |     43 | z_b0.01        |              0.0647 |                   0.0012 |                 11.7046 |
| P     | MQTT-Malformed_Data     |     43 | z_b0.05        |              0.3383 |                   0.0089 |                 89.3807 |
| P     | MQTT-Malformed_Data     |     43 | pc_b0.01       |              0.1547 |                   0.0010 |                  9.5765 |
| P     | MQTT-Malformed_Data     |     43 | pc_b0.05       |              0.5185 |                   0.0074 |                 74.4839 |
| base  | MQTT-Malformed_Data     |     44 | raw_b0.01      |              0.0947 |                   0.0038 |                 38.3060 |
| base  | MQTT-Malformed_Data     |     44 | raw_b0.05      |              0.3199 |                   0.0173 |                173.4412 |
| base  | MQTT-Malformed_Data     |     44 | z_b0.01        |              0.1028 |                   0.0038 |                 37.7740 |
| base  | MQTT-Malformed_Data     |     44 | z_b0.05        |              0.2633 |                   0.0170 |                170.2490 |
| base  | MQTT-Malformed_Data     |     44 | pc_b0.01       |              0.1836 |                   0.0046 |                 45.7544 |
| base  | MQTT-Malformed_Data     |     44 | pc_b0.05       |              0.4053 |                   0.0132 |                132.4750 |
| F2    | MQTT-Malformed_Data     |     44 | raw_b0.01      |              0.0808 |                   0.0029 |                 28.7295 |
| F2    | MQTT-Malformed_Data     |     44 | raw_b0.05      |              0.1836 |                   0.0091 |                 90.9768 |
| F2    | MQTT-Malformed_Data     |     44 | z_b0.01        |              0.1189 |                   0.0026 |                 25.5373 |
| F2    | MQTT-Malformed_Data     |     44 | z_b0.05        |              0.2552 |                   0.0093 |                 92.5729 |
| F2    | MQTT-Malformed_Data     |     44 | pc_b0.01       |              0.0693 |                   0.0022 |                 22.3452 |
| F2    | MQTT-Malformed_Data     |     44 | pc_b0.05       |              0.2633 |                   0.0071 |                 71.2918 |
| G     | MQTT-Malformed_Data     |     44 | raw_b0.01      |              0.3776 |                   0.0023 |                 23.4092 |
| G     | MQTT-Malformed_Data     |     44 | raw_b0.05      |              0.5704 |                   0.0078 |                 77.6761 |
| G     | MQTT-Malformed_Data     |     44 | z_b0.01        |              0.1963 |                   0.0031 |                 30.8576 |
| G     | MQTT-Malformed_Data     |     44 | z_b0.05        |              0.3557 |                   0.0081 |                 80.8683 |
| G     | MQTT-Malformed_Data     |     44 | pc_b0.01       |              0.4885 |                   0.0016 |                 16.4929 |
| G     | MQTT-Malformed_Data     |     44 | pc_b0.05       |              0.6016 |                   0.0066 |                 65.9715 |
| N     | MQTT-Malformed_Data     |     44 | raw_b0.01      |              0.2090 |                   0.0039 |                 38.8381 |
| N     | MQTT-Malformed_Data     |     44 | raw_b0.05      |              0.3730 |                   0.0153 |                152.6921 |
| N     | MQTT-Malformed_Data     |     44 | z_b0.01        |              0.1443 |                   0.0036 |                 35.6459 |
| N     | MQTT-Malformed_Data     |     44 | z_b0.05        |              0.3060 |                   0.0153 |                152.6921 |
| N     | MQTT-Malformed_Data     |     44 | pc_b0.01       |              0.2737 |                   0.0034 |                 34.0498 |
| N     | MQTT-Malformed_Data     |     44 | pc_b0.05       |              0.4365 |                   0.0122 |                122.3665 |
| P     | MQTT-Malformed_Data     |     44 | raw_b0.01      |              0.2552 |                   0.0020 |                 20.2171 |
| P     | MQTT-Malformed_Data     |     44 | raw_b0.05      |              0.4977 |                   0.0079 |                 79.2722 |
| P     | MQTT-Malformed_Data     |     44 | z_b0.01        |              0.2413 |                   0.0023 |                 22.8772 |
| P     | MQTT-Malformed_Data     |     44 | z_b0.05        |              0.4307 |                   0.0092 |                 92.0409 |
| P     | MQTT-Malformed_Data     |     44 | pc_b0.01       |              0.2379 |                   0.0014 |                 14.3648 |
| P     | MQTT-Malformed_Data     |     44 | pc_b0.05       |              0.6282 |                   0.0071 |                 71.2918 |
| base  | MQTT-Malformed_Data     |     45 | raw_b0.01      |              0.0924 |                   0.0019 |                 19.1530 |
| base  | MQTT-Malformed_Data     |     45 | raw_b0.05      |              0.2021 |                   0.0080 |                 80.3362 |
| base  | MQTT-Malformed_Data     |     45 | z_b0.01        |              0.0266 |                   0.0014 |                 13.8327 |
| base  | MQTT-Malformed_Data     |     45 | z_b0.05        |              0.1513 |                   0.0080 |                 80.3362 |
| base  | MQTT-Malformed_Data     |     45 | pc_b0.01       |              0.1582 |                   0.0029 |                 29.2615 |
| base  | MQTT-Malformed_Data     |     45 | pc_b0.05       |              0.3557 |                   0.0098 |                 97.8932 |
| F2    | MQTT-Malformed_Data     |     45 | raw_b0.01      |              0.1582 |                   0.0011 |                 11.1726 |
| F2    | MQTT-Malformed_Data     |     45 | raw_b0.05      |              0.2529 |                   0.0061 |                 60.6512 |
| F2    | MQTT-Malformed_Data     |     45 | z_b0.01        |              0.0716 |                   0.0010 |                 10.1085 |
| F2    | MQTT-Malformed_Data     |     45 | z_b0.05        |              0.1963 |                   0.0061 |                 61.1832 |
| F2    | MQTT-Malformed_Data     |     45 | pc_b0.01       |              0.2552 |                   0.0019 |                 18.6210 |
| F2    | MQTT-Malformed_Data     |     45 | pc_b0.05       |              0.3626 |                   0.0065 |                 65.4395 |
| G     | MQTT-Malformed_Data     |     45 | raw_b0.01      |              0.2067 |                   0.0019 |                 19.1530 |
| G     | MQTT-Malformed_Data     |     45 | raw_b0.05      |              0.3025 |                   0.0100 |                100.0213 |
| G     | MQTT-Malformed_Data     |     45 | z_b0.01        |              0.0751 |                   0.0019 |                 19.1530 |
| G     | MQTT-Malformed_Data     |     45 | z_b0.05        |              0.1490 |                   0.0102 |                102.1494 |
| G     | MQTT-Malformed_Data     |     45 | pc_b0.01       |              0.4192 |                   0.0023 |                 23.4092 |
| G     | MQTT-Malformed_Data     |     45 | pc_b0.05       |              0.5196 |                   0.0104 |                103.7455 |
| N     | MQTT-Malformed_Data     |     45 | raw_b0.01      |              0.2379 |                   0.0013 |                 12.7687 |
| N     | MQTT-Malformed_Data     |     45 | raw_b0.05      |              0.3961 |                   0.0090 |                 89.9127 |
| N     | MQTT-Malformed_Data     |     45 | z_b0.01        |              0.1005 |                   0.0012 |                 12.2366 |
| N     | MQTT-Malformed_Data     |     45 | z_b0.05        |              0.3326 |                   0.0090 |                 89.9127 |
| N     | MQTT-Malformed_Data     |     45 | pc_b0.01       |              0.3268 |                   0.0017 |                 17.0249 |
| N     | MQTT-Malformed_Data     |     45 | pc_b0.05       |              0.4919 |                   0.0085 |                 84.5925 |
| P     | MQTT-Malformed_Data     |     45 | raw_b0.01      |              0.3245 |                   0.0036 |                 36.1779 |
| P     | MQTT-Malformed_Data     |     45 | raw_b0.05      |              0.6882 |                   0.0105 |                105.3416 |
| P     | MQTT-Malformed_Data     |     45 | z_b0.01        |              0.1189 |                   0.0032 |                 32.4537 |
| P     | MQTT-Malformed_Data     |     45 | z_b0.05        |              0.4319 |                   0.0132 |                132.4750 |
| P     | MQTT-Malformed_Data     |     45 | pc_b0.01       |              0.3695 |                   0.0029 |                 28.7295 |
| P     | MQTT-Malformed_Data     |     45 | pc_b0.05       |              0.6882 |                   0.0105 |                105.3416 |
| base  | MQTT-Malformed_Data     |     46 | raw_b0.01      |              0.1420 |                   0.0043 |                 42.5622 |
| base  | MQTT-Malformed_Data     |     46 | raw_b0.05      |              0.3141 |                   0.0175 |                174.5052 |
| base  | MQTT-Malformed_Data     |     46 | z_b0.01        |              0.0566 |                   0.0043 |                 42.5622 |
| base  | MQTT-Malformed_Data     |     46 | z_b0.05        |              0.1975 |                   0.0184 |                184.0817 |
| base  | MQTT-Malformed_Data     |     46 | pc_b0.01       |              0.2229 |                   0.0030 |                 30.3256 |
| base  | MQTT-Malformed_Data     |     46 | pc_b0.05       |              0.4781 |                   0.0132 |                131.9430 |
| F2    | MQTT-Malformed_Data     |     46 | raw_b0.01      |              0.2529 |                   0.0028 |                 28.1975 |
| F2    | MQTT-Malformed_Data     |     46 | raw_b0.05      |              0.4734 |                   0.0107 |                107.4697 |
| F2    | MQTT-Malformed_Data     |     46 | z_b0.01        |              0.1270 |                   0.0021 |                 21.2811 |
| F2    | MQTT-Malformed_Data     |     46 | z_b0.05        |              0.3811 |                   0.0138 |                137.7953 |
| F2    | MQTT-Malformed_Data     |     46 | pc_b0.01       |              0.2263 |                   0.0013 |                 13.3007 |
| F2    | MQTT-Malformed_Data     |     46 | pc_b0.05       |              0.5058 |                   0.0068 |                 68.0996 |
| G     | MQTT-Malformed_Data     |     46 | raw_b0.01      |              0.2252 |                   0.0016 |                 16.4929 |
| G     | MQTT-Malformed_Data     |     46 | raw_b0.05      |              0.3152 |                   0.0104 |                104.2775 |
| G     | MQTT-Malformed_Data     |     46 | z_b0.01        |              0.2564 |                   0.0027 |                 26.6014 |
| G     | MQTT-Malformed_Data     |     46 | z_b0.05        |              0.3984 |                   0.0156 |                155.8842 |
| G     | MQTT-Malformed_Data     |     46 | pc_b0.01       |              0.1420 |                   0.0007 |                  6.9164 |
| G     | MQTT-Malformed_Data     |     46 | pc_b0.05       |              0.3938 |                   0.0069 |                 68.6316 |
| N     | MQTT-Malformed_Data     |     46 | raw_b0.01      |              0.1836 |                   0.0032 |                 31.9217 |
| N     | MQTT-Malformed_Data     |     46 | raw_b0.05      |              0.4099 |                   0.0175 |                174.5052 |
| N     | MQTT-Malformed_Data     |     46 | z_b0.01        |              0.0831 |                   0.0040 |                 39.9021 |
| N     | MQTT-Malformed_Data     |     46 | z_b0.05        |              0.2240 |                   0.0188 |                188.3379 |
| N     | MQTT-Malformed_Data     |     46 | pc_b0.01       |              0.2344 |                   0.0021 |                 21.2811 |
| N     | MQTT-Malformed_Data     |     46 | pc_b0.05       |              0.5185 |                   0.0138 |                137.7953 |
| P     | MQTT-Malformed_Data     |     46 | raw_b0.01      |              0.0843 |                   0.0009 |                  9.0445 |
| P     | MQTT-Malformed_Data     |     46 | raw_b0.05      |              0.4099 |                   0.0110 |                110.1298 |
| P     | MQTT-Malformed_Data     |     46 | z_b0.01        |              0.0381 |                   0.0014 |                 14.3648 |
| P     | MQTT-Malformed_Data     |     46 | z_b0.05        |              0.2587 |                   0.0115 |                115.4501 |
| P     | MQTT-Malformed_Data     |     46 | pc_b0.01       |              0.1293 |                   0.0012 |                 11.7046 |
| P     | MQTT-Malformed_Data     |     46 | pc_b0.05       |              0.4654 |                   0.0078 |                 77.6761 |
| base  | Recon-VulScan           |     42 | raw_b0.01      |              0.0709 |                   0.0028 |                 28.1975 |
| base  | Recon-VulScan           |     42 | raw_b0.05      |              0.1398 |                   0.0226 |                225.5799 |
| base  | Recon-VulScan           |     42 | z_b0.01        |              0.0669 |                   0.0024 |                 24.4733 |
| base  | Recon-VulScan           |     42 | z_b0.05        |              0.1909 |                   0.0223 |                223.4518 |
| base  | Recon-VulScan           |     42 | pc_b0.01       |              0.1693 |                   0.0037 |                 36.7099 |
| base  | Recon-VulScan           |     42 | pc_b0.05       |              0.2559 |                   0.0156 |                156.4163 |
| F2    | Recon-VulScan           |     42 | raw_b0.01      |              0.1496 |                   0.0022 |                 22.3452 |
| F2    | Recon-VulScan           |     42 | raw_b0.05      |              0.2579 |                   0.0094 |                 93.6369 |
| F2    | Recon-VulScan           |     42 | z_b0.01        |              0.1358 |                   0.0022 |                 21.8132 |
| F2    | Recon-VulScan           |     42 | z_b0.05        |              0.2303 |                   0.0104 |                103.7455 |
| F2    | Recon-VulScan           |     42 | pc_b0.01       |              0.1850 |                   0.0016 |                 16.4929 |
| F2    | Recon-VulScan           |     42 | pc_b0.05       |              0.5276 |                   0.0080 |                 80.3362 |
| G     | Recon-VulScan           |     42 | raw_b0.01      |              0.0965 |                   0.0011 |                 11.1726 |
| G     | Recon-VulScan           |     42 | raw_b0.05      |              0.1398 |                   0.0222 |                221.8557 |
| G     | Recon-VulScan           |     42 | z_b0.01        |              0.1280 |                   0.0012 |                 11.7046 |
| G     | Recon-VulScan           |     42 | z_b0.05        |              0.2323 |                   0.0182 |                182.4856 |
| G     | Recon-VulScan           |     42 | pc_b0.01       |              0.2047 |                   0.0018 |                 18.0890 |
| G     | Recon-VulScan           |     42 | pc_b0.05       |              0.2972 |                   0.0109 |                108.5337 |
| N     | Recon-VulScan           |     42 | raw_b0.01      |              0.1673 |                   0.0016 |                 15.9608 |
| N     | Recon-VulScan           |     42 | raw_b0.05      |              0.2323 |                   0.0167 |                167.0568 |
| N     | Recon-VulScan           |     42 | z_b0.01        |              0.1378 |                   0.0014 |                 13.8327 |
| N     | Recon-VulScan           |     42 | z_b0.05        |              0.2303 |                   0.0182 |                181.9536 |
| N     | Recon-VulScan           |     42 | pc_b0.01       |              0.1988 |                   0.0016 |                 16.4929 |
| N     | Recon-VulScan           |     42 | pc_b0.05       |              0.2913 |                   0.0082 |                 81.9323 |
| P     | Recon-VulScan           |     42 | raw_b0.01      |              0.0394 |                   0.0011 |                 10.6406 |
| P     | Recon-VulScan           |     42 | raw_b0.05      |              0.2717 |                   0.0136 |                135.6672 |
| P     | Recon-VulScan           |     42 | z_b0.01        |              0.0669 |                   0.0035 |                 34.5818 |
| P     | Recon-VulScan           |     42 | z_b0.05        |              0.2579 |                   0.0134 |                133.5391 |
| P     | Recon-VulScan           |     42 | pc_b0.01       |              0.0512 |                   0.0009 |                  8.5124 |
| P     | Recon-VulScan           |     42 | pc_b0.05       |              0.5827 |                   0.0124 |                123.9625 |
| base  | Recon-VulScan           |     43 | raw_b0.01      |              0.1614 |                   0.0031 |                 31.3897 |
| base  | Recon-VulScan           |     43 | raw_b0.05      |              0.2933 |                   0.0203 |                203.2347 |
| base  | Recon-VulScan           |     43 | z_b0.01        |              0.0945 |                   0.0030 |                 29.7936 |
| base  | Recon-VulScan           |     43 | z_b0.05        |              0.3031 |                   0.0188 |                188.3379 |
| base  | Recon-VulScan           |     43 | pc_b0.01       |              0.2461 |                   0.0034 |                 33.5178 |
| base  | Recon-VulScan           |     43 | pc_b0.05       |              0.3543 |                   0.0155 |                155.3522 |
| F2    | Recon-VulScan           |     43 | raw_b0.01      |              0.1752 |                   0.0020 |                 19.6850 |
| F2    | Recon-VulScan           |     43 | raw_b0.05      |              0.2598 |                   0.0102 |                102.1494 |
| F2    | Recon-VulScan           |     43 | z_b0.01        |              0.1161 |                   0.0027 |                 27.1334 |
| F2    | Recon-VulScan           |     43 | z_b0.05        |              0.2520 |                   0.0110 |                110.1298 |
| F2    | Recon-VulScan           |     43 | pc_b0.01       |              0.1535 |                   0.0014 |                 14.3648 |
| F2    | Recon-VulScan           |     43 | pc_b0.05       |              0.3169 |                   0.0082 |                 81.9323 |
| G     | Recon-VulScan           |     43 | raw_b0.01      |              0.0630 |                   0.0062 |                 62.2473 |
| G     | Recon-VulScan           |     43 | raw_b0.05      |              0.1240 |                   0.0270 |                269.7382 |
| G     | Recon-VulScan           |     43 | z_b0.01        |              0.0374 |                   0.0061 |                 61.1832 |
| G     | Recon-VulScan           |     43 | z_b0.05        |              0.1102 |                   0.0269 |                268.6742 |
| G     | Recon-VulScan           |     43 | pc_b0.01       |              0.2402 |                   0.0023 |                 23.4092 |
| G     | Recon-VulScan           |     43 | pc_b0.05       |              0.5197 |                   0.0169 |                168.6529 |
| N     | Recon-VulScan           |     43 | raw_b0.01      |              0.1850 |                   0.0027 |                 26.6014 |
| N     | Recon-VulScan           |     43 | raw_b0.05      |              0.2972 |                   0.0149 |                149.4999 |
| N     | Recon-VulScan           |     43 | z_b0.01        |              0.1457 |                   0.0024 |                 23.9413 |
| N     | Recon-VulScan           |     43 | z_b0.05        |              0.3071 |                   0.0132 |                132.4750 |
| N     | Recon-VulScan           |     43 | pc_b0.01       |              0.2106 |                   0.0022 |                 21.8132 |
| N     | Recon-VulScan           |     43 | pc_b0.05       |              0.3327 |                   0.0098 |                 98.4252 |
| P     | Recon-VulScan           |     43 | raw_b0.01      |              0.1594 |                   0.0019 |                 19.1530 |
| P     | Recon-VulScan           |     43 | raw_b0.05      |              0.2776 |                   0.0065 |                 65.4395 |
| P     | Recon-VulScan           |     43 | z_b0.01        |              0.1043 |                   0.0017 |                 17.0249 |
| P     | Recon-VulScan           |     43 | z_b0.05        |              0.2283 |                   0.0072 |                 71.8238 |
| P     | Recon-VulScan           |     43 | pc_b0.01       |              0.1713 |                   0.0015 |                 15.4288 |
| P     | Recon-VulScan           |     43 | pc_b0.05       |              0.5020 |                   0.0063 |                 62.7793 |
| base  | Recon-VulScan           |     44 | raw_b0.01      |              0.2067 |                   0.0022 |                 21.8132 |
| base  | Recon-VulScan           |     44 | raw_b0.05      |              0.3307 |                   0.0164 |                164.3967 |
| base  | Recon-VulScan           |     44 | z_b0.01        |              0.1398 |                   0.0038 |                 37.7740 |
| base  | Recon-VulScan           |     44 | z_b0.05        |              0.2677 |                   0.0179 |                179.2935 |
| base  | Recon-VulScan           |     44 | pc_b0.01       |              0.2539 |                   0.0026 |                 26.0694 |
| base  | Recon-VulScan           |     44 | pc_b0.05       |              0.4035 |                   0.0135 |                134.6031 |
| F2    | Recon-VulScan           |     44 | raw_b0.01      |              0.2165 |                   0.0028 |                 27.6655 |
| F2    | Recon-VulScan           |     44 | raw_b0.05      |              0.2894 |                   0.0183 |                183.0177 |
| F2    | Recon-VulScan           |     44 | z_b0.01        |              0.1516 |                   0.0029 |                 29.2615 |
| F2    | Recon-VulScan           |     44 | z_b0.05        |              0.2638 |                   0.0187 |                187.2739 |
| F2    | Recon-VulScan           |     44 | pc_b0.01       |              0.2736 |                   0.0023 |                 22.8772 |
| F2    | Recon-VulScan           |     44 | pc_b0.05       |              0.3602 |                   0.0121 |                120.7704 |
| G     | Recon-VulScan           |     44 | raw_b0.01      |              0.2402 |                   0.0021 |                 20.7491 |
| G     | Recon-VulScan           |     44 | raw_b0.05      |              0.3917 |                   0.0162 |                161.7365 |
| G     | Recon-VulScan           |     44 | z_b0.01        |              0.1260 |                   0.0036 |                 35.6459 |
| G     | Recon-VulScan           |     44 | z_b0.05        |              0.3189 |                   0.0170 |                170.2490 |
| G     | Recon-VulScan           |     44 | pc_b0.01       |              0.4173 |                   0.0014 |                 14.3648 |
| G     | Recon-VulScan           |     44 | pc_b0.05       |              0.5394 |                   0.0119 |                118.6423 |
| N     | Recon-VulScan           |     44 | raw_b0.01      |              0.2283 |                   0.0026 |                 26.0694 |
| N     | Recon-VulScan           |     44 | raw_b0.05      |              0.5157 |                   0.0133 |                133.0070 |
| N     | Recon-VulScan           |     44 | z_b0.01        |              0.1535 |                   0.0028 |                 27.6655 |
| N     | Recon-VulScan           |     44 | z_b0.05        |              0.2894 |                   0.0134 |                133.5391 |
| N     | Recon-VulScan           |     44 | pc_b0.01       |              0.2618 |                   0.0015 |                 15.4288 |
| N     | Recon-VulScan           |     44 | pc_b0.05       |              0.5866 |                   0.0118 |                118.1102 |
| P     | Recon-VulScan           |     44 | raw_b0.01      |              0.1890 |                   0.0019 |                 19.1530 |
| P     | Recon-VulScan           |     44 | raw_b0.05      |              0.4075 |                   0.0114 |                113.8540 |
| P     | Recon-VulScan           |     44 | z_b0.01        |              0.1220 |                   0.0029 |                 28.7295 |
| P     | Recon-VulScan           |     44 | z_b0.05        |              0.2933 |                   0.0132 |                132.4750 |
| P     | Recon-VulScan           |     44 | pc_b0.01       |              0.2264 |                   0.0021 |                 20.7491 |
| P     | Recon-VulScan           |     44 | pc_b0.05       |              0.5531 |                   0.0112 |                112.2579 |
| base  | Recon-VulScan           |     45 | raw_b0.01      |              0.1654 |                   0.0053 |                 53.2028 |
| base  | Recon-VulScan           |     45 | raw_b0.05      |              0.2736 |                   0.0192 |                191.5301 |
| base  | Recon-VulScan           |     45 | z_b0.01        |              0.1476 |                   0.0047 |                 47.3505 |
| base  | Recon-VulScan           |     45 | z_b0.05        |              0.2953 |                   0.0185 |                185.1458 |
| base  | Recon-VulScan           |     45 | pc_b0.01       |              0.2185 |                   0.0034 |                 34.0498 |
| base  | Recon-VulScan           |     45 | pc_b0.05       |              0.4134 |                   0.0183 |                183.0177 |
| F2    | Recon-VulScan           |     45 | raw_b0.01      |              0.1673 |                   0.0046 |                 46.2864 |
| F2    | Recon-VulScan           |     45 | raw_b0.05      |              0.2756 |                   0.0138 |                138.3273 |
| F2    | Recon-VulScan           |     45 | z_b0.01        |              0.1732 |                   0.0046 |                 46.2864 |
| F2    | Recon-VulScan           |     45 | z_b0.05        |              0.2795 |                   0.0143 |                143.1156 |
| F2    | Recon-VulScan           |     45 | pc_b0.01       |              0.1988 |                   0.0021 |                 20.7491 |
| F2    | Recon-VulScan           |     45 | pc_b0.05       |              0.3622 |                   0.0123 |                123.4305 |
| G     | Recon-VulScan           |     45 | raw_b0.01      |              0.1654 |                   0.0049 |                 48.9466 |
| G     | Recon-VulScan           |     45 | raw_b0.05      |              0.2008 |                   0.0263 |                263.3539 |
| G     | Recon-VulScan           |     45 | z_b0.01        |              0.1634 |                   0.0054 |                 54.2669 |
| G     | Recon-VulScan           |     45 | z_b0.05        |              0.2559 |                   0.0257 |                256.9696 |
| G     | Recon-VulScan           |     45 | pc_b0.01       |              0.4370 |                   0.0040 |                 40.4341 |
| G     | Recon-VulScan           |     45 | pc_b0.05       |              0.4862 |                   0.0246 |                246.3290 |
| N     | Recon-VulScan           |     45 | raw_b0.01      |              0.1890 |                   0.0045 |                 45.2224 |
| N     | Recon-VulScan           |     45 | raw_b0.05      |              0.3110 |                   0.0204 |                203.7668 |
| N     | Recon-VulScan           |     45 | z_b0.01        |              0.1516 |                   0.0044 |                 43.6263 |
| N     | Recon-VulScan           |     45 | z_b0.05        |              0.3071 |                   0.0203 |                203.2347 |
| N     | Recon-VulScan           |     45 | pc_b0.01       |              0.2185 |                   0.0033 |                 32.9857 |
| N     | Recon-VulScan           |     45 | pc_b0.05       |              0.4902 |                   0.0173 |                173.4412 |
| P     | Recon-VulScan           |     45 | raw_b0.01      |              0.1772 |                   0.0021 |                 20.7491 |
| P     | Recon-VulScan           |     45 | raw_b0.05      |              0.2402 |                   0.0089 |                 88.8487 |
| P     | Recon-VulScan           |     45 | z_b0.01        |              0.1693 |                   0.0022 |                 21.8132 |
| P     | Recon-VulScan           |     45 | z_b0.05        |              0.2972 |                   0.0093 |                 92.5729 |
| P     | Recon-VulScan           |     45 | pc_b0.01       |              0.1713 |                   0.0015 |                 15.4288 |
| P     | Recon-VulScan           |     45 | pc_b0.05       |              0.3051 |                   0.0085 |                 84.5925 |
| base  | Recon-VulScan           |     46 | raw_b0.01      |              0.1594 |                   0.0027 |                 26.6014 |
| base  | Recon-VulScan           |     46 | raw_b0.05      |              0.2894 |                   0.0143 |                143.1156 |
| base  | Recon-VulScan           |     46 | z_b0.01        |              0.1024 |                   0.0024 |                 24.4733 |
| base  | Recon-VulScan           |     46 | z_b0.05        |              0.2579 |                   0.0140 |                140.4554 |
| base  | Recon-VulScan           |     46 | pc_b0.01       |              0.2165 |                   0.0023 |                 22.8772 |
| base  | Recon-VulScan           |     46 | pc_b0.05       |              0.3543 |                   0.0134 |                134.0711 |
| F2    | Recon-VulScan           |     46 | raw_b0.01      |              0.0965 |                   0.0028 |                 27.6655 |
| F2    | Recon-VulScan           |     46 | raw_b0.05      |              0.1752 |                   0.0099 |                 98.9572 |
| F2    | Recon-VulScan           |     46 | z_b0.01        |              0.0748 |                   0.0031 |                 30.8576 |
| F2    | Recon-VulScan           |     46 | z_b0.05        |              0.1654 |                   0.0097 |                 96.8291 |
| F2    | Recon-VulScan           |     46 | pc_b0.01       |              0.1437 |                   0.0018 |                 17.5569 |
| F2    | Recon-VulScan           |     46 | pc_b0.05       |              0.2283 |                   0.0078 |                 77.6761 |
| G     | Recon-VulScan           |     46 | raw_b0.01      |              0.1299 |                   0.0018 |                 18.0890 |
| G     | Recon-VulScan           |     46 | raw_b0.05      |              0.2677 |                   0.0119 |                118.6423 |
| G     | Recon-VulScan           |     46 | z_b0.01        |              0.0591 |                   0.0022 |                 21.8132 |
| G     | Recon-VulScan           |     46 | z_b0.05        |              0.2165 |                   0.0121 |                120.7704 |
| G     | Recon-VulScan           |     46 | pc_b0.01       |              0.3681 |                   0.0016 |                 15.9608 |
| G     | Recon-VulScan           |     46 | pc_b0.05       |              0.4882 |                   0.0092 |                 91.5088 |
| N     | Recon-VulScan           |     46 | raw_b0.01      |              0.2008 |                   0.0028 |                 27.6655 |
| N     | Recon-VulScan           |     46 | raw_b0.05      |              0.2972 |                   0.0107 |                107.4697 |
| N     | Recon-VulScan           |     46 | z_b0.01        |              0.1260 |                   0.0030 |                 30.3256 |
| N     | Recon-VulScan           |     46 | z_b0.05        |              0.2677 |                   0.0106 |                106.4056 |
| N     | Recon-VulScan           |     46 | pc_b0.01       |              0.2244 |                   0.0019 |                 19.1530 |
| N     | Recon-VulScan           |     46 | pc_b0.05       |              0.3720 |                   0.0105 |                104.8095 |
| P     | Recon-VulScan           |     46 | raw_b0.01      |              0.1654 |                   0.0017 |                 17.0249 |
| P     | Recon-VulScan           |     46 | raw_b0.05      |              0.4272 |                   0.0070 |                 70.2277 |
| P     | Recon-VulScan           |     46 | z_b0.01        |              0.0787 |                   0.0013 |                 12.7687 |
| P     | Recon-VulScan           |     46 | z_b0.05        |              0.2736 |                   0.0076 |                 75.5480 |
| P     | Recon-VulScan           |     46 | pc_b0.01       |              0.1713 |                   0.0014 |                 14.3648 |
| P     | Recon-VulScan           |     46 | pc_b0.05       |              0.5138 |                   0.0072 |                 71.8238 |
| base  | TCP_IP-DoS-UDP          |     42 | raw_b0.01      |              0.0000 |                   0.0056 |                 56.3950 |
| base  | TCP_IP-DoS-UDP          |     42 | raw_b0.05      |              0.0001 |                   0.0236 |                235.6884 |
| base  | TCP_IP-DoS-UDP          |     42 | z_b0.01        |              0.0001 |                   0.0053 |                 53.2028 |
| base  | TCP_IP-DoS-UDP          |     42 | z_b0.05        |              0.0003 |                   0.0220 |                220.2596 |
| base  | TCP_IP-DoS-UDP          |     42 | pc_b0.01       |              0.0000 |                   0.0051 |                 50.5427 |
| base  | TCP_IP-DoS-UDP          |     42 | pc_b0.05       |              0.0000 |                   0.0204 |                203.7668 |
| F2    | TCP_IP-DoS-UDP          |     42 | raw_b0.01      |              0.0000 |                   0.0022 |                 22.3452 |
| F2    | TCP_IP-DoS-UDP          |     42 | raw_b0.05      |              0.0000 |                   0.0102 |                102.1494 |
| F2    | TCP_IP-DoS-UDP          |     42 | z_b0.01        |              0.0399 |                   0.0022 |                 22.3452 |
| F2    | TCP_IP-DoS-UDP          |     42 | z_b0.05        |              0.1035 |                   0.0098 |                 98.4252 |
| F2    | TCP_IP-DoS-UDP          |     42 | pc_b0.01       |              0.0000 |                   0.0023 |                 22.8772 |
| F2    | TCP_IP-DoS-UDP          |     42 | pc_b0.05       |              0.0000 |                   0.0089 |                 89.3807 |
| G     | TCP_IP-DoS-UDP          |     42 | raw_b0.01      |              0.0000 |                   0.0038 |                 37.7740 |
| G     | TCP_IP-DoS-UDP          |     42 | raw_b0.05      |              0.0000 |                   0.0409 |                408.5976 |
| G     | TCP_IP-DoS-UDP          |     42 | z_b0.01        |              0.0026 |                   0.0038 |                 37.7740 |
| G     | TCP_IP-DoS-UDP          |     42 | z_b0.05        |              0.2790 |                   0.0401 |                400.6172 |
| G     | TCP_IP-DoS-UDP          |     42 | pc_b0.01       |              0.0000 |                   0.0018 |                 17.5569 |
| G     | TCP_IP-DoS-UDP          |     42 | pc_b0.05       |              0.0000 |                   0.0275 |                274.5265 |
| N     | TCP_IP-DoS-UDP          |     42 | raw_b0.01      |              0.0001 |                   0.0043 |                 43.0943 |
| N     | TCP_IP-DoS-UDP          |     42 | raw_b0.05      |              0.0001 |                   0.0182 |                181.9536 |
| N     | TCP_IP-DoS-UDP          |     42 | z_b0.01        |              0.0002 |                   0.0047 |                 46.8185 |
| N     | TCP_IP-DoS-UDP          |     42 | z_b0.05        |              0.0275 |                   0.0164 |                164.3967 |
| N     | TCP_IP-DoS-UDP          |     42 | pc_b0.01       |              0.0000 |                   0.0025 |                 25.0053 |
| N     | TCP_IP-DoS-UDP          |     42 | pc_b0.05       |              0.0001 |                   0.0167 |                167.0568 |
| P     | TCP_IP-DoS-UDP          |     42 | raw_b0.01      |              0.0000 |                   0.0028 |                 27.6655 |
| P     | TCP_IP-DoS-UDP          |     42 | raw_b0.05      |              0.0000 |                   0.0137 |                136.7312 |
| P     | TCP_IP-DoS-UDP          |     42 | z_b0.01        |              0.0003 |                   0.0024 |                 23.9413 |
| P     | TCP_IP-DoS-UDP          |     42 | z_b0.05        |              0.0015 |                   0.0134 |                133.5391 |
| P     | TCP_IP-DoS-UDP          |     42 | pc_b0.01       |              0.0000 |                   0.0020 |                 19.6850 |
| P     | TCP_IP-DoS-UDP          |     42 | pc_b0.05       |              0.0000 |                   0.0118 |                117.5782 |
| base  | TCP_IP-DoS-UDP          |     43 | raw_b0.01      |              0.0001 |                   0.0045 |                 45.2224 |
| base  | TCP_IP-DoS-UDP          |     43 | raw_b0.05      |              0.0001 |                   0.0167 |                166.5248 |
| base  | TCP_IP-DoS-UDP          |     43 | z_b0.01        |              0.7864 |                   0.0036 |                 35.6459 |
| base  | TCP_IP-DoS-UDP          |     43 | z_b0.05        |              0.8811 |                   0.0156 |                156.4163 |
| base  | TCP_IP-DoS-UDP          |     43 | pc_b0.01       |              0.0001 |                   0.0039 |                 39.3701 |
| base  | TCP_IP-DoS-UDP          |     43 | pc_b0.05       |              0.0001 |                   0.0150 |                150.0319 |
| F2    | TCP_IP-DoS-UDP          |     43 | raw_b0.01      |              0.0000 |                   0.0019 |                 19.1530 |
| F2    | TCP_IP-DoS-UDP          |     43 | raw_b0.05      |              0.0000 |                   0.0156 |                156.4163 |
| F2    | TCP_IP-DoS-UDP          |     43 | z_b0.01        |              0.9997 |                   0.0030 |                 30.3256 |
| F2    | TCP_IP-DoS-UDP          |     43 | z_b0.05        |              1.0000 |                   0.0160 |                160.1405 |
| F2    | TCP_IP-DoS-UDP          |     43 | pc_b0.01       |              0.0000 |                   0.0019 |                 18.6210 |
| F2    | TCP_IP-DoS-UDP          |     43 | pc_b0.05       |              0.0000 |                   0.0134 |                134.0711 |
| G     | TCP_IP-DoS-UDP          |     43 | raw_b0.01      |              0.0000 |                   0.0026 |                 25.5373 |
| G     | TCP_IP-DoS-UDP          |     43 | raw_b0.05      |              0.0000 |                   0.0173 |                173.4412 |
| G     | TCP_IP-DoS-UDP          |     43 | z_b0.01        |              0.9979 |                   0.0031 |                 30.8576 |
| G     | TCP_IP-DoS-UDP          |     43 | z_b0.05        |              1.0000 |                   0.0178 |                178.2294 |
| G     | TCP_IP-DoS-UDP          |     43 | pc_b0.01       |              0.0000 |                   0.0014 |                 14.3648 |
| G     | TCP_IP-DoS-UDP          |     43 | pc_b0.05       |              0.0000 |                   0.0169 |                169.1849 |
| N     | TCP_IP-DoS-UDP          |     43 | raw_b0.01      |              0.0001 |                   0.0031 |                 30.8576 |
| N     | TCP_IP-DoS-UDP          |     43 | raw_b0.05      |              0.0001 |                   0.0140 |                139.9234 |
| N     | TCP_IP-DoS-UDP          |     43 | z_b0.01        |              0.8501 |                   0.0036 |                 36.1779 |
| N     | TCP_IP-DoS-UDP          |     43 | z_b0.05        |              0.9349 |                   0.0152 |                152.1600 |
| N     | TCP_IP-DoS-UDP          |     43 | pc_b0.01       |              0.0000 |                   0.0026 |                 26.0694 |
| N     | TCP_IP-DoS-UDP          |     43 | pc_b0.05       |              0.0001 |                   0.0133 |                133.0070 |
| P     | TCP_IP-DoS-UDP          |     43 | raw_b0.01      |              0.0000 |                   0.0020 |                 19.6850 |
| P     | TCP_IP-DoS-UDP          |     43 | raw_b0.05      |              0.0000 |                   0.0118 |                118.1102 |
| P     | TCP_IP-DoS-UDP          |     43 | z_b0.01        |              0.0147 |                   0.0024 |                 23.9413 |
| P     | TCP_IP-DoS-UDP          |     43 | z_b0.05        |              0.7092 |                   0.0138 |                137.7953 |
| P     | TCP_IP-DoS-UDP          |     43 | pc_b0.01       |              0.0000 |                   0.0009 |                  9.0445 |
| P     | TCP_IP-DoS-UDP          |     43 | pc_b0.05       |              0.0000 |                   0.0118 |                118.1102 |
| base  | TCP_IP-DoS-UDP          |     44 | raw_b0.01      |              0.0001 |                   0.0023 |                 22.8772 |
| base  | TCP_IP-DoS-UDP          |     44 | raw_b0.05      |              0.0001 |                   0.0136 |                136.1992 |
| base  | TCP_IP-DoS-UDP          |     44 | z_b0.01        |              0.0001 |                   0.0035 |                 34.5818 |
| base  | TCP_IP-DoS-UDP          |     44 | z_b0.05        |              0.2139 |                   0.0168 |                167.5888 |
| base  | TCP_IP-DoS-UDP          |     44 | pc_b0.01       |              0.0000 |                   0.0011 |                 11.1726 |
| base  | TCP_IP-DoS-UDP          |     44 | pc_b0.05       |              0.0001 |                   0.0097 |                 96.8291 |
| F2    | TCP_IP-DoS-UDP          |     44 | raw_b0.01      |              0.0042 |                   0.0022 |                 21.8132 |
| F2    | TCP_IP-DoS-UDP          |     44 | raw_b0.05      |              0.0089 |                   0.0078 |                 77.6761 |
| F2    | TCP_IP-DoS-UDP          |     44 | z_b0.01        |              1.0000 |                   0.0015 |                 15.4288 |
| F2    | TCP_IP-DoS-UDP          |     44 | z_b0.05        |              1.0000 |                   0.0094 |                 94.1690 |
| F2    | TCP_IP-DoS-UDP          |     44 | pc_b0.01       |              0.0009 |                   0.0019 |                 18.6210 |
| F2    | TCP_IP-DoS-UDP          |     44 | pc_b0.05       |              0.0036 |                   0.0076 |                 75.5480 |
| G     | TCP_IP-DoS-UDP          |     44 | raw_b0.01      |              0.0001 |                   0.0016 |                 16.4929 |
| G     | TCP_IP-DoS-UDP          |     44 | raw_b0.05      |              0.0001 |                   0.0062 |                 61.7153 |
| G     | TCP_IP-DoS-UDP          |     44 | z_b0.01        |              0.9997 |                   0.0016 |                 16.4929 |
| G     | TCP_IP-DoS-UDP          |     44 | z_b0.05        |              1.0000 |                   0.0071 |                 71.2918 |
| G     | TCP_IP-DoS-UDP          |     44 | pc_b0.01       |              0.0000 |                   0.0011 |                 11.1726 |
| G     | TCP_IP-DoS-UDP          |     44 | pc_b0.05       |              0.0000 |                   0.0059 |                 58.5231 |
| N     | TCP_IP-DoS-UDP          |     44 | raw_b0.01      |              0.0001 |                   0.0027 |                 26.6014 |
| N     | TCP_IP-DoS-UDP          |     44 | raw_b0.05      |              0.0001 |                   0.0115 |                114.9181 |
| N     | TCP_IP-DoS-UDP          |     44 | z_b0.01        |              0.0003 |                   0.0028 |                 27.6655 |
| N     | TCP_IP-DoS-UDP          |     44 | z_b0.05        |              0.1247 |                   0.0119 |                119.1743 |
| N     | TCP_IP-DoS-UDP          |     44 | pc_b0.01       |              0.0001 |                   0.0014 |                 13.8327 |
| N     | TCP_IP-DoS-UDP          |     44 | pc_b0.05       |              0.0001 |                   0.0093 |                 93.1049 |
| P     | TCP_IP-DoS-UDP          |     44 | raw_b0.01      |              0.0001 |                   0.0011 |                 11.1726 |
| P     | TCP_IP-DoS-UDP          |     44 | raw_b0.05      |              0.0001 |                   0.0056 |                 56.3950 |
| P     | TCP_IP-DoS-UDP          |     44 | z_b0.01        |              0.9178 |                   0.0013 |                 13.3007 |
| P     | TCP_IP-DoS-UDP          |     44 | z_b0.05        |              0.9979 |                   0.0079 |                 78.7402 |
| P     | TCP_IP-DoS-UDP          |     44 | pc_b0.01       |              0.0000 |                   0.0007 |                  7.4484 |
| P     | TCP_IP-DoS-UDP          |     44 | pc_b0.05       |              0.0001 |                   0.0057 |                 56.9270 |
| base  | TCP_IP-DoS-UDP          |     45 | raw_b0.01      |              0.0001 |                   0.0036 |                 36.1779 |
| base  | TCP_IP-DoS-UDP          |     45 | raw_b0.05      |              0.0001 |                   0.0244 |                244.2009 |
| base  | TCP_IP-DoS-UDP          |     45 | z_b0.01        |              0.4165 |                   0.0031 |                 31.3897 |
| base  | TCP_IP-DoS-UDP          |     45 | z_b0.05        |              0.9927 |                   0.0243 |                242.6048 |
| base  | TCP_IP-DoS-UDP          |     45 | pc_b0.01       |              0.0000 |                   0.0032 |                 31.9217 |
| base  | TCP_IP-DoS-UDP          |     45 | pc_b0.05       |              0.0001 |                   0.0233 |                233.0283 |
| F2    | TCP_IP-DoS-UDP          |     45 | raw_b0.01      |              0.0014 |                   0.0017 |                 17.0249 |
| F2    | TCP_IP-DoS-UDP          |     45 | raw_b0.05      |              0.0018 |                   0.0113 |                112.7900 |
| F2    | TCP_IP-DoS-UDP          |     45 | z_b0.01        |              0.5829 |                   0.0021 |                 20.7491 |
| F2    | TCP_IP-DoS-UDP          |     45 | z_b0.05        |              0.9043 |                   0.0107 |                107.4697 |
| F2    | TCP_IP-DoS-UDP          |     45 | pc_b0.01       |              0.0008 |                   0.0016 |                 16.4929 |
| F2    | TCP_IP-DoS-UDP          |     45 | pc_b0.05       |              0.0011 |                   0.0109 |                109.0658 |
| G     | TCP_IP-DoS-UDP          |     45 | raw_b0.01      |              0.0000 |                   0.0034 |                 34.0498 |
| G     | TCP_IP-DoS-UDP          |     45 | raw_b0.05      |              0.0000 |                   0.0190 |                189.9340 |
| G     | TCP_IP-DoS-UDP          |     45 | z_b0.01        |              0.0794 |                   0.0036 |                 35.6459 |
| G     | TCP_IP-DoS-UDP          |     45 | z_b0.05        |              0.9829 |                   0.0192 |                191.5301 |
| G     | TCP_IP-DoS-UDP          |     45 | pc_b0.01       |              0.0000 |                   0.0029 |                 29.2615 |
| G     | TCP_IP-DoS-UDP          |     45 | pc_b0.05       |              0.0000 |                   0.0182 |                182.4856 |
| N     | TCP_IP-DoS-UDP          |     45 | raw_b0.01      |              0.0000 |                   0.0031 |                 31.3897 |
| N     | TCP_IP-DoS-UDP          |     45 | raw_b0.05      |              0.0000 |                   0.0183 |                183.0177 |
| N     | TCP_IP-DoS-UDP          |     45 | z_b0.01        |              0.0010 |                   0.0030 |                 30.3256 |
| N     | TCP_IP-DoS-UDP          |     45 | z_b0.05        |              0.0509 |                   0.0172 |                171.8451 |
| N     | TCP_IP-DoS-UDP          |     45 | pc_b0.01       |              0.0000 |                   0.0023 |                 23.4092 |
| N     | TCP_IP-DoS-UDP          |     45 | pc_b0.05       |              0.0000 |                   0.0172 |                171.8451 |
| P     | TCP_IP-DoS-UDP          |     45 | raw_b0.01      |              0.0000 |                   0.0018 |                 18.0890 |
| P     | TCP_IP-DoS-UDP          |     45 | raw_b0.05      |              0.0000 |                   0.0142 |                141.5195 |
| P     | TCP_IP-DoS-UDP          |     45 | z_b0.01        |              0.0183 |                   0.0015 |                 14.8968 |
| P     | TCP_IP-DoS-UDP          |     45 | z_b0.05        |              0.0991 |                   0.0140 |                139.9234 |
| P     | TCP_IP-DoS-UDP          |     45 | pc_b0.01       |              0.0000 |                   0.0020 |                 19.6850 |
| P     | TCP_IP-DoS-UDP          |     45 | pc_b0.05       |              0.0000 |                   0.0142 |                142.0515 |
| base  | TCP_IP-DoS-UDP          |     46 | raw_b0.01      |              0.0001 |                   0.0045 |                 45.2224 |
| base  | TCP_IP-DoS-UDP          |     46 | raw_b0.05      |              0.0001 |                   0.0192 |                192.0621 |
| base  | TCP_IP-DoS-UDP          |     46 | z_b0.01        |              0.0448 |                   0.0047 |                 47.3505 |
| base  | TCP_IP-DoS-UDP          |     46 | z_b0.05        |              0.6082 |                   0.0190 |                189.9340 |
| base  | TCP_IP-DoS-UDP          |     46 | pc_b0.01       |              0.0000 |                   0.0010 |                  9.5765 |
| base  | TCP_IP-DoS-UDP          |     46 | pc_b0.05       |              0.0000 |                   0.0141 |                140.9874 |
| F2    | TCP_IP-DoS-UDP          |     46 | raw_b0.01      |              0.0000 |                   0.0006 |                  6.3843 |
| F2    | TCP_IP-DoS-UDP          |     46 | raw_b0.05      |              0.0000 |                   0.0048 |                 48.4146 |
| F2    | TCP_IP-DoS-UDP          |     46 | z_b0.01        |              0.0599 |                   0.0006 |                  5.8523 |
| F2    | TCP_IP-DoS-UDP          |     46 | z_b0.05        |              0.2376 |                   0.0052 |                 52.1388 |
| F2    | TCP_IP-DoS-UDP          |     46 | pc_b0.01       |              0.0000 |                   0.0004 |                  4.2562 |
| F2    | TCP_IP-DoS-UDP          |     46 | pc_b0.05       |              0.0000 |                   0.0046 |                 45.7544 |
| G     | TCP_IP-DoS-UDP          |     46 | raw_b0.01      |              0.0000 |                   0.0044 |                 44.1583 |
| G     | TCP_IP-DoS-UDP          |     46 | raw_b0.05      |              0.0000 |                   0.0242 |                241.5408 |
| G     | TCP_IP-DoS-UDP          |     46 | z_b0.01        |              0.0022 |                   0.0081 |                 80.8683 |
| G     | TCP_IP-DoS-UDP          |     46 | z_b0.05        |              0.0044 |                   0.0239 |                239.4126 |
| G     | TCP_IP-DoS-UDP          |     46 | pc_b0.01       |              0.0000 |                   0.0030 |                 29.7936 |
| G     | TCP_IP-DoS-UDP          |     46 | pc_b0.05       |              0.0000 |                   0.0205 |                205.3628 |
| N     | TCP_IP-DoS-UDP          |     46 | raw_b0.01      |              0.0001 |                   0.0026 |                 26.0694 |
| N     | TCP_IP-DoS-UDP          |     46 | raw_b0.05      |              0.0001 |                   0.0128 |                127.6867 |
| N     | TCP_IP-DoS-UDP          |     46 | z_b0.01        |              0.0001 |                   0.0022 |                 22.3452 |
| N     | TCP_IP-DoS-UDP          |     46 | z_b0.05        |              0.0763 |                   0.0136 |                136.1992 |
| N     | TCP_IP-DoS-UDP          |     46 | pc_b0.01       |              0.0000 |                   0.0012 |                 12.2366 |
| N     | TCP_IP-DoS-UDP          |     46 | pc_b0.05       |              0.0000 |                   0.0118 |                117.5782 |
| P     | TCP_IP-DoS-UDP          |     46 | raw_b0.01      |              0.0000 |                   0.0011 |                 11.1726 |
| P     | TCP_IP-DoS-UDP          |     46 | raw_b0.05      |              0.0000 |                   0.0108 |                108.0017 |
| P     | TCP_IP-DoS-UDP          |     46 | z_b0.01        |              0.0015 |                   0.0015 |                 15.4288 |
| P     | TCP_IP-DoS-UDP          |     46 | z_b0.05        |              0.0088 |                   0.0114 |                113.8540 |
| P     | TCP_IP-DoS-UDP          |     46 | pc_b0.01       |              0.0000 |                   0.0012 |                 11.7046 |
| P     | TCP_IP-DoS-UDP          |     46 | pc_b0.05       |              0.0000 |                   0.0106 |                105.8736 |
| base  | ARP_Spoofing            |     42 | raw_b0.01      |              0.0705 |                   0.0034 |                 34.0498 |
| base  | ARP_Spoofing            |     42 | raw_b0.05      |              0.3526 |                   0.0193 |                192.5942 |
| base  | ARP_Spoofing            |     42 | z_b0.01        |              0.0936 |                   0.0031 |                 30.8576 |
| base  | ARP_Spoofing            |     42 | z_b0.05        |              0.4624 |                   0.0188 |                188.3379 |
| base  | ARP_Spoofing            |     42 | pc_b0.01       |              0.1191 |                   0.0042 |                 42.0302 |
| base  | ARP_Spoofing            |     42 | pc_b0.05       |              0.4902 |                   0.0192 |                192.0621 |
| F2    | ARP_Spoofing            |     42 | raw_b0.01      |              0.1179 |                   0.0025 |                 25.0053 |
| F2    | ARP_Spoofing            |     42 | raw_b0.05      |              0.3873 |                   0.0187 |                187.2739 |
| F2    | ARP_Spoofing            |     42 | z_b0.01        |              0.1179 |                   0.0019 |                 18.6210 |
| F2    | ARP_Spoofing            |     42 | z_b0.05        |              0.4578 |                   0.0181 |                180.8896 |
| F2    | ARP_Spoofing            |     42 | pc_b0.01       |              0.1329 |                   0.0014 |                 14.3648 |
| F2    | ARP_Spoofing            |     42 | pc_b0.05       |              0.5075 |                   0.0198 |                198.4465 |
| G     | ARP_Spoofing            |     42 | raw_b0.01      |              0.0983 |                   0.0046 |                 46.2864 |
| G     | ARP_Spoofing            |     42 | raw_b0.05      |              0.4809 |                   0.0274 |                273.9945 |
| G     | ARP_Spoofing            |     42 | z_b0.01        |              0.1260 |                   0.0034 |                 34.0498 |
| G     | ARP_Spoofing            |     42 | z_b0.05        |              0.5792 |                   0.0280 |                279.8468 |
| G     | ARP_Spoofing            |     42 | pc_b0.01       |              0.1272 |                   0.0027 |                 26.6014 |
| G     | ARP_Spoofing            |     42 | pc_b0.05       |              0.5306 |                   0.0281 |                281.4429 |
| N     | ARP_Spoofing            |     42 | raw_b0.01      |              0.1156 |                   0.0032 |                 31.9217 |
| N     | ARP_Spoofing            |     42 | raw_b0.05      |              0.3965 |                   0.0320 |                319.7489 |
| N     | ARP_Spoofing            |     42 | z_b0.01        |              0.1283 |                   0.0035 |                 35.1139 |
| N     | ARP_Spoofing            |     42 | z_b0.05        |              0.3954 |                   0.0326 |                326.1332 |
| N     | ARP_Spoofing            |     42 | pc_b0.01       |              0.1988 |                   0.0039 |                 39.3701 |
| N     | ARP_Spoofing            |     42 | pc_b0.05       |              0.5121 |                   0.0311 |                311.2364 |
| P     | ARP_Spoofing            |     42 | raw_b0.01      |              0.0717 |                   0.0036 |                 36.1779 |
| P     | ARP_Spoofing            |     42 | raw_b0.05      |              0.4301 |                   0.0325 |                324.5371 |
| P     | ARP_Spoofing            |     42 | z_b0.01        |              0.0983 |                   0.0034 |                 34.0498 |
| P     | ARP_Spoofing            |     42 | z_b0.05        |              0.4890 |                   0.0344 |                344.2222 |
| P     | ARP_Spoofing            |     42 | pc_b0.01       |              0.0809 |                   0.0019 |                 19.1530 |
| P     | ARP_Spoofing            |     42 | pc_b0.05       |              0.5676 |                   0.0308 |                308.0443 |
| base  | ARP_Spoofing            |     43 | raw_b0.01      |              0.1225 |                   0.0102 |                101.6174 |
| base  | ARP_Spoofing            |     43 | raw_b0.05      |              0.2705 |                   0.0345 |                345.2862 |
| base  | ARP_Spoofing            |     43 | z_b0.01        |              0.1699 |                   0.0102 |                102.1494 |
| base  | ARP_Spoofing            |     43 | z_b0.05        |              0.3179 |                   0.0348 |                347.9464 |
| base  | ARP_Spoofing            |     43 | pc_b0.01       |              0.1792 |                   0.0059 |                 58.5231 |
| base  | ARP_Spoofing            |     43 | pc_b0.05       |              0.4254 |                   0.0315 |                315.4927 |
| F2    | ARP_Spoofing            |     43 | raw_b0.01      |              0.1445 |                   0.0060 |                 59.5871 |
| F2    | ARP_Spoofing            |     43 | raw_b0.05      |              0.4277 |                   0.0353 |                352.7346 |
| F2    | ARP_Spoofing            |     43 | z_b0.01        |              0.1618 |                   0.0059 |                 58.5231 |
| F2    | ARP_Spoofing            |     43 | z_b0.05        |              0.4347 |                   0.0313 |                313.3645 |
| F2    | ARP_Spoofing            |     43 | pc_b0.01       |              0.2000 |                   0.0058 |                 57.9911 |
| F2    | ARP_Spoofing            |     43 | pc_b0.05       |              0.4694 |                   0.0317 |                316.5567 |
| G     | ARP_Spoofing            |     43 | raw_b0.01      |              0.0497 |                   0.0054 |                 53.7348 |
| G     | ARP_Spoofing            |     43 | raw_b0.05      |              0.1988 |                   0.0286 |                286.2311 |
| G     | ARP_Spoofing            |     43 | z_b0.01        |              0.0821 |                   0.0054 |                 53.7348 |
| G     | ARP_Spoofing            |     43 | z_b0.05        |              0.2462 |                   0.0290 |                289.9553 |
| G     | ARP_Spoofing            |     43 | pc_b0.01       |              0.0994 |                   0.0049 |                 48.9466 |
| G     | ARP_Spoofing            |     43 | pc_b0.05       |              0.2636 |                   0.0265 |                265.4820 |
| N     | ARP_Spoofing            |     43 | raw_b0.01      |              0.1191 |                   0.0069 |                 69.1637 |
| N     | ARP_Spoofing            |     43 | raw_b0.05      |              0.2960 |                   0.0318 |                317.6208 |
| N     | ARP_Spoofing            |     43 | z_b0.01        |              0.1225 |                   0.0067 |                 67.0355 |
| N     | ARP_Spoofing            |     43 | z_b0.05        |              0.2902 |                   0.0312 |                312.3005 |
| N     | ARP_Spoofing            |     43 | pc_b0.01       |              0.1803 |                   0.0060 |                 59.5871 |
| N     | ARP_Spoofing            |     43 | pc_b0.05       |              0.3873 |                   0.0310 |                309.6403 |
| P     | ARP_Spoofing            |     43 | raw_b0.01      |              0.0844 |                   0.0043 |                 42.5622 |
| P     | ARP_Spoofing            |     43 | raw_b0.05      |              0.2832 |                   0.0260 |                260.1617 |
| P     | ARP_Spoofing            |     43 | z_b0.01        |              0.1225 |                   0.0045 |                 45.2224 |
| P     | ARP_Spoofing            |     43 | z_b0.05        |              0.3376 |                   0.0259 |                259.0977 |
| P     | ARP_Spoofing            |     43 | pc_b0.01       |              0.1110 |                   0.0034 |                 34.0498 |
| P     | ARP_Spoofing            |     43 | pc_b0.05       |              0.3457 |                   0.0261 |                261.2258 |
| base  | ARP_Spoofing            |     44 | raw_b0.01      |              0.2254 |                   0.0051 |                 51.0747 |
| base  | ARP_Spoofing            |     44 | raw_b0.05      |              0.4578 |                   0.0265 |                264.9500 |
| base  | ARP_Spoofing            |     44 | z_b0.01        |              0.2000 |                   0.0030 |                 30.3256 |
| base  | ARP_Spoofing            |     44 | z_b0.05        |              0.4763 |                   0.0258 |                258.0336 |
| base  | ARP_Spoofing            |     44 | pc_b0.01       |              0.2566 |                   0.0044 |                 43.6263 |
| base  | ARP_Spoofing            |     44 | pc_b0.05       |              0.5353 |                   0.0283 |                283.0389 |
| F2    | ARP_Spoofing            |     44 | raw_b0.01      |              0.1295 |                   0.0036 |                 36.1779 |
| F2    | ARP_Spoofing            |     44 | raw_b0.05      |              0.3988 |                   0.0320 |                320.2809 |
| F2    | ARP_Spoofing            |     44 | z_b0.01        |              0.1561 |                   0.0033 |                 32.9857 |
| F2    | ARP_Spoofing            |     44 | z_b0.05        |              0.4127 |                   0.0311 |                310.7044 |
| F2    | ARP_Spoofing            |     44 | pc_b0.01       |              0.2000 |                   0.0041 |                 40.9662 |
| F2    | ARP_Spoofing            |     44 | pc_b0.05       |              0.4763 |                   0.0311 |                310.7044 |
| G     | ARP_Spoofing            |     44 | raw_b0.01      |              0.0936 |                   0.0056 |                 56.3950 |
| G     | ARP_Spoofing            |     44 | raw_b0.05      |              0.2289 |                   0.0230 |                230.3682 |
| G     | ARP_Spoofing            |     44 | z_b0.01        |              0.0694 |                   0.0030 |                 30.3256 |
| G     | ARP_Spoofing            |     44 | z_b0.05        |              0.2543 |                   0.0218 |                218.1315 |
| G     | ARP_Spoofing            |     44 | pc_b0.01       |              0.0902 |                   0.0026 |                 26.0694 |
| G     | ARP_Spoofing            |     44 | pc_b0.05       |              0.2636 |                   0.0264 |                263.8859 |
| N     | ARP_Spoofing            |     44 | raw_b0.01      |              0.1965 |                   0.0049 |                 49.4786 |
| N     | ARP_Spoofing            |     44 | raw_b0.05      |              0.4647 |                   0.0294 |                293.6795 |
| N     | ARP_Spoofing            |     44 | z_b0.01        |              0.1780 |                   0.0047 |                 47.3505 |
| N     | ARP_Spoofing            |     44 | z_b0.05        |              0.4416 |                   0.0293 |                293.1475 |
| N     | ARP_Spoofing            |     44 | pc_b0.01       |              0.2035 |                   0.0030 |                 29.7936 |
| N     | ARP_Spoofing            |     44 | pc_b0.05       |              0.7618 |                   0.0308 |                307.5122 |
| P     | ARP_Spoofing            |     44 | raw_b0.01      |              0.0925 |                   0.0024 |                 24.4733 |
| P     | ARP_Spoofing            |     44 | raw_b0.05      |              0.3399 |                   0.0309 |                308.5763 |
| P     | ARP_Spoofing            |     44 | z_b0.01        |              0.0855 |                   0.0018 |                 18.0890 |
| P     | ARP_Spoofing            |     44 | z_b0.05        |              0.3676 |                   0.0312 |                311.7685 |
| P     | ARP_Spoofing            |     44 | pc_b0.01       |              0.0740 |                   0.0015 |                 15.4288 |
| P     | ARP_Spoofing            |     44 | pc_b0.05       |              0.4092 |                   0.0277 |                277.1866 |
| base  | ARP_Spoofing            |     45 | raw_b0.01      |              0.4162 |                   0.0065 |                 65.4395 |
| base  | ARP_Spoofing            |     45 | raw_b0.05      |              0.7145 |                   0.0285 |                284.6350 |
| base  | ARP_Spoofing            |     45 | z_b0.01        |              0.1908 |                   0.0055 |                 55.3309 |
| base  | ARP_Spoofing            |     45 | z_b0.05        |              0.4104 |                   0.0280 |                280.3788 |
| base  | ARP_Spoofing            |     45 | pc_b0.01       |              0.5376 |                   0.0057 |                 57.4590 |
| base  | ARP_Spoofing            |     45 | pc_b0.05       |              0.7364 |                   0.0271 |                270.8023 |
| F2    | ARP_Spoofing            |     45 | raw_b0.01      |              0.1607 |                   0.0021 |                 21.2811 |
| F2    | ARP_Spoofing            |     45 | raw_b0.05      |              0.6821 |                   0.0217 |                216.5354 |
| F2    | ARP_Spoofing            |     45 | z_b0.01        |              0.1237 |                   0.0024 |                 24.4733 |
| F2    | ARP_Spoofing            |     45 | z_b0.05        |              0.3919 |                   0.0210 |                210.1511 |
| F2    | ARP_Spoofing            |     45 | pc_b0.01       |              0.4023 |                   0.0019 |                 18.6210 |
| F2    | ARP_Spoofing            |     45 | pc_b0.05       |              0.7098 |                   0.0205 |                204.8308 |
| G     | ARP_Spoofing            |     45 | raw_b0.01      |              0.5665 |                   0.0039 |                 38.8381 |
| G     | ARP_Spoofing            |     45 | raw_b0.05      |              0.7410 |                   0.0236 |                236.2205 |
| G     | ARP_Spoofing            |     45 | z_b0.01        |              0.2520 |                   0.0037 |                 37.2420 |
| G     | ARP_Spoofing            |     45 | z_b0.05        |              0.4358 |                   0.0233 |                233.0283 |
| G     | ARP_Spoofing            |     45 | pc_b0.01       |              0.4855 |                   0.0019 |                 19.1530 |
| G     | ARP_Spoofing            |     45 | pc_b0.05       |              0.7584 |                   0.0222 |                221.8557 |
| N     | ARP_Spoofing            |     45 | raw_b0.01      |              0.5734 |                   0.0081 |                 80.8683 |
| N     | ARP_Spoofing            |     45 | raw_b0.05      |              0.7572 |                   0.0277 |                276.6546 |
| N     | ARP_Spoofing            |     45 | z_b0.01        |              0.2636 |                   0.0078 |                 78.2081 |
| N     | ARP_Spoofing            |     45 | z_b0.05        |              0.4486 |                   0.0273 |                273.4624 |
| N     | ARP_Spoofing            |     45 | pc_b0.01       |              0.5919 |                   0.0074 |                 74.4839 |
| N     | ARP_Spoofing            |     45 | pc_b0.05       |              0.7827 |                   0.0267 |                267.0781 |
| P     | ARP_Spoofing            |     45 | raw_b0.01      |              0.4671 |                   0.0032 |                 31.9217 |
| P     | ARP_Spoofing            |     45 | raw_b0.05      |              0.7353 |                   0.0297 |                296.8717 |
| P     | ARP_Spoofing            |     45 | z_b0.01        |              0.1988 |                   0.0048 |                 48.4146 |
| P     | ARP_Spoofing            |     45 | z_b0.05        |              0.4046 |                   0.0299 |                298.9998 |
| P     | ARP_Spoofing            |     45 | pc_b0.01       |              0.4717 |                   0.0022 |                 22.3452 |
| P     | ARP_Spoofing            |     45 | pc_b0.05       |              0.7445 |                   0.0281 |                281.4429 |
| base  | ARP_Spoofing            |     46 | raw_b0.01      |              0.2532 |                   0.0049 |                 49.4786 |
| base  | ARP_Spoofing            |     46 | raw_b0.05      |              0.4925 |                   0.0286 |                286.2311 |
| base  | ARP_Spoofing            |     46 | z_b0.01        |              0.2150 |                   0.0051 |                 51.0747 |
| base  | ARP_Spoofing            |     46 | z_b0.05        |              0.4266 |                   0.0262 |                262.2898 |
| base  | ARP_Spoofing            |     46 | pc_b0.01       |              0.3353 |                   0.0032 |                 31.9217 |
| base  | ARP_Spoofing            |     46 | pc_b0.05       |              0.5746 |                   0.0238 |                238.3486 |
| F2    | ARP_Spoofing            |     46 | raw_b0.01      |              0.1873 |                   0.0028 |                 28.1975 |
| F2    | ARP_Spoofing            |     46 | raw_b0.05      |              0.4208 |                   0.0100 |                100.0213 |
| F2    | ARP_Spoofing            |     46 | z_b0.01        |              0.1607 |                   0.0028 |                 27.6655 |
| F2    | ARP_Spoofing            |     46 | z_b0.05        |              0.3838 |                   0.0095 |                 94.7010 |
| F2    | ARP_Spoofing            |     46 | pc_b0.01       |              0.2694 |                   0.0023 |                 22.8772 |
| F2    | ARP_Spoofing            |     46 | pc_b0.05       |              0.5445 |                   0.0084 |                 83.5284 |
| G     | ARP_Spoofing            |     46 | raw_b0.01      |              0.2382 |                   0.0065 |                 65.4395 |
| G     | ARP_Spoofing            |     46 | raw_b0.05      |              0.3838 |                   0.0149 |                148.9679 |
| G     | ARP_Spoofing            |     46 | z_b0.01        |              0.1746 |                   0.0066 |                 65.9715 |
| G     | ARP_Spoofing            |     46 | z_b0.05        |              0.2590 |                   0.0153 |                153.2241 |
| G     | ARP_Spoofing            |     46 | pc_b0.01       |              0.4324 |                   0.0029 |                 29.2615 |
| G     | ARP_Spoofing            |     46 | pc_b0.05       |              0.6335 |                   0.0117 |                117.0462 |
| N     | ARP_Spoofing            |     46 | raw_b0.01      |              0.2451 |                   0.0045 |                 44.6904 |
| N     | ARP_Spoofing            |     46 | raw_b0.05      |              0.4809 |                   0.0244 |                243.6689 |
| N     | ARP_Spoofing            |     46 | z_b0.01        |              0.2000 |                   0.0040 |                 40.4341 |
| N     | ARP_Spoofing            |     46 | z_b0.05        |              0.4393 |                   0.0243 |                243.1368 |
| N     | ARP_Spoofing            |     46 | pc_b0.01       |              0.3260 |                   0.0037 |                 37.2420 |
| N     | ARP_Spoofing            |     46 | pc_b0.05       |              0.7306 |                   0.0234 |                234.0924 |
| P     | ARP_Spoofing            |     46 | raw_b0.01      |              0.2994 |                   0.0023 |                 23.4092 |
| P     | ARP_Spoofing            |     46 | raw_b0.05      |              0.4798 |                   0.0145 |                145.2437 |
| P     | ARP_Spoofing            |     46 | z_b0.01        |              0.2543 |                   0.0025 |                 25.0053 |
| P     | ARP_Spoofing            |     46 | z_b0.05        |              0.4012 |                   0.0146 |                146.3077 |
| P     | ARP_Spoofing            |     46 | pc_b0.01       |              0.2740 |                   0.0015 |                 15.4288 |
| P     | ARP_Spoofing            |     46 | pc_b0.05       |              0.6798 |                   0.0134 |                134.0711 |
| base  | MQTT-DDoS-Publish_Flood |     42 | raw_b0.01      |              0.0000 |                   0.0046 |                 45.7544 |
| base  | MQTT-DDoS-Publish_Flood |     42 | raw_b0.05      |              0.0000 |                   0.0304 |                304.3201 |
| base  | MQTT-DDoS-Publish_Flood |     42 | z_b0.01        |              0.0243 |                   0.0043 |                 42.5622 |
| base  | MQTT-DDoS-Publish_Flood |     42 | z_b0.05        |              0.0440 |                   0.0317 |                317.0887 |
| base  | MQTT-DDoS-Publish_Flood |     42 | pc_b0.01       |              0.0000 |                   0.0051 |                 51.0747 |
| base  | MQTT-DDoS-Publish_Flood |     42 | pc_b0.05       |              0.0000 |                   0.0304 |                303.7880 |
| F2    | MQTT-DDoS-Publish_Flood |     42 | raw_b0.01      |              0.0002 |                   0.0034 |                 34.0498 |
| F2    | MQTT-DDoS-Publish_Flood |     42 | raw_b0.05      |              0.0002 |                   0.0188 |                187.8059 |
| F2    | MQTT-DDoS-Publish_Flood |     42 | z_b0.01        |              0.1226 |                   0.0029 |                 29.2615 |
| F2    | MQTT-DDoS-Publish_Flood |     42 | z_b0.05        |              0.1612 |                   0.0171 |                170.7810 |
| F2    | MQTT-DDoS-Publish_Flood |     42 | pc_b0.01       |              0.0010 |                   0.0032 |                 31.9217 |
| F2    | MQTT-DDoS-Publish_Flood |     42 | pc_b0.05       |              0.0019 |                   0.0134 |                133.5391 |
| G     | MQTT-DDoS-Publish_Flood |     42 | raw_b0.01      |              0.0000 |                   0.0053 |                 53.2028 |
| G     | MQTT-DDoS-Publish_Flood |     42 | raw_b0.05      |              0.0000 |                   0.0240 |                240.4767 |
| G     | MQTT-DDoS-Publish_Flood |     42 | z_b0.01        |              0.0964 |                   0.0044 |                 44.1583 |
| G     | MQTT-DDoS-Publish_Flood |     42 | z_b0.05        |              0.1662 |                   0.0221 |                221.3237 |
| G     | MQTT-DDoS-Publish_Flood |     42 | pc_b0.01       |              0.0000 |                   0.0031 |                 31.3897 |
| G     | MQTT-DDoS-Publish_Flood |     42 | pc_b0.05       |              0.0000 |                   0.0165 |                164.9287 |
| N     | MQTT-DDoS-Publish_Flood |     42 | raw_b0.01      |              0.0000 |                   0.0035 |                 35.1139 |
| N     | MQTT-DDoS-Publish_Flood |     42 | raw_b0.05      |              0.0000 |                   0.0266 |                266.0140 |
| N     | MQTT-DDoS-Publish_Flood |     42 | z_b0.01        |              0.0159 |                   0.0031 |                 31.3897 |
| N     | MQTT-DDoS-Publish_Flood |     42 | z_b0.05        |              0.0390 |                   0.0244 |                244.2009 |
| N     | MQTT-DDoS-Publish_Flood |     42 | pc_b0.01       |              0.0000 |                   0.0029 |                 29.2615 |
| N     | MQTT-DDoS-Publish_Flood |     42 | pc_b0.05       |              0.0002 |                   0.0232 |                231.9642 |
| P     | MQTT-DDoS-Publish_Flood |     42 | raw_b0.01      |              0.0000 |                   0.0038 |                 37.7740 |
| P     | MQTT-DDoS-Publish_Flood |     42 | raw_b0.05      |              0.0000 |                   0.0260 |                260.1617 |
| P     | MQTT-DDoS-Publish_Flood |     42 | z_b0.01        |              0.0938 |                   0.0037 |                 36.7099 |
| P     | MQTT-DDoS-Publish_Flood |     42 | z_b0.05        |              0.2069 |                   0.0254 |                253.7774 |
| P     | MQTT-DDoS-Publish_Flood |     42 | pc_b0.01       |              0.0000 |                   0.0021 |                 21.2811 |
| P     | MQTT-DDoS-Publish_Flood |     42 | pc_b0.05       |              0.0000 |                   0.0204 |                203.7668 |
| base  | MQTT-DDoS-Publish_Flood |     43 | raw_b0.01      |              0.0000 |                   0.0050 |                 50.0106 |
| base  | MQTT-DDoS-Publish_Flood |     43 | raw_b0.05      |              0.0000 |                   0.0361 |                360.7150 |
| base  | MQTT-DDoS-Publish_Flood |     43 | z_b0.01        |              0.0519 |                   0.0048 |                 48.4146 |
| base  | MQTT-DDoS-Publish_Flood |     43 | z_b0.05        |              0.1081 |                   0.0323 |                323.4731 |
| base  | MQTT-DDoS-Publish_Flood |     43 | pc_b0.01       |              0.0000 |                   0.0069 |                 68.6316 |
| base  | MQTT-DDoS-Publish_Flood |     43 | pc_b0.05       |              0.0000 |                   0.0338 |                337.8378 |
| F2    | MQTT-DDoS-Publish_Flood |     43 | raw_b0.01      |              0.0000 |                   0.0048 |                 48.4146 |
| F2    | MQTT-DDoS-Publish_Flood |     43 | raw_b0.05      |              0.0000 |                   0.0358 |                358.0549 |
| F2    | MQTT-DDoS-Publish_Flood |     43 | z_b0.01        |              0.0521 |                   0.0044 |                 44.1583 |
| F2    | MQTT-DDoS-Publish_Flood |     43 | z_b0.05        |              0.0943 |                   0.0319 |                318.6848 |
| F2    | MQTT-DDoS-Publish_Flood |     43 | pc_b0.01       |              0.0000 |                   0.0053 |                 53.2028 |
| F2    | MQTT-DDoS-Publish_Flood |     43 | pc_b0.05       |              0.0000 |                   0.0283 |                283.0389 |
| G     | MQTT-DDoS-Publish_Flood |     43 | raw_b0.01      |              0.0000 |                   0.0084 |                 83.5284 |
| G     | MQTT-DDoS-Publish_Flood |     43 | raw_b0.05      |              0.0000 |                   0.0263 |                263.3539 |
| G     | MQTT-DDoS-Publish_Flood |     43 | z_b0.01        |              0.0012 |                   0.0082 |                 81.9323 |
| G     | MQTT-DDoS-Publish_Flood |     43 | z_b0.05        |              0.0031 |                   0.0234 |                233.5603 |
| G     | MQTT-DDoS-Publish_Flood |     43 | pc_b0.01       |              0.0000 |                   0.0051 |                 51.0747 |
| G     | MQTT-DDoS-Publish_Flood |     43 | pc_b0.05       |              0.0000 |                   0.0201 |                200.5746 |
| N     | MQTT-DDoS-Publish_Flood |     43 | raw_b0.01      |              0.0000 |                   0.0063 |                 62.7793 |
| N     | MQTT-DDoS-Publish_Flood |     43 | raw_b0.05      |              0.0000 |                   0.0340 |                340.4980 |
| N     | MQTT-DDoS-Publish_Flood |     43 | z_b0.01        |              0.0371 |                   0.0062 |                 62.2473 |
| N     | MQTT-DDoS-Publish_Flood |     43 | z_b0.05        |              0.0612 |                   0.0304 |                303.7880 |
| N     | MQTT-DDoS-Publish_Flood |     43 | pc_b0.01       |              0.0000 |                   0.0051 |                 51.0747 |
| N     | MQTT-DDoS-Publish_Flood |     43 | pc_b0.05       |              0.0000 |                   0.0308 |                308.0443 |
| P     | MQTT-DDoS-Publish_Flood |     43 | raw_b0.01      |              0.0000 |                   0.0047 |                 47.3505 |
| P     | MQTT-DDoS-Publish_Flood |     43 | raw_b0.05      |              0.0000 |                   0.0215 |                215.4714 |
| P     | MQTT-DDoS-Publish_Flood |     43 | z_b0.01        |              0.0012 |                   0.0049 |                 48.9466 |
| P     | MQTT-DDoS-Publish_Flood |     43 | z_b0.05        |              0.0043 |                   0.0204 |                204.2988 |
| P     | MQTT-DDoS-Publish_Flood |     43 | pc_b0.01       |              0.0000 |                   0.0031 |                 30.8576 |
| P     | MQTT-DDoS-Publish_Flood |     43 | pc_b0.05       |              0.0000 |                   0.0103 |                103.2134 |
| base  | MQTT-DDoS-Publish_Flood |     44 | raw_b0.01      |              0.0062 |                   0.0023 |                 22.8772 |
| base  | MQTT-DDoS-Publish_Flood |     44 | raw_b0.05      |              0.0093 |                   0.0337 |                336.7738 |
| base  | MQTT-DDoS-Publish_Flood |     44 | z_b0.01        |              0.0317 |                   0.0023 |                 23.4092 |
| base  | MQTT-DDoS-Publish_Flood |     44 | z_b0.05        |              0.0886 |                   0.0336 |                335.7097 |
| base  | MQTT-DDoS-Publish_Flood |     44 | pc_b0.01       |              0.0081 |                   0.0024 |                 23.9413 |
| base  | MQTT-DDoS-Publish_Flood |     44 | pc_b0.05       |              0.0150 |                   0.0236 |                236.2205 |
| F2    | MQTT-DDoS-Publish_Flood |     44 | raw_b0.01      |              0.0052 |                   0.0040 |                 40.4341 |
| F2    | MQTT-DDoS-Publish_Flood |     44 | raw_b0.05      |              0.0090 |                   0.0349 |                349.0104 |
| F2    | MQTT-DDoS-Publish_Flood |     44 | z_b0.01        |              0.0319 |                   0.0041 |                 41.4982 |
| F2    | MQTT-DDoS-Publish_Flood |     44 | z_b0.05        |              0.0797 |                   0.0333 |                332.5176 |
| F2    | MQTT-DDoS-Publish_Flood |     44 | pc_b0.01       |              0.0062 |                   0.0017 |                 17.0249 |
| F2    | MQTT-DDoS-Publish_Flood |     44 | pc_b0.05       |              0.0148 |                   0.0171 |                171.3130 |
| G     | MQTT-DDoS-Publish_Flood |     44 | raw_b0.01      |              0.0000 |                   0.0040 |                 40.4341 |
| G     | MQTT-DDoS-Publish_Flood |     44 | raw_b0.05      |              0.0000 |                   0.0263 |                262.8219 |
| G     | MQTT-DDoS-Publish_Flood |     44 | z_b0.01        |              0.1169 |                   0.0040 |                 39.9021 |
| G     | MQTT-DDoS-Publish_Flood |     44 | z_b0.05        |              0.2316 |                   0.0232 |                231.9642 |
| G     | MQTT-DDoS-Publish_Flood |     44 | pc_b0.01       |              0.0000 |                   0.0018 |                 17.5569 |
| G     | MQTT-DDoS-Publish_Flood |     44 | pc_b0.05       |              0.0007 |                   0.0184 |                184.0817 |
| N     | MQTT-DDoS-Publish_Flood |     44 | raw_b0.01      |              0.0074 |                   0.0031 |                 31.3897 |
| N     | MQTT-DDoS-Publish_Flood |     44 | raw_b0.05      |              0.0095 |                   0.0301 |                301.1279 |
| N     | MQTT-DDoS-Publish_Flood |     44 | z_b0.01        |              0.0378 |                   0.0030 |                 30.3256 |
| N     | MQTT-DDoS-Publish_Flood |     44 | z_b0.05        |              0.0983 |                   0.0289 |                289.4233 |
| N     | MQTT-DDoS-Publish_Flood |     44 | pc_b0.01       |              0.0093 |                   0.0029 |                 28.7295 |
| N     | MQTT-DDoS-Publish_Flood |     44 | pc_b0.05       |              0.0140 |                   0.0171 |                171.3130 |
| P     | MQTT-DDoS-Publish_Flood |     44 | raw_b0.01      |              0.0000 |                   0.0018 |                 17.5569 |
| P     | MQTT-DDoS-Publish_Flood |     44 | raw_b0.05      |              0.0000 |                   0.0179 |                178.7614 |
| P     | MQTT-DDoS-Publish_Flood |     44 | z_b0.01        |              0.1102 |                   0.0015 |                 15.4288 |
| P     | MQTT-DDoS-Publish_Flood |     44 | z_b0.05        |              0.2309 |                   0.0155 |                155.3522 |
| P     | MQTT-DDoS-Publish_Flood |     44 | pc_b0.01       |              0.0000 |                   0.0014 |                 13.8327 |
| P     | MQTT-DDoS-Publish_Flood |     44 | pc_b0.05       |              0.0010 |                   0.0112 |                111.7259 |
| base  | MQTT-DDoS-Publish_Flood |     45 | raw_b0.01      |              0.0002 |                   0.0043 |                 42.5622 |
| base  | MQTT-DDoS-Publish_Flood |     45 | raw_b0.05      |              0.0002 |                   0.0302 |                302.1920 |
| base  | MQTT-DDoS-Publish_Flood |     45 | z_b0.01        |              0.0536 |                   0.0039 |                 39.3701 |
| base  | MQTT-DDoS-Publish_Flood |     45 | z_b0.05        |              0.0995 |                   0.0288 |                288.3592 |
| base  | MQTT-DDoS-Publish_Flood |     45 | pc_b0.01       |              0.0002 |                   0.0028 |                 28.1975 |
| base  | MQTT-DDoS-Publish_Flood |     45 | pc_b0.05       |              0.0002 |                   0.0194 |                193.6582 |
| F2    | MQTT-DDoS-Publish_Flood |     45 | raw_b0.01      |              0.0026 |                   0.0018 |                 17.5569 |
| F2    | MQTT-DDoS-Publish_Flood |     45 | raw_b0.05      |              0.0036 |                   0.0101 |                101.0853 |
| F2    | MQTT-DDoS-Publish_Flood |     45 | z_b0.01        |              0.0467 |                   0.0018 |                 17.5569 |
| F2    | MQTT-DDoS-Publish_Flood |     45 | z_b0.05        |              0.1578 |                   0.0122 |                122.3665 |
| F2    | MQTT-DDoS-Publish_Flood |     45 | pc_b0.01       |              0.0029 |                   0.0012 |                 12.2366 |
| F2    | MQTT-DDoS-Publish_Flood |     45 | pc_b0.05       |              0.0045 |                   0.0051 |                 51.0747 |
| G     | MQTT-DDoS-Publish_Flood |     45 | raw_b0.01      |              0.0000 |                   0.0046 |                 46.2864 |
| G     | MQTT-DDoS-Publish_Flood |     45 | raw_b0.05      |              0.0002 |                   0.0291 |                291.0194 |
| G     | MQTT-DDoS-Publish_Flood |     45 | z_b0.01        |              0.1176 |                   0.0044 |                 43.6263 |
| G     | MQTT-DDoS-Publish_Flood |     45 | z_b0.05        |              0.2345 |                   0.0276 |                275.5906 |
| G     | MQTT-DDoS-Publish_Flood |     45 | pc_b0.01       |              0.0002 |                   0.0019 |                 18.6210 |
| G     | MQTT-DDoS-Publish_Flood |     45 | pc_b0.05       |              0.0002 |                   0.0098 |                 98.4252 |
| N     | MQTT-DDoS-Publish_Flood |     45 | raw_b0.01      |              0.0002 |                   0.0031 |                 31.3897 |
| N     | MQTT-DDoS-Publish_Flood |     45 | raw_b0.05      |              0.0002 |                   0.0245 |                244.7329 |
| N     | MQTT-DDoS-Publish_Flood |     45 | z_b0.01        |              0.0588 |                   0.0035 |                 35.1139 |
| N     | MQTT-DDoS-Publish_Flood |     45 | z_b0.05        |              0.1102 |                   0.0244 |                244.2009 |
| N     | MQTT-DDoS-Publish_Flood |     45 | pc_b0.01       |              0.0005 |                   0.0026 |                 25.5373 |
| N     | MQTT-DDoS-Publish_Flood |     45 | pc_b0.05       |              0.0005 |                   0.0101 |                100.5533 |
| P     | MQTT-DDoS-Publish_Flood |     45 | raw_b0.01      |              0.0002 |                   0.0036 |                 36.1779 |
| P     | MQTT-DDoS-Publish_Flood |     45 | raw_b0.05      |              0.0002 |                   0.0231 |                230.9002 |
| P     | MQTT-DDoS-Publish_Flood |     45 | z_b0.01        |              0.0900 |                   0.0038 |                 37.7740 |
| P     | MQTT-DDoS-Publish_Flood |     45 | z_b0.05        |              0.1807 |                   0.0235 |                234.6244 |
| P     | MQTT-DDoS-Publish_Flood |     45 | pc_b0.01       |              0.0000 |                   0.0010 |                  9.5765 |
| P     | MQTT-DDoS-Publish_Flood |     45 | pc_b0.05       |              0.0002 |                   0.0041 |                 41.4982 |
| base  | MQTT-DDoS-Publish_Flood |     46 | raw_b0.01      |              0.0019 |                   0.0056 |                 55.8629 |
| base  | MQTT-DDoS-Publish_Flood |     46 | raw_b0.05      |              0.0033 |                   0.0317 |                317.0887 |
| base  | MQTT-DDoS-Publish_Flood |     46 | z_b0.01        |              0.0393 |                   0.0055 |                 55.3309 |
| base  | MQTT-DDoS-Publish_Flood |     46 | z_b0.05        |              0.1228 |                   0.0304 |                304.3201 |
| base  | MQTT-DDoS-Publish_Flood |     46 | pc_b0.01       |              0.0024 |                   0.0038 |                 37.7740 |
| base  | MQTT-DDoS-Publish_Flood |     46 | pc_b0.05       |              0.0057 |                   0.0271 |                270.8023 |
| F2    | MQTT-DDoS-Publish_Flood |     46 | raw_b0.01      |              0.0026 |                   0.0029 |                 29.2615 |
| F2    | MQTT-DDoS-Publish_Flood |     46 | raw_b0.05      |              0.0040 |                   0.0200 |                199.5105 |
| F2    | MQTT-DDoS-Publish_Flood |     46 | z_b0.01        |              0.0966 |                   0.0047 |                 47.3505 |
| F2    | MQTT-DDoS-Publish_Flood |     46 | z_b0.05        |              0.2050 |                   0.0201 |                201.1066 |
| F2    | MQTT-DDoS-Publish_Flood |     46 | pc_b0.01       |              0.0012 |                   0.0023 |                 22.8772 |
| F2    | MQTT-DDoS-Publish_Flood |     46 | pc_b0.05       |              0.0033 |                   0.0152 |                151.6280 |
| G     | MQTT-DDoS-Publish_Flood |     46 | raw_b0.01      |              0.0005 |                   0.0049 |                 49.4786 |
| G     | MQTT-DDoS-Publish_Flood |     46 | raw_b0.05      |              0.0014 |                   0.0204 |                203.7668 |
| G     | MQTT-DDoS-Publish_Flood |     46 | z_b0.01        |              0.0640 |                   0.0033 |                 32.9857 |
| G     | MQTT-DDoS-Publish_Flood |     46 | z_b0.05        |              0.1338 |                   0.0194 |                193.6582 |
| G     | MQTT-DDoS-Publish_Flood |     46 | pc_b0.01       |              0.0005 |                   0.0018 |                 18.0890 |
| G     | MQTT-DDoS-Publish_Flood |     46 | pc_b0.05       |              0.0007 |                   0.0124 |                124.4946 |
| N     | MQTT-DDoS-Publish_Flood |     46 | raw_b0.01      |              0.0024 |                   0.0064 |                 63.8434 |
| N     | MQTT-DDoS-Publish_Flood |     46 | raw_b0.05      |              0.0036 |                   0.0300 |                299.5318 |
| N     | MQTT-DDoS-Publish_Flood |     46 | z_b0.01        |              0.0609 |                   0.0065 |                 65.4395 |
| N     | MQTT-DDoS-Publish_Flood |     46 | z_b0.05        |              0.1488 |                   0.0295 |                295.2756 |
| N     | MQTT-DDoS-Publish_Flood |     46 | pc_b0.01       |              0.0038 |                   0.0030 |                 30.3256 |
| N     | MQTT-DDoS-Publish_Flood |     46 | pc_b0.05       |              0.0057 |                   0.0247 |                246.8610 |
| P     | MQTT-DDoS-Publish_Flood |     46 | raw_b0.01      |              0.0005 |                   0.0045 |                 45.2224 |
| P     | MQTT-DDoS-Publish_Flood |     46 | raw_b0.05      |              0.0005 |                   0.0183 |                183.0177 |
| P     | MQTT-DDoS-Publish_Flood |     46 | z_b0.01        |              0.0645 |                   0.0041 |                 40.9662 |
| P     | MQTT-DDoS-Publish_Flood |     46 | z_b0.05        |              0.1314 |                   0.0186 |                186.2098 |
| P     | MQTT-DDoS-Publish_Flood |     46 | pc_b0.01       |              0.0002 |                   0.0020 |                 19.6850 |
| P     | MQTT-DDoS-Publish_Flood |     46 | pc_b0.05       |              0.0005 |                   0.0125 |                125.0266 |
| base  | MQTT-Malformed_Data     |     42 | raw_b0.01      |              0.1155 |                   0.0053 |                 53.2028 |
| base  | MQTT-Malformed_Data     |     42 | raw_b0.05      |              0.3002 |                   0.0309 |                308.5763 |
| base  | MQTT-Malformed_Data     |     42 | z_b0.01        |              0.1628 |                   0.0057 |                 57.4590 |
| base  | MQTT-Malformed_Data     |     42 | z_b0.05        |              0.3649 |                   0.0275 |                274.5265 |
| base  | MQTT-Malformed_Data     |     42 | pc_b0.01       |              0.2436 |                   0.0059 |                 58.5231 |
| base  | MQTT-Malformed_Data     |     42 | pc_b0.05       |              0.4700 |                   0.0277 |                277.1866 |
| F2    | MQTT-Malformed_Data     |     42 | raw_b0.01      |              0.2206 |                   0.0043 |                 42.5622 |
| F2    | MQTT-Malformed_Data     |     42 | raw_b0.05      |              0.3476 |                   0.0275 |                275.0585 |
| F2    | MQTT-Malformed_Data     |     42 | z_b0.01        |              0.2206 |                   0.0037 |                 37.2420 |
| F2    | MQTT-Malformed_Data     |     42 | z_b0.05        |              0.4053 |                   0.0267 |                267.0781 |
| F2    | MQTT-Malformed_Data     |     42 | pc_b0.01       |              0.2945 |                   0.0052 |                 51.6067 |
| F2    | MQTT-Malformed_Data     |     42 | pc_b0.05       |              0.4642 |                   0.0236 |                236.2205 |
| G     | MQTT-Malformed_Data     |     42 | raw_b0.01      |              0.1005 |                   0.0061 |                 60.6512 |
| G     | MQTT-Malformed_Data     |     42 | raw_b0.05      |              0.2159 |                   0.0225 |                225.0479 |
| G     | MQTT-Malformed_Data     |     42 | z_b0.01        |              0.2344 |                   0.0055 |                 55.3309 |
| G     | MQTT-Malformed_Data     |     42 | z_b0.05        |              0.3637 |                   0.0214 |                214.4073 |
| G     | MQTT-Malformed_Data     |     42 | pc_b0.01       |              0.3187 |                   0.0052 |                 51.6067 |
| G     | MQTT-Malformed_Data     |     42 | pc_b0.05       |              0.5658 |                   0.0209 |                209.0870 |
| N     | MQTT-Malformed_Data     |     42 | raw_b0.01      |              0.2136 |                   0.0065 |                 64.9074 |
| N     | MQTT-Malformed_Data     |     42 | raw_b0.05      |              0.3499 |                   0.0258 |                258.0336 |
| N     | MQTT-Malformed_Data     |     42 | z_b0.01        |              0.2725 |                   0.0062 |                 61.7153 |
| N     | MQTT-Malformed_Data     |     42 | z_b0.05        |              0.4319 |                   0.0262 |                262.2898 |
| N     | MQTT-Malformed_Data     |     42 | pc_b0.01       |              0.3557 |                   0.0054 |                 54.2669 |
| N     | MQTT-Malformed_Data     |     42 | pc_b0.05       |              0.5624 |                   0.0263 |                263.3539 |
| P     | MQTT-Malformed_Data     |     42 | raw_b0.01      |              0.2725 |                   0.0064 |                 64.3754 |
| P     | MQTT-Malformed_Data     |     42 | raw_b0.05      |              0.4053 |                   0.0252 |                251.6493 |
| P     | MQTT-Malformed_Data     |     42 | z_b0.01        |              0.2610 |                   0.0056 |                 56.3950 |
| P     | MQTT-Malformed_Data     |     42 | z_b0.05        |              0.4065 |                   0.0247 |                247.3931 |
| P     | MQTT-Malformed_Data     |     42 | pc_b0.01       |              0.4965 |                   0.0035 |                 34.5818 |
| P     | MQTT-Malformed_Data     |     42 | pc_b0.05       |              0.7159 |                   0.0194 |                194.1903 |
| base  | MQTT-Malformed_Data     |     43 | raw_b0.01      |              0.1351 |                   0.0085 |                 85.1245 |
| base  | MQTT-Malformed_Data     |     43 | raw_b0.05      |              0.3222 |                   0.0306 |                305.9162 |
| base  | MQTT-Malformed_Data     |     43 | z_b0.01        |              0.1005 |                   0.0085 |                 85.1245 |
| base  | MQTT-Malformed_Data     |     43 | z_b0.05        |              0.3152 |                   0.0296 |                296.3396 |
| base  | MQTT-Malformed_Data     |     43 | pc_b0.01       |              0.3799 |                   0.0068 |                 67.5676 |
| base  | MQTT-Malformed_Data     |     43 | pc_b0.05       |              0.5681 |                   0.0290 |                289.9553 |
| F2    | MQTT-Malformed_Data     |     43 | raw_b0.01      |              0.2460 |                   0.0059 |                 59.0551 |
| F2    | MQTT-Malformed_Data     |     43 | raw_b0.05      |              0.4180 |                   0.0297 |                296.8717 |
| F2    | MQTT-Malformed_Data     |     43 | z_b0.01        |              0.1882 |                   0.0059 |                 59.0551 |
| F2    | MQTT-Malformed_Data     |     43 | z_b0.05        |              0.3799 |                   0.0300 |                300.0638 |
| F2    | MQTT-Malformed_Data     |     43 | pc_b0.01       |              0.4180 |                   0.0060 |                 59.5871 |
| F2    | MQTT-Malformed_Data     |     43 | pc_b0.05       |              0.6212 |                   0.0272 |                271.8664 |
| G     | MQTT-Malformed_Data     |     43 | raw_b0.01      |              0.1663 |                   0.0060 |                 59.5871 |
| G     | MQTT-Malformed_Data     |     43 | raw_b0.05      |              0.2945 |                   0.0181 |                181.4216 |
| G     | MQTT-Malformed_Data     |     43 | z_b0.01        |              0.1963 |                   0.0048 |                 48.4146 |
| G     | MQTT-Malformed_Data     |     43 | z_b0.05        |              0.3672 |                   0.0177 |                177.1654 |
| G     | MQTT-Malformed_Data     |     43 | pc_b0.01       |              0.3349 |                   0.0036 |                 35.6459 |
| G     | MQTT-Malformed_Data     |     43 | pc_b0.05       |              0.5393 |                   0.0132 |                132.4750 |
| N     | MQTT-Malformed_Data     |     43 | raw_b0.01      |              0.2714 |                   0.0063 |                 63.3113 |
| N     | MQTT-Malformed_Data     |     43 | raw_b0.05      |              0.4804 |                   0.0293 |                293.1475 |
| N     | MQTT-Malformed_Data     |     43 | z_b0.01        |              0.2344 |                   0.0062 |                 61.7153 |
| N     | MQTT-Malformed_Data     |     43 | z_b0.05        |              0.4423 |                   0.0293 |                292.6155 |
| N     | MQTT-Malformed_Data     |     43 | pc_b0.01       |              0.4619 |                   0.0073 |                 73.4199 |
| N     | MQTT-Malformed_Data     |     43 | pc_b0.05       |              0.6490 |                   0.0291 |                291.0194 |
| P     | MQTT-Malformed_Data     |     43 | raw_b0.01      |              0.2691 |                   0.0044 |                 43.6263 |
| P     | MQTT-Malformed_Data     |     43 | raw_b0.05      |              0.4099 |                   0.0154 |                153.7561 |
| P     | MQTT-Malformed_Data     |     43 | z_b0.01        |              0.2344 |                   0.0039 |                 39.3701 |
| P     | MQTT-Malformed_Data     |     43 | z_b0.05        |              0.3776 |                   0.0152 |                152.1600 |
| P     | MQTT-Malformed_Data     |     43 | pc_b0.01       |              0.2979 |                   0.0024 |                 23.9413 |
| P     | MQTT-Malformed_Data     |     43 | pc_b0.05       |              0.5323 |                   0.0089 |                 89.3807 |
| base  | MQTT-Malformed_Data     |     44 | raw_b0.01      |              0.0866 |                   0.0052 |                 51.6067 |
| base  | MQTT-Malformed_Data     |     44 | raw_b0.05      |              0.2067 |                   0.0282 |                281.9749 |
| base  | MQTT-Malformed_Data     |     44 | z_b0.01        |              0.1443 |                   0.0051 |                 50.5427 |
| base  | MQTT-Malformed_Data     |     44 | z_b0.05        |              0.2644 |                   0.0276 |                275.5906 |
| base  | MQTT-Malformed_Data     |     44 | pc_b0.01       |              0.1894 |                   0.0059 |                 59.0551 |
| base  | MQTT-Malformed_Data     |     44 | pc_b0.05       |              0.3279 |                   0.0265 |                265.4820 |
| F2    | MQTT-Malformed_Data     |     44 | raw_b0.01      |              0.1247 |                   0.0034 |                 34.0498 |
| F2    | MQTT-Malformed_Data     |     44 | raw_b0.05      |              0.2021 |                   0.0145 |                145.2437 |
| F2    | MQTT-Malformed_Data     |     44 | z_b0.01        |              0.1547 |                   0.0034 |                 33.5178 |
| F2    | MQTT-Malformed_Data     |     44 | z_b0.05        |              0.2333 |                   0.0143 |                142.5835 |
| F2    | MQTT-Malformed_Data     |     44 | pc_b0.01       |              0.1478 |                   0.0020 |                 19.6850 |
| F2    | MQTT-Malformed_Data     |     44 | pc_b0.05       |              0.3406 |                   0.0093 |                 93.1049 |
| G     | MQTT-Malformed_Data     |     44 | raw_b0.01      |              0.0797 |                   0.0013 |                 12.7687 |
| G     | MQTT-Malformed_Data     |     44 | raw_b0.05      |              0.2933 |                   0.0140 |                139.9234 |
| G     | MQTT-Malformed_Data     |     44 | z_b0.01        |              0.0647 |                   0.0005 |                  5.3203 |
| G     | MQTT-Malformed_Data     |     44 | z_b0.05        |              0.3568 |                   0.0139 |                138.8593 |
| G     | MQTT-Malformed_Data     |     44 | pc_b0.01       |              0.1305 |                   0.0013 |                 13.3007 |
| G     | MQTT-Malformed_Data     |     44 | pc_b0.05       |              0.6952 |                   0.0095 |                 94.7010 |
| N     | MQTT-Malformed_Data     |     44 | raw_b0.01      |              0.1570 |                   0.0051 |                 51.0747 |
| N     | MQTT-Malformed_Data     |     44 | raw_b0.05      |              0.2540 |                   0.0252 |                251.6493 |
| N     | MQTT-Malformed_Data     |     44 | z_b0.01        |              0.1524 |                   0.0049 |                 48.9466 |
| N     | MQTT-Malformed_Data     |     44 | z_b0.05        |              0.2564 |                   0.0245 |                245.2649 |
| N     | MQTT-Malformed_Data     |     44 | pc_b0.01       |              0.3014 |                   0.0051 |                 51.0747 |
| N     | MQTT-Malformed_Data     |     44 | pc_b0.05       |              0.4376 |                   0.0264 |                264.4180 |
| P     | MQTT-Malformed_Data     |     44 | raw_b0.01      |              0.0670 |                   0.0011 |                 11.1726 |
| P     | MQTT-Malformed_Data     |     44 | raw_b0.05      |              0.2517 |                   0.0100 |                100.0213 |
| P     | MQTT-Malformed_Data     |     44 | z_b0.01        |              0.1005 |                   0.0011 |                 11.1726 |
| P     | MQTT-Malformed_Data     |     44 | z_b0.05        |              0.2875 |                   0.0104 |                104.2775 |
| P     | MQTT-Malformed_Data     |     44 | pc_b0.01       |              0.1224 |                   0.0018 |                 18.0890 |
| P     | MQTT-Malformed_Data     |     44 | pc_b0.05       |              0.4365 |                   0.0048 |                 48.4146 |
| base  | MQTT-Malformed_Data     |     45 | raw_b0.01      |              0.2263 |                   0.0047 |                 47.3505 |
| base  | MQTT-Malformed_Data     |     45 | raw_b0.05      |              0.3487 |                   0.0345 |                344.7542 |
| base  | MQTT-Malformed_Data     |     45 | z_b0.01        |              0.1790 |                   0.0062 |                 61.7153 |
| base  | MQTT-Malformed_Data     |     45 | z_b0.05        |              0.2864 |                   0.0346 |                346.3503 |
| base  | MQTT-Malformed_Data     |     45 | pc_b0.01       |              0.2714 |                   0.0018 |                 17.5569 |
| base  | MQTT-Malformed_Data     |     45 | pc_b0.05       |              0.5289 |                   0.0243 |                242.6048 |
| F2    | MQTT-Malformed_Data     |     45 | raw_b0.01      |              0.3418 |                   0.0041 |                 40.9662 |
| F2    | MQTT-Malformed_Data     |     45 | raw_b0.05      |              0.5173 |                   0.0244 |                244.2009 |
| F2    | MQTT-Malformed_Data     |     45 | z_b0.01        |              0.2136 |                   0.0038 |                 37.7740 |
| F2    | MQTT-Malformed_Data     |     45 | z_b0.05        |              0.4099 |                   0.0236 |                236.2205 |
| F2    | MQTT-Malformed_Data     |     45 | pc_b0.01       |              0.3741 |                   0.0023 |                 23.4092 |
| F2    | MQTT-Malformed_Data     |     45 | pc_b0.05       |              0.6189 |                   0.0179 |                178.7614 |
| G     | MQTT-Malformed_Data     |     45 | raw_b0.01      |              0.3083 |                   0.0039 |                 39.3701 |
| G     | MQTT-Malformed_Data     |     45 | raw_b0.05      |              0.4527 |                   0.0167 |                167.0568 |
| G     | MQTT-Malformed_Data     |     45 | z_b0.01        |              0.2090 |                   0.0039 |                 38.8381 |
| G     | MQTT-Malformed_Data     |     45 | z_b0.05        |              0.3337 |                   0.0165 |                164.9287 |
| G     | MQTT-Malformed_Data     |     45 | pc_b0.01       |              0.5208 |                   0.0031 |                 30.8576 |
| G     | MQTT-Malformed_Data     |     45 | pc_b0.05       |              0.6513 |                   0.0127 |                126.6227 |
| N     | MQTT-Malformed_Data     |     45 | raw_b0.01      |              0.1928 |                   0.0046 |                 45.7544 |
| N     | MQTT-Malformed_Data     |     45 | raw_b0.05      |              0.3210 |                   0.0304 |                304.3201 |
| N     | MQTT-Malformed_Data     |     45 | z_b0.01        |              0.1490 |                   0.0053 |                 52.6708 |
| N     | MQTT-Malformed_Data     |     45 | z_b0.05        |              0.2667 |                   0.0322 |                322.4090 |
| N     | MQTT-Malformed_Data     |     45 | pc_b0.01       |              0.2286 |                   0.0019 |                 19.1530 |
| N     | MQTT-Malformed_Data     |     45 | pc_b0.05       |              0.5554 |                   0.0234 |                234.0924 |
| P     | MQTT-Malformed_Data     |     45 | raw_b0.01      |              0.3499 |                   0.0047 |                 47.3505 |
| P     | MQTT-Malformed_Data     |     45 | raw_b0.05      |              0.4873 |                   0.0197 |                196.8504 |
| P     | MQTT-Malformed_Data     |     45 | z_b0.01        |              0.2194 |                   0.0038 |                 37.7740 |
| P     | MQTT-Malformed_Data     |     45 | z_b0.05        |              0.3291 |                   0.0195 |                195.2543 |
| P     | MQTT-Malformed_Data     |     45 | pc_b0.01       |              0.5012 |                   0.0023 |                 23.4092 |
| P     | MQTT-Malformed_Data     |     45 | pc_b0.05       |              0.6570 |                   0.0121 |                120.7704 |
| base  | MQTT-Malformed_Data     |     46 | raw_b0.01      |              0.3002 |                   0.0082 |                 81.9323 |
| base  | MQTT-Malformed_Data     |     46 | raw_b0.05      |              0.4654 |                   0.0353 |                353.2667 |
| base  | MQTT-Malformed_Data     |     46 | z_b0.01        |              0.2506 |                   0.0085 |                 85.1245 |
| base  | MQTT-Malformed_Data     |     46 | z_b0.05        |              0.4180 |                   0.0315 |                314.9606 |
| base  | MQTT-Malformed_Data     |     46 | pc_b0.01       |              0.4469 |                   0.0056 |                 56.3950 |
| base  | MQTT-Malformed_Data     |     46 | pc_b0.05       |              0.6975 |                   0.0298 |                297.9357 |
| F2    | MQTT-Malformed_Data     |     46 | raw_b0.01      |              0.3072 |                   0.0037 |                 37.2420 |
| F2    | MQTT-Malformed_Data     |     46 | raw_b0.05      |              0.4734 |                   0.0212 |                212.2792 |
| F2    | MQTT-Malformed_Data     |     46 | z_b0.01        |              0.1952 |                   0.0036 |                 36.1779 |
| F2    | MQTT-Malformed_Data     |     46 | z_b0.05        |              0.4111 |                   0.0221 |                221.3237 |
| F2    | MQTT-Malformed_Data     |     46 | pc_b0.01       |              0.5069 |                   0.0038 |                 38.3060 |
| F2    | MQTT-Malformed_Data     |     46 | pc_b0.05       |              0.7552 |                   0.0215 |                214.9393 |
| G     | MQTT-Malformed_Data     |     46 | raw_b0.01      |              0.3834 |                   0.0059 |                 59.0551 |
| G     | MQTT-Malformed_Data     |     46 | raw_b0.05      |              0.5115 |                   0.0289 |                288.8913 |
| G     | MQTT-Malformed_Data     |     46 | z_b0.01        |              0.2956 |                   0.0062 |                 62.2473 |
| G     | MQTT-Malformed_Data     |     46 | z_b0.05        |              0.4700 |                   0.0285 |                284.6350 |
| G     | MQTT-Malformed_Data     |     46 | pc_b0.01       |              0.5704 |                   0.0045 |                 44.6904 |
| G     | MQTT-Malformed_Data     |     46 | pc_b0.05       |              0.7702 |                   0.0258 |                258.0336 |
| N     | MQTT-Malformed_Data     |     46 | raw_b0.01      |              0.3545 |                   0.0073 |                 72.8878 |
| N     | MQTT-Malformed_Data     |     46 | raw_b0.05      |              0.4792 |                   0.0254 |                254.3094 |
| N     | MQTT-Malformed_Data     |     46 | z_b0.01        |              0.2598 |                   0.0064 |                 63.8434 |
| N     | MQTT-Malformed_Data     |     46 | z_b0.05        |              0.4203 |                   0.0253 |                252.7133 |
| N     | MQTT-Malformed_Data     |     46 | pc_b0.01       |              0.4688 |                   0.0037 |                 37.2420 |
| N     | MQTT-Malformed_Data     |     46 | pc_b0.05       |              0.7506 |                   0.0255 |                255.3735 |
| P     | MQTT-Malformed_Data     |     46 | raw_b0.01      |              0.2829 |                   0.0049 |                 48.9466 |
| P     | MQTT-Malformed_Data     |     46 | raw_b0.05      |              0.4538 |                   0.0221 |                220.7917 |
| P     | MQTT-Malformed_Data     |     46 | z_b0.01        |              0.2102 |                   0.0036 |                 35.6459 |
| P     | MQTT-Malformed_Data     |     46 | z_b0.05        |              0.3915 |                   0.0219 |                218.6635 |
| P     | MQTT-Malformed_Data     |     46 | pc_b0.01       |              0.5023 |                   0.0039 |                 39.3701 |
| P     | MQTT-Malformed_Data     |     46 | pc_b0.05       |              0.6871 |                   0.0204 |                204.2988 |
| base  | Recon-VulScan           |     42 | raw_b0.01      |              0.1476 |                   0.0026 |                 25.5373 |
| base  | Recon-VulScan           |     42 | raw_b0.05      |              0.3031 |                   0.0265 |                264.9500 |
| base  | Recon-VulScan           |     42 | z_b0.01        |              0.1201 |                   0.0017 |                 17.0249 |
| base  | Recon-VulScan           |     42 | z_b0.05        |              0.3130 |                   0.0247 |                247.3931 |
| base  | Recon-VulScan           |     42 | pc_b0.01       |              0.1969 |                   0.0021 |                 21.2811 |
| base  | Recon-VulScan           |     42 | pc_b0.05       |              0.3937 |                   0.0259 |                259.0977 |
| F2    | Recon-VulScan           |     42 | raw_b0.01      |              0.1870 |                   0.0042 |                 42.0302 |
| F2    | Recon-VulScan           |     42 | raw_b0.05      |              0.3346 |                   0.0258 |                258.0336 |
| F2    | Recon-VulScan           |     42 | z_b0.01        |              0.1614 |                   0.0032 |                 31.9217 |
| F2    | Recon-VulScan           |     42 | z_b0.05        |              0.3228 |                   0.0246 |                246.3290 |
| F2    | Recon-VulScan           |     42 | pc_b0.01       |              0.2106 |                   0.0026 |                 26.0694 |
| F2    | Recon-VulScan           |     42 | pc_b0.05       |              0.4094 |                   0.0222 |                222.3877 |
| G     | Recon-VulScan           |     42 | raw_b0.01      |              0.2244 |                   0.0029 |                 28.7295 |
| G     | Recon-VulScan           |     42 | raw_b0.05      |              0.2972 |                   0.0172 |                171.8451 |
| G     | Recon-VulScan           |     42 | z_b0.01        |              0.2421 |                   0.0074 |                 73.9519 |
| G     | Recon-VulScan           |     42 | z_b0.05        |              0.3130 |                   0.0177 |                176.6333 |
| G     | Recon-VulScan           |     42 | pc_b0.01       |              0.3917 |                   0.0023 |                 22.8772 |
| G     | Recon-VulScan           |     42 | pc_b0.05       |              0.5354 |                   0.0118 |                118.1102 |
| N     | Recon-VulScan           |     42 | raw_b0.01      |              0.2047 |                   0.0050 |                 50.0106 |
| N     | Recon-VulScan           |     42 | raw_b0.05      |              0.3386 |                   0.0307 |                306.9802 |
| N     | Recon-VulScan           |     42 | z_b0.01        |              0.1673 |                   0.0023 |                 22.8772 |
| N     | Recon-VulScan           |     42 | z_b0.05        |              0.3169 |                   0.0273 |                273.4624 |
| N     | Recon-VulScan           |     42 | pc_b0.01       |              0.2402 |                   0.0027 |                 27.1334 |
| N     | Recon-VulScan           |     42 | pc_b0.05       |              0.4114 |                   0.0274 |                273.9945 |
| P     | Recon-VulScan           |     42 | raw_b0.01      |              0.2323 |                   0.0028 |                 28.1975 |
| P     | Recon-VulScan           |     42 | raw_b0.05      |              0.3169 |                   0.0137 |                136.7312 |
| P     | Recon-VulScan           |     42 | z_b0.01        |              0.2146 |                   0.0041 |                 41.4982 |
| P     | Recon-VulScan           |     42 | z_b0.05        |              0.3209 |                   0.0126 |                126.0907 |
| P     | Recon-VulScan           |     42 | pc_b0.01       |              0.4016 |                   0.0015 |                 15.4288 |
| P     | Recon-VulScan           |     42 | pc_b0.05       |              0.5276 |                   0.0120 |                120.2383 |
| base  | Recon-VulScan           |     43 | raw_b0.01      |              0.1555 |                   0.0043 |                 43.0943 |
| base  | Recon-VulScan           |     43 | raw_b0.05      |              0.2362 |                   0.0227 |                227.1760 |
| base  | Recon-VulScan           |     43 | z_b0.01        |              0.1555 |                   0.0045 |                 44.6904 |
| base  | Recon-VulScan           |     43 | z_b0.05        |              0.2598 |                   0.0223 |                223.4518 |
| base  | Recon-VulScan           |     43 | pc_b0.01       |              0.2480 |                   0.0021 |                 21.2811 |
| base  | Recon-VulScan           |     43 | pc_b0.05       |              0.4232 |                   0.0215 |                215.4714 |
| F2    | Recon-VulScan           |     43 | raw_b0.01      |              0.0906 |                   0.0030 |                 29.7936 |
| F2    | Recon-VulScan           |     43 | raw_b0.05      |              0.1713 |                   0.0200 |                199.5105 |
| F2    | Recon-VulScan           |     43 | z_b0.01        |              0.0866 |                   0.0027 |                 26.6014 |
| F2    | Recon-VulScan           |     43 | z_b0.05        |              0.2008 |                   0.0193 |                192.5942 |
| F2    | Recon-VulScan           |     43 | pc_b0.01       |              0.2126 |                   0.0020 |                 20.2171 |
| F2    | Recon-VulScan           |     43 | pc_b0.05       |              0.3760 |                   0.0172 |                172.3771 |
| G     | Recon-VulScan           |     43 | raw_b0.01      |              0.0768 |                   0.0022 |                 22.3452 |
| G     | Recon-VulScan           |     43 | raw_b0.05      |              0.1142 |                   0.0131 |                131.4109 |
| G     | Recon-VulScan           |     43 | z_b0.01        |              0.0984 |                   0.0035 |                 35.1139 |
| G     | Recon-VulScan           |     43 | z_b0.05        |              0.1535 |                   0.0104 |                104.2775 |
| G     | Recon-VulScan           |     43 | pc_b0.01       |              0.1654 |                   0.0016 |                 15.9608 |
| G     | Recon-VulScan           |     43 | pc_b0.05       |              0.2598 |                   0.0053 |                 53.2028 |
| N     | Recon-VulScan           |     43 | raw_b0.01      |              0.1732 |                   0.0023 |                 23.4092 |
| N     | Recon-VulScan           |     43 | raw_b0.05      |              0.2579 |                   0.0213 |                212.8112 |
| N     | Recon-VulScan           |     43 | z_b0.01        |              0.1634 |                   0.0017 |                 17.0249 |
| N     | Recon-VulScan           |     43 | z_b0.05        |              0.2697 |                   0.0199 |                198.9785 |
| N     | Recon-VulScan           |     43 | pc_b0.01       |              0.3051 |                   0.0022 |                 21.8132 |
| N     | Recon-VulScan           |     43 | pc_b0.05       |              0.4055 |                   0.0185 |                184.6137 |
| P     | Recon-VulScan           |     43 | raw_b0.01      |              0.1004 |                   0.0030 |                 29.7936 |
| P     | Recon-VulScan           |     43 | raw_b0.05      |              0.1634 |                   0.0171 |                171.3130 |
| P     | Recon-VulScan           |     43 | z_b0.01        |              0.1102 |                   0.0027 |                 26.6014 |
| P     | Recon-VulScan           |     43 | z_b0.05        |              0.1909 |                   0.0169 |                168.6529 |
| P     | Recon-VulScan           |     43 | pc_b0.01       |              0.1280 |                   0.0013 |                 13.3007 |
| P     | Recon-VulScan           |     43 | pc_b0.05       |              0.5256 |                   0.0104 |                103.7455 |
| base  | Recon-VulScan           |     44 | raw_b0.01      |              0.0689 |                   0.0073 |                 72.8878 |
| base  | Recon-VulScan           |     44 | raw_b0.05      |              0.2598 |                   0.0346 |                346.3503 |
| base  | Recon-VulScan           |     44 | z_b0.01        |              0.1083 |                   0.0069 |                 69.1637 |
| base  | Recon-VulScan           |     44 | z_b0.05        |              0.2854 |                   0.0355 |                355.3948 |
| base  | Recon-VulScan           |     44 | pc_b0.01       |              0.1083 |                   0.0055 |                 55.3309 |
| base  | Recon-VulScan           |     44 | pc_b0.05       |              0.3287 |                   0.0330 |                330.3894 |
| F2    | Recon-VulScan           |     44 | raw_b0.01      |              0.1496 |                   0.0059 |                 59.0551 |
| F2    | Recon-VulScan           |     44 | raw_b0.05      |              0.3051 |                   0.0271 |                270.8023 |
| F2    | Recon-VulScan           |     44 | z_b0.01        |              0.1732 |                   0.0048 |                 47.8825 |
| F2    | Recon-VulScan           |     44 | z_b0.05        |              0.3583 |                   0.0278 |                278.2507 |
| F2    | Recon-VulScan           |     44 | pc_b0.01       |              0.1693 |                   0.0046 |                 45.7544 |
| F2    | Recon-VulScan           |     44 | pc_b0.05       |              0.3602 |                   0.0193 |                193.1262 |
| G     | Recon-VulScan           |     44 | raw_b0.01      |              0.1457 |                   0.0038 |                 37.7740 |
| G     | Recon-VulScan           |     44 | raw_b0.05      |              0.2382 |                   0.0147 |                146.8398 |
| G     | Recon-VulScan           |     44 | z_b0.01        |              0.1476 |                   0.0030 |                 30.3256 |
| G     | Recon-VulScan           |     44 | z_b0.05        |              0.2697 |                   0.0153 |                153.2241 |
| G     | Recon-VulScan           |     44 | pc_b0.01       |              0.1831 |                   0.0028 |                 28.1975 |
| G     | Recon-VulScan           |     44 | pc_b0.05       |              0.4705 |                   0.0132 |                131.9430 |
| N     | Recon-VulScan           |     44 | raw_b0.01      |              0.1260 |                   0.0037 |                 36.7099 |
| N     | Recon-VulScan           |     44 | raw_b0.05      |              0.3071 |                   0.0277 |                277.1866 |
| N     | Recon-VulScan           |     44 | z_b0.01        |              0.1398 |                   0.0039 |                 39.3701 |
| N     | Recon-VulScan           |     44 | z_b0.05        |              0.3189 |                   0.0283 |                282.5069 |
| N     | Recon-VulScan           |     44 | pc_b0.01       |              0.2047 |                   0.0034 |                 34.0498 |
| N     | Recon-VulScan           |     44 | pc_b0.05       |              0.3898 |                   0.0222 |                222.3877 |
| P     | Recon-VulScan           |     44 | raw_b0.01      |              0.1417 |                   0.0032 |                 32.4537 |
| P     | Recon-VulScan           |     44 | raw_b0.05      |              0.2638 |                   0.0150 |                150.0319 |
| P     | Recon-VulScan           |     44 | z_b0.01        |              0.1437 |                   0.0031 |                 31.3897 |
| P     | Recon-VulScan           |     44 | z_b0.05        |              0.2579 |                   0.0152 |                151.6280 |
| P     | Recon-VulScan           |     44 | pc_b0.01       |              0.1673 |                   0.0030 |                 29.7936 |
| P     | Recon-VulScan           |     44 | pc_b0.05       |              0.4843 |                   0.0120 |                119.7063 |
| base  | Recon-VulScan           |     45 | raw_b0.01      |              0.2008 |                   0.0041 |                 41.4982 |
| base  | Recon-VulScan           |     45 | raw_b0.05      |              0.2402 |                   0.0220 |                219.7276 |
| base  | Recon-VulScan           |     45 | z_b0.01        |              0.1732 |                   0.0041 |                 40.9662 |
| base  | Recon-VulScan           |     45 | z_b0.05        |              0.2480 |                   0.0219 |                219.1956 |
| base  | Recon-VulScan           |     45 | pc_b0.01       |              0.2992 |                   0.0026 |                 25.5373 |
| base  | Recon-VulScan           |     45 | pc_b0.05       |              0.4252 |                   0.0194 |                193.6582 |
| F2    | Recon-VulScan           |     45 | raw_b0.01      |              0.0925 |                   0.0019 |                 19.1530 |
| F2    | Recon-VulScan           |     45 | raw_b0.05      |              0.2402 |                   0.0206 |                206.4269 |
| F2    | Recon-VulScan           |     45 | z_b0.01        |              0.0531 |                   0.0018 |                 17.5569 |
| F2    | Recon-VulScan           |     45 | z_b0.05        |              0.2067 |                   0.0201 |                200.5746 |
| F2    | Recon-VulScan           |     45 | pc_b0.01       |              0.2461 |                   0.0018 |                 18.0890 |
| F2    | Recon-VulScan           |     45 | pc_b0.05       |              0.5472 |                   0.0133 |                133.0070 |
| G     | Recon-VulScan           |     45 | raw_b0.01      |              0.1831 |                   0.0028 |                 28.1975 |
| G     | Recon-VulScan           |     45 | raw_b0.05      |              0.2500 |                   0.0182 |                182.4856 |
| G     | Recon-VulScan           |     45 | z_b0.01        |              0.1890 |                   0.0034 |                 34.0498 |
| G     | Recon-VulScan           |     45 | z_b0.05        |              0.2638 |                   0.0174 |                173.9732 |
| G     | Recon-VulScan           |     45 | pc_b0.01       |              0.4370 |                   0.0013 |                 13.3007 |
| G     | Recon-VulScan           |     45 | pc_b0.05       |              0.7402 |                   0.0095 |                 95.2330 |
| N     | Recon-VulScan           |     45 | raw_b0.01      |              0.1850 |                   0.0047 |                 46.8185 |
| N     | Recon-VulScan           |     45 | raw_b0.05      |              0.2539 |                   0.0239 |                238.8806 |
| N     | Recon-VulScan           |     45 | z_b0.01        |              0.1890 |                   0.0045 |                 45.2224 |
| N     | Recon-VulScan           |     45 | z_b0.05        |              0.2618 |                   0.0238 |                237.8166 |
| N     | Recon-VulScan           |     45 | pc_b0.01       |              0.2933 |                   0.0026 |                 26.0694 |
| N     | Recon-VulScan           |     45 | pc_b0.05       |              0.4075 |                   0.0183 |                183.0177 |
| P     | Recon-VulScan           |     45 | raw_b0.01      |              0.1555 |                   0.0015 |                 15.4288 |
| P     | Recon-VulScan           |     45 | raw_b0.05      |              0.3110 |                   0.0114 |                114.3860 |
| P     | Recon-VulScan           |     45 | z_b0.01        |              0.1614 |                   0.0012 |                 12.2366 |
| P     | Recon-VulScan           |     45 | z_b0.05        |              0.2933 |                   0.0131 |                130.8789 |
| P     | Recon-VulScan           |     45 | pc_b0.01       |              0.1496 |                   0.0015 |                 15.4288 |
| P     | Recon-VulScan           |     45 | pc_b0.05       |              0.7894 |                   0.0092 |                 91.5088 |
| base  | Recon-VulScan           |     46 | raw_b0.01      |              0.2047 |                   0.0041 |                 41.4982 |
| base  | Recon-VulScan           |     46 | raw_b0.05      |              0.3169 |                   0.0297 |                296.8717 |
| base  | Recon-VulScan           |     46 | z_b0.01        |              0.1673 |                   0.0037 |                 36.7099 |
| base  | Recon-VulScan           |     46 | z_b0.05        |              0.3366 |                   0.0305 |                305.3841 |
| base  | Recon-VulScan           |     46 | pc_b0.01       |              0.2894 |                   0.0024 |                 24.4733 |
| base  | Recon-VulScan           |     46 | pc_b0.05       |              0.4803 |                   0.0250 |                249.5212 |
| F2    | Recon-VulScan           |     46 | raw_b0.01      |              0.2244 |                   0.0036 |                 36.1779 |
| F2    | Recon-VulScan           |     46 | raw_b0.05      |              0.3504 |                   0.0254 |                253.7774 |
| F2    | Recon-VulScan           |     46 | z_b0.01        |              0.2165 |                   0.0037 |                 37.2420 |
| F2    | Recon-VulScan           |     46 | z_b0.05        |              0.3819 |                   0.0240 |                239.9447 |
| F2    | Recon-VulScan           |     46 | pc_b0.01       |              0.2992 |                   0.0021 |                 20.7491 |
| F2    | Recon-VulScan           |     46 | pc_b0.05       |              0.4803 |                   0.0186 |                185.6778 |
| G     | Recon-VulScan           |     46 | raw_b0.01      |              0.1575 |                   0.0023 |                 23.4092 |
| G     | Recon-VulScan           |     46 | raw_b0.05      |              0.3425 |                   0.0290 |                290.4873 |
| G     | Recon-VulScan           |     46 | z_b0.01        |              0.1476 |                   0.0027 |                 26.6014 |
| G     | Recon-VulScan           |     46 | z_b0.05        |              0.3701 |                   0.0370 |                370.2916 |
| G     | Recon-VulScan           |     46 | pc_b0.01       |              0.1772 |                   0.0015 |                 14.8968 |
| G     | Recon-VulScan           |     46 | pc_b0.05       |              0.5492 |                   0.0113 |                112.7900 |
| N     | Recon-VulScan           |     46 | raw_b0.01      |              0.2382 |                   0.0032 |                 31.9217 |
| N     | Recon-VulScan           |     46 | raw_b0.05      |              0.3799 |                   0.0238 |                238.3486 |
| N     | Recon-VulScan           |     46 | z_b0.01        |              0.1772 |                   0.0041 |                 41.4982 |
| N     | Recon-VulScan           |     46 | z_b0.05        |              0.3091 |                   0.0225 |                224.5159 |
| N     | Recon-VulScan           |     46 | pc_b0.01       |              0.3327 |                   0.0021 |                 21.2811 |
| N     | Recon-VulScan           |     46 | pc_b0.05       |              0.6870 |                   0.0182 |                181.9536 |
| P     | Recon-VulScan           |     46 | raw_b0.01      |              0.1555 |                   0.0023 |                 23.4092 |
| P     | Recon-VulScan           |     46 | raw_b0.05      |              0.3681 |                   0.0171 |                170.7810 |
| P     | Recon-VulScan           |     46 | z_b0.01        |              0.1575 |                   0.0024 |                 24.4733 |
| P     | Recon-VulScan           |     46 | z_b0.05        |              0.3602 |                   0.0220 |                219.7276 |
| P     | Recon-VulScan           |     46 | pc_b0.01       |              0.1457 |                   0.0012 |                 11.7046 |
| P     | Recon-VulScan           |     46 | pc_b0.05       |              0.6201 |                   0.0104 |                104.2775 |
| base  | TCP_IP-DoS-UDP          |     42 | raw_b0.01      |              0.0000 |                   0.0069 |                 68.6316 |
| base  | TCP_IP-DoS-UDP          |     42 | raw_b0.05      |              0.0000 |                   0.0335 |                335.1777 |
| base  | TCP_IP-DoS-UDP          |     42 | z_b0.01        |              0.0749 |                   0.0065 |                 65.4395 |
| base  | TCP_IP-DoS-UDP          |     42 | z_b0.05        |              0.3050 |                   0.0322 |                322.4090 |
| base  | TCP_IP-DoS-UDP          |     42 | pc_b0.01       |              0.0000 |                   0.0082 |                 81.9323 |
| base  | TCP_IP-DoS-UDP          |     42 | pc_b0.05       |              0.0000 |                   0.0322 |                321.8770 |
| F2    | TCP_IP-DoS-UDP          |     42 | raw_b0.01      |              0.0000 |                   0.0031 |                 30.8576 |
| F2    | TCP_IP-DoS-UDP          |     42 | raw_b0.05      |              0.0001 |                   0.0144 |                143.6476 |
| F2    | TCP_IP-DoS-UDP          |     42 | z_b0.01        |              0.9990 |                   0.0030 |                 29.7936 |
| F2    | TCP_IP-DoS-UDP          |     42 | z_b0.05        |              0.9994 |                   0.0134 |                133.5391 |
| F2    | TCP_IP-DoS-UDP          |     42 | pc_b0.01       |              0.0000 |                   0.0020 |                 20.2171 |
| F2    | TCP_IP-DoS-UDP          |     42 | pc_b0.05       |              0.0000 |                   0.0093 |                 92.5729 |
| G     | TCP_IP-DoS-UDP          |     42 | raw_b0.01      |              0.0000 |                   0.0022 |                 22.3452 |
| G     | TCP_IP-DoS-UDP          |     42 | raw_b0.05      |              0.0000 |                   0.0174 |                173.9732 |
| G     | TCP_IP-DoS-UDP          |     42 | z_b0.01        |              0.0070 |                   0.0027 |                 26.6014 |
| G     | TCP_IP-DoS-UDP          |     42 | z_b0.05        |              0.0123 |                   0.0176 |                176.1013 |
| G     | TCP_IP-DoS-UDP          |     42 | pc_b0.01       |              0.0000 |                   0.0010 |                  9.5765 |
| G     | TCP_IP-DoS-UDP          |     42 | pc_b0.05       |              0.0000 |                   0.0134 |                133.5391 |
| N     | TCP_IP-DoS-UDP          |     42 | raw_b0.01      |              0.0000 |                   0.0053 |                 52.6708 |
| N     | TCP_IP-DoS-UDP          |     42 | raw_b0.05      |              0.0000 |                   0.0311 |                310.7044 |
| N     | TCP_IP-DoS-UDP          |     42 | z_b0.01        |              0.0119 |                   0.0053 |                 52.6708 |
| N     | TCP_IP-DoS-UDP          |     42 | z_b0.05        |              0.0309 |                   0.0286 |                286.2311 |
| N     | TCP_IP-DoS-UDP          |     42 | pc_b0.01       |              0.0000 |                   0.0041 |                 41.4982 |
| N     | TCP_IP-DoS-UDP          |     42 | pc_b0.05       |              0.0000 |                   0.0299 |                298.9998 |
| P     | TCP_IP-DoS-UDP          |     42 | raw_b0.01      |              0.0000 |                   0.0023 |                 22.8772 |
| P     | TCP_IP-DoS-UDP          |     42 | raw_b0.05      |              0.0000 |                   0.0147 |                147.3718 |
| P     | TCP_IP-DoS-UDP          |     42 | z_b0.01        |              0.0041 |                   0.0040 |                 40.4341 |
| P     | TCP_IP-DoS-UDP          |     42 | z_b0.05        |              0.0096 |                   0.0158 |                158.0123 |
| P     | TCP_IP-DoS-UDP          |     42 | pc_b0.01       |              0.0000 |                   0.0006 |                  6.3843 |
| P     | TCP_IP-DoS-UDP          |     42 | pc_b0.05       |              0.0000 |                   0.0127 |                126.6227 |
| base  | TCP_IP-DoS-UDP          |     43 | raw_b0.01      |              0.0000 |                   0.0065 |                 64.9074 |
| base  | TCP_IP-DoS-UDP          |     43 | raw_b0.05      |              0.0000 |                   0.0363 |                362.8432 |
| base  | TCP_IP-DoS-UDP          |     43 | z_b0.01        |              0.0002 |                   0.0053 |                 52.6708 |
| base  | TCP_IP-DoS-UDP          |     43 | z_b0.05        |              0.0006 |                   0.0342 |                341.5620 |
| base  | TCP_IP-DoS-UDP          |     43 | pc_b0.01       |              0.0000 |                   0.0059 |                 58.5231 |
| base  | TCP_IP-DoS-UDP          |     43 | pc_b0.05       |              0.0000 |                   0.0334 |                334.1136 |
| F2    | TCP_IP-DoS-UDP          |     43 | raw_b0.01      |              0.0001 |                   0.0052 |                 52.1388 |
| F2    | TCP_IP-DoS-UDP          |     43 | raw_b0.05      |              0.0002 |                   0.0280 |                279.8468 |
| F2    | TCP_IP-DoS-UDP          |     43 | z_b0.01        |              0.3452 |                   0.0050 |                 50.0106 |
| F2    | TCP_IP-DoS-UDP          |     43 | z_b0.05        |              0.4430 |                   0.0268 |                268.1422 |
| F2    | TCP_IP-DoS-UDP          |     43 | pc_b0.01       |              0.0000 |                   0.0024 |                 23.9413 |
| F2    | TCP_IP-DoS-UDP          |     43 | pc_b0.05       |              0.0000 |                   0.0219 |                219.1956 |
| G     | TCP_IP-DoS-UDP          |     43 | raw_b0.01      |              0.0000 |                   0.0044 |                 43.6263 |
| G     | TCP_IP-DoS-UDP          |     43 | raw_b0.05      |              0.0000 |                   0.0232 |                231.9642 |
| G     | TCP_IP-DoS-UDP          |     43 | z_b0.01        |              0.0007 |                   0.0045 |                 45.2224 |
| G     | TCP_IP-DoS-UDP          |     43 | z_b0.05        |              0.0014 |                   0.0217 |                216.5354 |
| G     | TCP_IP-DoS-UDP          |     43 | pc_b0.01       |              0.0000 |                   0.0039 |                 38.8381 |
| G     | TCP_IP-DoS-UDP          |     43 | pc_b0.05       |              0.0000 |                   0.0152 |                151.6280 |
| N     | TCP_IP-DoS-UDP          |     43 | raw_b0.01      |              0.0000 |                   0.0057 |                 57.4590 |
| N     | TCP_IP-DoS-UDP          |     43 | raw_b0.05      |              0.0000 |                   0.0308 |                307.5122 |
| N     | TCP_IP-DoS-UDP          |     43 | z_b0.01        |              0.0006 |                   0.0059 |                 58.5231 |
| N     | TCP_IP-DoS-UDP          |     43 | z_b0.05        |              0.0010 |                   0.0309 |                308.5763 |
| N     | TCP_IP-DoS-UDP          |     43 | pc_b0.01       |              0.0000 |                   0.0052 |                 52.1388 |
| N     | TCP_IP-DoS-UDP          |     43 | pc_b0.05       |              0.0000 |                   0.0284 |                284.1030 |
| P     | TCP_IP-DoS-UDP          |     43 | raw_b0.01      |              0.0000 |                   0.0013 |                 12.7687 |
| P     | TCP_IP-DoS-UDP          |     43 | raw_b0.05      |              0.0000 |                   0.0123 |                122.8985 |
| P     | TCP_IP-DoS-UDP          |     43 | z_b0.01        |              0.0004 |                   0.0017 |                 17.0249 |
| P     | TCP_IP-DoS-UDP          |     43 | z_b0.05        |              0.0013 |                   0.0142 |                141.5195 |
| P     | TCP_IP-DoS-UDP          |     43 | pc_b0.01       |              0.0000 |                   0.0009 |                  8.5124 |
| P     | TCP_IP-DoS-UDP          |     43 | pc_b0.05       |              0.0000 |                   0.0056 |                 56.3950 |
| base  | TCP_IP-DoS-UDP          |     44 | raw_b0.01      |              0.0000 |                   0.0056 |                 55.8629 |
| base  | TCP_IP-DoS-UDP          |     44 | raw_b0.05      |              0.0001 |                   0.0298 |                297.9357 |
| base  | TCP_IP-DoS-UDP          |     44 | z_b0.01        |              0.0003 |                   0.0060 |                 59.5871 |
| base  | TCP_IP-DoS-UDP          |     44 | z_b0.05        |              0.0006 |                   0.0289 |                289.4233 |
| base  | TCP_IP-DoS-UDP          |     44 | pc_b0.01       |              0.0000 |                   0.0031 |                 31.3897 |
| base  | TCP_IP-DoS-UDP          |     44 | pc_b0.05       |              0.0000 |                   0.0262 |                262.2898 |
| F2    | TCP_IP-DoS-UDP          |     44 | raw_b0.01      |              0.0001 |                   0.0071 |                 71.2918 |
| F2    | TCP_IP-DoS-UDP          |     44 | raw_b0.05      |              0.0001 |                   0.0234 |                233.5603 |
| F2    | TCP_IP-DoS-UDP          |     44 | z_b0.01        |              0.6304 |                   0.0074 |                 73.9519 |
| F2    | TCP_IP-DoS-UDP          |     44 | z_b0.05        |              0.8583 |                   0.0227 |                227.1760 |
| F2    | TCP_IP-DoS-UDP          |     44 | pc_b0.01       |              0.0000 |                   0.0031 |                 31.3897 |
| F2    | TCP_IP-DoS-UDP          |     44 | pc_b0.05       |              0.0000 |                   0.0135 |                135.1351 |
| G     | TCP_IP-DoS-UDP          |     44 | raw_b0.01      |              0.0000 |                   0.0039 |                 39.3701 |
| G     | TCP_IP-DoS-UDP          |     44 | raw_b0.05      |              0.0000 |                   0.0169 |                168.6529 |
| G     | TCP_IP-DoS-UDP          |     44 | z_b0.01        |              0.0002 |                   0.0036 |                 35.6459 |
| G     | TCP_IP-DoS-UDP          |     44 | z_b0.05        |              0.0003 |                   0.0151 |                150.5639 |
| G     | TCP_IP-DoS-UDP          |     44 | pc_b0.01       |              0.0000 |                   0.0027 |                 26.6014 |
| G     | TCP_IP-DoS-UDP          |     44 | pc_b0.05       |              0.0000 |                   0.0208 |                208.0230 |
| N     | TCP_IP-DoS-UDP          |     44 | raw_b0.01      |              0.0001 |                   0.0060 |                 60.1192 |
| N     | TCP_IP-DoS-UDP          |     44 | raw_b0.05      |              0.0001 |                   0.0294 |                293.6795 |
| N     | TCP_IP-DoS-UDP          |     44 | z_b0.01        |              0.0003 |                   0.0062 |                 62.2473 |
| N     | TCP_IP-DoS-UDP          |     44 | z_b0.05        |              0.0005 |                   0.0288 |                288.3592 |
| N     | TCP_IP-DoS-UDP          |     44 | pc_b0.01       |              0.0000 |                   0.0036 |                 36.1779 |
| N     | TCP_IP-DoS-UDP          |     44 | pc_b0.05       |              0.0000 |                   0.0285 |                285.1671 |
| P     | TCP_IP-DoS-UDP          |     44 | raw_b0.01      |              0.0000 |                   0.0022 |                 22.3452 |
| P     | TCP_IP-DoS-UDP          |     44 | raw_b0.05      |              0.0000 |                   0.0271 |                270.8023 |
| P     | TCP_IP-DoS-UDP          |     44 | z_b0.01        |              0.0003 |                   0.0021 |                 20.7491 |
| P     | TCP_IP-DoS-UDP          |     44 | z_b0.05        |              0.0010 |                   0.0254 |                253.7774 |
| P     | TCP_IP-DoS-UDP          |     44 | pc_b0.01       |              0.0000 |                   0.0018 |                 17.5569 |
| P     | TCP_IP-DoS-UDP          |     44 | pc_b0.05       |              0.0000 |                   0.0152 |                152.1600 |
| base  | TCP_IP-DoS-UDP          |     45 | raw_b0.01      |              0.0000 |                   0.0017 |                 17.0249 |
| base  | TCP_IP-DoS-UDP          |     45 | raw_b0.05      |              0.0001 |                   0.0193 |                193.1262 |
| base  | TCP_IP-DoS-UDP          |     45 | z_b0.01        |              0.0005 |                   0.0018 |                 18.0890 |
| base  | TCP_IP-DoS-UDP          |     45 | z_b0.05        |              0.0081 |                   0.0180 |                179.8255 |
| base  | TCP_IP-DoS-UDP          |     45 | pc_b0.01       |              0.0000 |                   0.0012 |                 12.2366 |
| base  | TCP_IP-DoS-UDP          |     45 | pc_b0.05       |              0.0000 |                   0.0128 |                128.2188 |
| F2    | TCP_IP-DoS-UDP          |     45 | raw_b0.01      |              0.0000 |                   0.0030 |                 30.3256 |
| F2    | TCP_IP-DoS-UDP          |     45 | raw_b0.05      |              0.0000 |                   0.0180 |                179.8255 |
| F2    | TCP_IP-DoS-UDP          |     45 | z_b0.01        |              0.0031 |                   0.0037 |                 36.7099 |
| F2    | TCP_IP-DoS-UDP          |     45 | z_b0.05        |              0.0073 |                   0.0161 |                160.6725 |
| F2    | TCP_IP-DoS-UDP          |     45 | pc_b0.01       |              0.0000 |                   0.0031 |                 31.3897 |
| F2    | TCP_IP-DoS-UDP          |     45 | pc_b0.05       |              0.0000 |                   0.0146 |                146.3077 |
| G     | TCP_IP-DoS-UDP          |     45 | raw_b0.01      |              0.0000 |                   0.0036 |                 36.1779 |
| G     | TCP_IP-DoS-UDP          |     45 | raw_b0.05      |              0.0000 |                   0.0171 |                170.7810 |
| G     | TCP_IP-DoS-UDP          |     45 | z_b0.01        |              0.0004 |                   0.0038 |                 37.7740 |
| G     | TCP_IP-DoS-UDP          |     45 | z_b0.05        |              0.0041 |                   0.0171 |                171.3130 |
| G     | TCP_IP-DoS-UDP          |     45 | pc_b0.01       |              0.0000 |                   0.0037 |                 37.2420 |
| G     | TCP_IP-DoS-UDP          |     45 | pc_b0.05       |              0.0000 |                   0.0167 |                167.0568 |
| N     | TCP_IP-DoS-UDP          |     45 | raw_b0.01      |              0.0000 |                   0.0022 |                 21.8132 |
| N     | TCP_IP-DoS-UDP          |     45 | raw_b0.05      |              0.0001 |                   0.0172 |                171.8451 |
| N     | TCP_IP-DoS-UDP          |     45 | z_b0.01        |              0.0007 |                   0.0027 |                 27.1334 |
| N     | TCP_IP-DoS-UDP          |     45 | z_b0.05        |              0.0063 |                   0.0171 |                171.3130 |
| N     | TCP_IP-DoS-UDP          |     45 | pc_b0.01       |              0.0000 |                   0.0019 |                 18.6210 |
| N     | TCP_IP-DoS-UDP          |     45 | pc_b0.05       |              0.0000 |                   0.0139 |                138.8593 |
| P     | TCP_IP-DoS-UDP          |     45 | raw_b0.01      |              0.0000 |                   0.0054 |                 53.7348 |
| P     | TCP_IP-DoS-UDP          |     45 | raw_b0.05      |              0.0000 |                   0.0261 |                261.2258 |
| P     | TCP_IP-DoS-UDP          |     45 | z_b0.01        |              0.0006 |                   0.0060 |                 59.5871 |
| P     | TCP_IP-DoS-UDP          |     45 | z_b0.05        |              0.0040 |                   0.0260 |                260.1617 |
| P     | TCP_IP-DoS-UDP          |     45 | pc_b0.01       |              0.0000 |                   0.0038 |                 37.7740 |
| P     | TCP_IP-DoS-UDP          |     45 | pc_b0.05       |              0.0000 |                   0.0166 |                165.9928 |
| base  | TCP_IP-DoS-UDP          |     46 | raw_b0.01      |              0.0000 |                   0.0052 |                 52.1388 |
| base  | TCP_IP-DoS-UDP          |     46 | raw_b0.05      |              0.0000 |                   0.0407 |                407.0015 |
| base  | TCP_IP-DoS-UDP          |     46 | z_b0.01        |              0.0002 |                   0.0033 |                 32.9857 |
| base  | TCP_IP-DoS-UDP          |     46 | z_b0.05        |              0.0003 |                   0.0325 |                325.0692 |
| base  | TCP_IP-DoS-UDP          |     46 | pc_b0.01       |              0.0000 |                   0.0045 |                 45.2224 |
| base  | TCP_IP-DoS-UDP          |     46 | pc_b0.05       |              0.0000 |                   0.0274 |                273.9945 |
| F2    | TCP_IP-DoS-UDP          |     46 | raw_b0.01      |              0.0000 |                   0.0054 |                 54.2669 |
| F2    | TCP_IP-DoS-UDP          |     46 | raw_b0.05      |              0.0000 |                   0.0248 |                248.4571 |
| F2    | TCP_IP-DoS-UDP          |     46 | z_b0.01        |              0.0174 |                   0.0030 |                 30.3256 |
| F2    | TCP_IP-DoS-UDP          |     46 | z_b0.05        |              0.0357 |                   0.0242 |                242.0728 |
| F2    | TCP_IP-DoS-UDP          |     46 | pc_b0.01       |              0.0000 |                   0.0024 |                 24.4733 |
| F2    | TCP_IP-DoS-UDP          |     46 | pc_b0.05       |              0.0000 |                   0.0221 |                220.7917 |
| G     | TCP_IP-DoS-UDP          |     46 | raw_b0.01      |              0.0000 |                   0.0051 |                 50.5427 |
| G     | TCP_IP-DoS-UDP          |     46 | raw_b0.05      |              0.0000 |                   0.0178 |                178.2294 |
| G     | TCP_IP-DoS-UDP          |     46 | z_b0.01        |              0.0006 |                   0.0051 |                 51.0747 |
| G     | TCP_IP-DoS-UDP          |     46 | z_b0.05        |              0.0011 |                   0.0165 |                165.4607 |
| G     | TCP_IP-DoS-UDP          |     46 | pc_b0.01       |              0.0000 |                   0.0016 |                 16.4929 |
| G     | TCP_IP-DoS-UDP          |     46 | pc_b0.05       |              0.0000 |                   0.0099 |                 99.4893 |
| N     | TCP_IP-DoS-UDP          |     46 | raw_b0.01      |              0.0000 |                   0.0057 |                 57.4590 |
| N     | TCP_IP-DoS-UDP          |     46 | raw_b0.05      |              0.0000 |                   0.0308 |                307.5122 |
| N     | TCP_IP-DoS-UDP          |     46 | z_b0.01        |              0.0002 |                   0.0040 |                 39.9021 |
| N     | TCP_IP-DoS-UDP          |     46 | z_b0.05        |              0.0003 |                   0.0309 |                308.5763 |
| N     | TCP_IP-DoS-UDP          |     46 | pc_b0.01       |              0.0000 |                   0.0037 |                 36.7099 |
| N     | TCP_IP-DoS-UDP          |     46 | pc_b0.05       |              0.0000 |                   0.0283 |                283.0389 |
| P     | TCP_IP-DoS-UDP          |     46 | raw_b0.01      |              0.0000 |                   0.0028 |                 28.1975 |
| P     | TCP_IP-DoS-UDP          |     46 | raw_b0.05      |              0.0000 |                   0.0123 |                123.4305 |
| P     | TCP_IP-DoS-UDP          |     46 | z_b0.01        |              0.0006 |                   0.0029 |                 28.7295 |
| P     | TCP_IP-DoS-UDP          |     46 | z_b0.05        |              0.0013 |                   0.0145 |                145.2437 |
| P     | TCP_IP-DoS-UDP          |     46 | pc_b0.01       |              0.0000 |                   0.0019 |                 19.1530 |
| P     | TCP_IP-DoS-UDP          |     46 | pc_b0.05       |              0.0000 |                   0.0071 |                 70.7597 |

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

- H5: {'n_runs': 200, 'spearman': -0.8093402316228391, 'lo': -0.8698101204942826, 'hi': -0.7277601264956034, 'verdict': 'SUPPORTED'}
- H6: {'arm': 'G', 'n_seeds': 5, 'mean': 0.11358278655925083, 'lo': -0.07997425110125762, 'hi': 0.3670257750567121, 'benign_test_alert_rate': 0.0033783783783783786, 'alert_within_2x_budget': True, 'verdict': 'INCONCLUSIVE'}
