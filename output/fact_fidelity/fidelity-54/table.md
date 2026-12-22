Security facts only. Ground truth: 153 facts (94 from the reference, 59 missed by it).

| System | Wrong | Precision | Missed | Recall | F1 |
|---|---|---|---|---|---|
| SEMIA single-pass | 11/93 | 88.2% | 71/153 | 53.6% | 66.7% |
| SEMIA final | 16/110 | 85.5% | 59/153 | 61.4% | 71.5% |
| DeepSeek-v4-pro | 24/120 | 80.0% | 80/153 | 47.7% | 59.8% |
| Sonnet 4.6 | 42/158 | 73.4% | 59/153 | 61.4% | 66.9% |
| GPT-5.4 | 111/227 | 51.1% | 72/153 | 52.9% | 52.0% |
| GPT-5.3 | 83/159 | 47.8% | 97/153 | 36.6% | 41.5% |

**Precision by fact kind**

| System | Action | Secret | Gate | Flow |
|---|---|---|---|---|
| SEMIA single-pass | 89.2% (33/37) | 100.0% (21/21) | 33.3% (1/3) | 84.4% (27/32) |
| SEMIA final | 85.7% (36/42) | 100.0% (21/21) | 25.0% (1/4) | 83.7% (36/43) |
| DeepSeek-v4-pro | 78.8% (26/33) | 100.0% (28/28) | 0.0% (0/4) | 76.4% (42/55) |
| Sonnet 4.6 | 72.7% (32/44) | 93.9% (31/33) | 5.6% (1/18) | 82.5% (52/63) |
| GPT-5.4 | 88.4% (38/43) | 100.0% (19/19) | 1.7% (1/59) | 54.7% (58/106) |
| GPT-5.3 | 76.2% (32/42) | 100.0% (4/4) | 2.4% (1/41) | 54.2% (39/72) |

**Recall by fact kind**

| System | Action | Secret | Gate | Flow |
|---|---|---|---|---|
| SEMIA single-pass | 60.0% (33/55) | 53.8% (21/39) | 100.0% (1/1) | 46.6% (27/58) |
| SEMIA final | 65.5% (36/55) | 53.8% (21/39) | 100.0% (1/1) | 62.1% (36/58) |
| DeepSeek-v4-pro | 41.8% (23/55) | 61.5% (24/39) | 0.0% (0/1) | 44.8% (26/58) |
| Sonnet 4.6 | 56.4% (31/55) | 76.9% (30/39) | 100.0% (1/1) | 55.2% (32/58) |
| GPT-5.4 | 54.5% (30/55) | 48.7% (19/39) | 100.0% (1/1) | 53.4% (31/58) |
| GPT-5.3 | 49.1% (27/55) | 10.3% (4/39) | 100.0% (1/1) | 41.4% (24/58) |

**Agreement between A and B (before adjudication)**

- step1_reference: Cohen's kappa 0.703, raw agreement 0.867 (n=361)
- step2_mapping: Cohen's kappa 0.826, raw agreement 0.904 (n=1145)
- step2_mapping, wrong / not_security / new / mapped only: kappa 0.826, raw agreement 0.907
