# Part D.2: AI Verification Log

## Purpose

Verify claims made by the guided AI assistant against the project's calculated outputs.

| Claim | AI Value | Verified Value | Source | Verdict |
|---|---|---|---|---|
| Jainagar ranks first | Jainagar | Jainagar | outputs/part_c_top10.csv | supported |
| Rank 1 score is 1.9207 | 1.9207 | 1.9207 | outputs/part_c_top10.csv | supported |
| Jaigarh ranks second | Jaigarh | Jaigarh | outputs/part_c_top10.csv | supported |
| Rank 2 score is 1.5845 | 1.5845 | 1.5845 | outputs/part_c_top10.csv | supported |
| Six districts are stable | 6 | 6 | outputs/part_c_results.txt | supported |
| Internet-income correlation is 0.8077 | 0.8077 | 0.8077 | outputs/part_b_results.txt | supported |
| Ramwada ranks tenth | Ramwada | Ramwada | outputs/part_c_top10.csv | supported |
| Rank 10 score is 0.8868 | 0.8868 | 0.8868 | outputs/part_c_top10.csv | supported |

## Defects and Limitations

### 1. Baseline lacked project grounding

The baseline assistant did not provide the required ten synthetic districts or calculated scores. It requested additional information and suggested external market indicators instead.

### 2. Guided assistant could not identify stable districts

The guided assistant stated that six districts were stable but could not identify them individually.

The verified stable district IDs are: 1123; 1130; 1146; 1148; 1150; 1225.

This limitation arose because the grounding pack contained the stable count but did not include the stable district IDs.

## Baseline Versus Guided Comparison

1. The baseline assistant lacked project-specific data and could not produce the required shortlist.

2. The guided assistant used the grounding pack to provide district rankings, scores and business risks.

3. Grounding improved the answer, but it did not eliminate the need to verify claims and provide complete stability information.

## Accountability

The analyst remains responsible for checking AI outputs before presenting recommendations to leadership.
