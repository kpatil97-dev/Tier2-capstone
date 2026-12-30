# Part D.2: AI Verification Log

## 1. Purpose

This verification log evaluates the AI assistant's
baseline and guided responses for the India Tier-2
Opportunity Map project.

The guided response recorded in agent/run_1.md
was checked against the calculated outputs from
Parts A, B and C.

The purpose is to identify supported claims,
unsupported statements, contradictions and
limitations before presenting recommendations
to the consumer brand's leadership.

## 2. Verification Method

Each numerical claim was compared with the
corresponding committed project output.

The following files were used:

- outputs/part_a_results.txt
- outputs/part_b_results.txt
- outputs/part_c_results.txt
- outputs/part_c_top10.csv

Verdict definitions:

- supported: The claim agrees with the verified output.
- unsupported: The claim cannot be established from
  the available project evidence.
- contradicted: The claim disagrees with the verified output.

## 3. Guided AI Response Verification

| No. | Claim from Guided AI Reply | Verified File and Value | Verdict |
|---|---|---|---|
| 1 | 107 cleaned Tier-2 districts were evaluated. | outputs/part_a_results.txt: districts_Tier_2 = 107 | supported |
| 2 | Jainagar ranks first with a score of 1.9207. | outputs/part_c_top10.csv: Rank 1, Jainagar, 1.9207 | supported |
| 3 | Jaigarh ranks second with a score of 1.5845. | outputs/part_c_top10.csv: Rank 2, Jaigarh, 1.5845 | supported |
| 4 | Surnagar ranks third with a score of 1.5521. | outputs/part_c_top10.csv: Rank 3, Surnagar, 1.5521 | supported |
| 5 | The top ten districts span five states. | outputs/part_c_results.txt: top10_states_distinct = 5 | supported |
| 6 | Six districts remain in the top ten under all four weighting scenarios. | outputs/part_c_results.txt: stable_in_all_four_count = 6 | supported |
| 7 | Four districts are sensitive to alternative weighting scenarios. | outputs/part_c_results.txt: 10 - 6 = 4 | supported |
| 8 | Internet adoption and income have a correlation of 0.8077. | outputs/part_b_results.txt: corr_internet_income = 0.8077 | supported |
| 9 | The raw demographic dataset contains 248 records. | outputs/part_a_results.txt: raw_demographic_rows = 248 | supported |
| 10 | Twelve duplicate demographic records were removed. | outputs/part_a_results.txt: duplicate_rows = 12 | supported |
| 11 | Kerala has four districts in the shortlist. | outputs/part_c_top10.csv: Surnagar, Shivgarh, Devganj, Laknagar = 4 | supported |
| 12 | Tamil Nadu has three districts in the shortlist. | outputs/part_c_top10.csv: Jaigarh, Devora, Lakpally = 3 | supported |
| 13 | Ramwada ranks tenth with a score of 0.8868. | outputs/part_c_top10.csv: Rank 10, Ramwada, 0.8868 | supported |

All thirteen checked numerical and ranking claims
agree with the project's calculated outputs.

## 4. Verification of Stable Districts

The guided AI assistant correctly reported that
six districts were stable under all four weighting
scenarios.

However, it could not identify those six districts
individually because the original grounding pack
contained the stable count but not their IDs.

The verified stable district IDs are:

1123; 1130; 1146; 1148; 1150; 1225

Source: outputs/part_c_results.txt

The corresponding districts are:

| District ID | District | State |
|---|---|---|
| 1123 | Devora | Tamil Nadu |
| 1130 | Jaigarh | Tamil Nadu |
| 1146 | Shivgarh | Kerala |
| 1148 | Devganj | Kerala |
| 1150 | Surnagar | Kerala |
| 1225 | Jainagar | West Bengal |

Source: outputs/part_c_top10.csv

The remaining four base-shortlisted districts are:

| District ID | District | State |
|---|---|---|
| 1210 | Bhaur | Odisha |
| 1125 | Lakpally | Tamil Nadu |
| 1142 | Laknagar | Kerala |
| 1167 | Ramwada | Punjab |

These four are borderline because they do not
remain in the top ten under every tested weighting.

## 5. Defects and Limitations Identified

### Defect 1: Baseline response lacked project grounding

The baseline assistant did not provide the required
ten synthetic districts or their calculated scores.

Instead, it requested the brand's product category
and geographic scope and suggested external
market indicators.

This response did not answer the project's specific
decision question.

The baseline assistant was not given the synthetic
dataset, so this is a limitation of the ungrounded
response rather than evidence of a fabricated number.

### Defect 2: Guided response could not identify stable districts

The guided assistant correctly reported that six
districts were stable but could not name them.

This prevented leadership from immediately identifying
which districts should receive priority for further
commercial assessment.

The original grounding pack included:

Districts stable under all four weighting scenarios = 6

But it omitted:

stable_in_all_four_ids =
1123; 1130; 1146; 1148; 1150; 1225

The missing information explains the incomplete answer.

This was a grounding-pack limitation, not an incorrect
calculation by the assistant.

### Limitation 3: Ranking stability is not commercial safety

The guided assistant recommended prioritising
ranking-stable districts.

This is reasonable for analytical screening.

However, stability under four weighting scenarios
does not establish actual consumer demand,
distribution feasibility or profitability.

These commercial factors were not measured
by the synthetic dataset.

Therefore, the recommendation must remain
conditional on further market validation.

## 6. Additional Verification Tests

The following checks were performed:

1. Compared the top-ranked district and score
   with outputs/part_c_top10.csv.

2. Compared the second- and third-ranked districts
   with outputs/part_c_top10.csv.

3. Verified the number of shortlisted states
   against outputs/part_c_results.txt.

4. Verified the stable-district count and IDs
   against outputs/part_c_results.txt.

5. Verified the internet-income correlation
   against outputs/part_b_results.txt.

6. Verified raw demographic records and duplicate
   counts against outputs/part_a_results.txt.

7. Counted the shortlisted districts belonging
   to Kerala and Tamil Nadu.

8. Checked that the scoring formula uses
   population growth, literacy and internet adoption,
   with no weight assigned to income.

No contradiction was identified among the
thirteen numerical and ranking claims checked.

The baseline response did not provide a
project-specific ranking that could be tested.

## 7. Baseline Versus Guided Comparison

The baseline assistant lacked project-specific grounding and did not produce the required synthetic district shortlist.

The guided assistant used the supplied grounding pack to produce the correct ten-district ranking, numerical scores, correlation warning and business recommendations.

Grounding improved the accuracy and usefulness of the response, but it did not eliminate the need for human verification or resolve the missing stable-district identities.

## 8. Final Accountability

All AI-generated recommendations must be checked
against the project's calculated outputs before
being presented to leadership.

The analyst remains responsible for the accuracy
of the findings and the final business recommendation.

The AI assistant provides decision support only.

Final launch and investment decisions require
human approval and independent commercial validation.