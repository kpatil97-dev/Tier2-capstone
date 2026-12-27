# Grounding Pack: Tier-2 Market Expansion Advisor

## 1. Verified Business Facts

| No. | Fact | Verified Value | Source File |
|---|---|---|---|
| 1 | Raw demographic records | 248 | outputs/part_a_results.txt |
| 2 | Duplicate demographic records | 12 | outputs/part_a_results.txt |
| 3 | Cleaned Tier-2 districts | 107 | outputs/part_a_results.txt |
| 4 | Average Tier-2 population growth (%) | 11.3003 | outputs/part_a_results.txt |
| 5 | Average Tier-2 literacy (%) | 75.5271 | outputs/part_a_results.txt |
| 6 | Average Tier-2 internet adoption (%) | 27.3951 | outputs/part_a_results.txt |
| 7 | Top state by population growth | Tamil Nadu | outputs/part_b_results.txt |
| 8 | Internet-income correlation | 0.8077 | outputs/part_b_results.txt |
| 9 | Top-ranked district ID | 1225 | outputs/part_c_results.txt |
| 10 | Top-ranked district score | 1.9207 | outputs/part_c_results.txt |
| 11 | Districts stable under all four weighting scenarios | 6 | outputs/part_c_results.txt |
| 12 | States represented in the top 10 | 5 | outputs/part_c_results.txt |

## 2. Verified Top 10 District Shortlist

| Rank | District ID | District | State | Score |
|---|---|---|---|---|
| 1 | 1225 | Jainagar | West Bengal | 1.9207 |
| 2 | 1130 | Jaigarh | Tamil Nadu | 1.5845 |
| 3 | 1150 | Surnagar | Kerala | 1.5521 |
| 4 | 1146 | Shivgarh | Kerala | 1.3984 |
| 5 | 1123 | Devora | Tamil Nadu | 1.2279 |
| 6 | 1148 | Devganj | Kerala | 1.1946 |
| 7 | 1210 | Bhaur | Odisha | 1.0724 |
| 8 | 1125 | Lakpally | Tamil Nadu | 1.0523 |
| 9 | 1142 | Laknagar | Kerala | 0.9229 |
| 10 | 1167 | Ramwada | Punjab | 0.8868 |

Source: outputs/part_c_top10.csv

## 3. Decision Guidelines

1. Use the base weighted score to rank Tier-2 districts.

2. Prioritise districts that remain in the top 10 under all four weighting scenarios.

3. Treat districts that drop out under alternative weights as borderline candidates.

4. Do not recommend a launch based only on the weighted score; review purchasing power, distribution feasibility and local demand.

5. Treat correlations above 0.70 in absolute value as warnings of potential double counting.

## 4. Guardrails

1. Never invent district names, rankings or scores.

2. Never treat correlation as proof of causation.

3. Never paste personally identifiable information into a cloud assistant.

4. Never make final investment decisions without human approval.

5. Always disclose that the dataset is synthetic.

## 5. Scoring Formula

score = 0.40 × z_growth + 0.30 × z_literacy + 0.30 × z_internet

Per-capita income receives no scoring weight.

The scoring weights are management judgements, not statistically established facts.
