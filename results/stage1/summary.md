# Paper 8 Stage 1: decomposition of the energy-score failure

Generated 2026-11-30 21:11:08 by `p8_01_stage1_decompose.py`; 75 runs; rules fixed in `Paper8-Plan_v6_two_part_failure.md` before this run. CPU only; scores exported by the earlier study.

## Sibling classes (rule: TRACE-MoE base, held-out windows, summed over seeds)

- ARP_Spoofing -> **Benign** (0.590)
- Recon-VulScan -> **Benign** (0.381)
- MQTT-Malformed_Data -> **Benign** (0.483)
- TCP_IP-DoS-UDP -> **TCP_IP-DDoS-UDP** (1.000)
- MQTT-DDoS-Publish_Flood -> **MQTT-DoS-Publish_Flood** (0.985)

## Hypotheses (floods pooled; TRACE-MoE primary)

| H | model | quantity | mean | 95% CI | seeds in direction | verdict |
|---|---|---|---|---|---|---|
| H1 | trace_moe | A_pool_z - A_pool_raw (floods) | 0.3139 | [0.1549, 0.4878] | 5/5 | SUPPORTED |
| H2 | trace_moe | A_sib_raw (floods) | 0.6268 | [0.4640, 0.7847] | 2/5 | INCONCLUSIVE |
| H1 | transformer | A_pool_z - A_pool_raw (floods) | 0.0002 | [-0.0837, 0.0862] | 2/5 | INCONCLUSIVE |
| H2 | transformer | A_sib_raw (floods) | 0.4228 | [0.3090, 0.5657] | 4/5 | SUPPORTED |
| H1 | bilstm_dnn | A_pool_z - A_pool_raw (floods) | 0.2573 | [0.1929, 0.3098] | 5/5 | SUPPORTED |
| H2 | bilstm_dnn | A_sib_raw (floods) | 0.8003 | [0.7851, 0.8152] | 0/5 | NOT SUPPORTED |

## Components per model and attack (mean over 5 seeds, 95% CI)

| model | attack | sibling | A_pool_raw | A_pool_z | part A effect | A_sib_raw | absorbed |
|---|---|---|---|---|---|---|---|
| trace_moe | ARP_Spoofing | Benign | 0.9658 [0.9367, 0.9855] | 0.7649 [0.6619, 0.8716] | -0.2009 | 0.6196 [0.4335, 0.7960] | 0.5898 |
| trace_moe | Recon-VulScan | Benign | 0.9692 [0.9574, 0.9782] | 0.6581 [0.6106, 0.7159] | -0.3111 | 0.4896 [0.4308, 0.5533] | 0.3807 |
| trace_moe | MQTT-Malformed_Data | Benign | 0.9810 [0.9746, 0.9856] | 0.7893 [0.7387, 0.8370] | -0.1917 | 0.7098 [0.6455, 0.7769] | 0.4833 |
| trace_moe | TCP_IP-DoS-UDP | TCP_IP-DDoS-UDP | 0.3139 [0.1412, 0.5382] | 0.6802 [0.3882, 0.9723] | 0.3664 | 0.6548 [0.3435, 0.9661] | 0.9999 |
| trace_moe | MQTT-DDoS-Publish_Flood | MQTT-DoS-Publish_Flood | 0.3256 [0.2169, 0.4343] | 0.5870 [0.4962, 0.6870] | 0.2614 | 0.5988 [0.5827, 0.6121] | 0.9852 |
| transformer | ARP_Spoofing | Benign | 0.9821 [0.9769, 0.9868] | 0.8220 [0.7793, 0.8674] | -0.1601 | 0.7905 [0.6989, 0.8742] | 0.5917 |
| transformer | Recon-VulScan | Benign | 0.9743 [0.9691, 0.9787] | 0.5880 [0.5550, 0.6170] | -0.3863 | 0.4943 [0.4220, 0.5666] | 0.3146 |
| transformer | MQTT-Malformed_Data | Benign | 0.9816 [0.9760, 0.9860] | 0.6895 [0.6328, 0.7462] | -0.2921 | 0.5885 [0.5002, 0.6768] | 0.4868 |
| transformer | TCP_IP-DoS-UDP | TCP_IP-DDoS-UDP | 0.6673 [0.5096, 0.7934] | 0.2491 [0.0066, 0.5800] | -0.4182 | 0.2547 [0.0067, 0.5778] | 0.9999 |
| transformer | MQTT-DDoS-Publish_Flood | MQTT-DoS-Publish_Flood | 0.1159 [0.0665, 0.1651] | 0.5344 [0.4575, 0.6105] | 0.4186 | 0.5910 [0.5526, 0.6356] | 0.9840 |
| bilstm_dnn | ARP_Spoofing | Benign | 0.8574 [0.8078, 0.9013] | 0.6178 [0.4562, 0.7282] | -0.2396 | 0.5472 [0.4375, 0.6409] | 0.2349 |
| bilstm_dnn | Recon-VulScan | Benign | 0.7278 [0.6533, 0.8024] | 0.5842 [0.5476, 0.6116] | -0.1436 | 0.5074 [0.4343, 0.5956] | 0.2689 |
| bilstm_dnn | MQTT-Malformed_Data | Benign | 0.9058 [0.8403, 0.9537] | 0.7149 [0.6701, 0.7675] | -0.1909 | 0.6760 [0.6232, 0.7277] | 0.4080 |
| bilstm_dnn | TCP_IP-DoS-UDP | TCP_IP-DDoS-UDP | 0.6650 [0.5220, 0.8080] | 0.9462 [0.8784, 0.9923] | 0.2812 | 0.9809 [0.9718, 0.9895] | 0.9819 |
| bilstm_dnn | MQTT-DDoS-Publish_Flood | MQTT-DoS-Publish_Flood | 0.3341 [0.2239, 0.4727] | 0.5676 [0.5295, 0.6047] | 0.2335 | 0.6197 [0.5958, 0.6408] | 0.8766 |
