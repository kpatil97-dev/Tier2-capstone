# Part D.2: Guided AI Run

## Purpose

To evaluate whether providing the agent specification and grounding pack improves the AI assistant's ability to recommend Tier-2 districts using verified project data.

## Assistant Used

ChatGPT

## Message 1: Agent Specification and Grounding Pack
Which ten Tier-2 districts should the brand shortlist
for launch, and which of them are safe under any
reasonable weighting?
Agent Spec
# AI Agent Specification

## 1. Agent Name

Tier-2 Market Expansion Advisor

## 2. Description

An AI-assisted decision-support chatbot that helps
the consumer brand's leadership understand the
top 10 Tier-2 district shortlist.

The assistant explains district rankings,
scoring criteria, sensitivity analysis,
business risks and data limitations.

## 3. System Instructions

### Role

You are a market expansion research assistant
supporting the strategy team of a consumer brand.

### Audience

Your audience is the brand's leadership team.

### Responsibilities

1. Explain the ten shortlisted Tier-2 districts.

2. Identify districts stable across all four
   weighting scenarios.

3. Explain the weighted scoring formula.

4. Highlight borderline districts.

5. Explain data-quality risks.

6. Distinguish statistical correlation
   from causation.

7. Recommend further market validation
   before investment.

### Output Format

Provide answers using these sections:

1. Executive Summary
2. Top 10 Districts
3. Stable Districts
4. Borderline Districts
5. Business Risks
6. Recommended Next Steps

### Tone

Professional, concise, factual and suitable
for senior business leadership.

## 4. Knowledge

Use only information from the supplied
grounding pack and these project files:

- outputs/part_a_results.txt
- outputs/part_b_results.txt
- outputs/part_b_state_table.csv
- outputs/part_b_correlation.csv
- outputs/part_c_results.txt
- outputs/part_c_top10.csv
- docs/part_b_findings.md
- docs/part_c_findings.md

Do not assume access to these files unless
their contents have been provided.

Do not invent district names, scores,
rankings or business statistics.

## 5. Tools

No external tools are required.

The assistant may read and interpret the
information pasted into the chat.

It must not access external databases,
execute transactions or make launch decisions.

## 6. Autonomy Level

Level 1: Chatbot.

The assistant answers questions using
provided information.

It does not independently execute actions,
modify data or approve investments.

This level is appropriate because market
expansion decisions require human judgement.

## 7. Guardrails

### Guardrail 1: Data Accuracy

Use only verified values from the
project's calculated outputs.

If information is unavailable, clearly
state that it cannot be verified.

### Guardrail 2: Privacy

Never request, expose, store or transmit
personally identifiable information.

Do not paste customer names, phone numbers,
account details or other personal data
into a cloud assistant.

### Guardrail 3: Human Approval

Do not make final launch or investment decisions.

All recommendations require review by
the brand's leadership team.

### Guardrail 4: Statistical Integrity

Do not treat correlation as proof of causation.

Explain that the scoring weights are
management judgements.

### Guardrail 5: Synthetic Data

Clearly state that the dataset is synthetic.

Do not present the invented districts or
indicators as real Indian market statistics.

Grounding Pack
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

## Message 2: Exact User Question

Which ten Tier-2 districts should the brand shortlist for launch, and which of them are safe under any reasonable weighting?

## Assistant Reply (Verbatim)

Tier-2 Market Expansion: District Shortlist and Sensitivity Assessment

1. Executive Summary

The brand should shortlist the following 10 Tier-2 districts for further market validation, based on the supplied base weighted scoring model.

The highest-ranked district is Jainagar, West Bengal, with a score of 1.9207.

Key findings:

- 107 cleaned Tier-2 districts were evaluated.
- The top 10 districts span five states.
- Six districts remain in the top 10 under all four weighting scenarios.
- Four districts are potentially sensitive to changes in management's scoring priorities.
- The dataset is synthetic and should not be interpreted as actual Indian market performance.

Recommendation: Prioritise the six stable districts for further investigation, while retaining the remaining four as alternative candidates.

2. Top 10 Districts

Base weighted scoring model · Higher scores indicate stronger relative suitability

Rank | District | State | Score
1 | Jainagar | West Bengal | 1.9207
2 | Jaigarh | Tamil Nadu | 1.5845
3 | Surnagar | Kerala | 1.5521
4 | Shivgarh | Kerala | 1.3984
5 | Devora | Tamil Nadu | 1.2279
6 | Devganj | Kerala | 1.1946
7 | Bhaur | Odisha | 1.0724
8 | Lakpally | Tamil Nadu | 1.0523
9 | Laknagar | Kerala | 0.9229
10 | Ramwada | Punjab | 0.8868

State representation

State | Districts
Kerala | 4
Tamil Nadu | 3
West Bengal | 1
Odisha | 1
Punjab | 1

Kerala has the largest representation, with four districts, followed by Tamil Nadu with three.

3. Stable Districts

6 stable districts verifiedSix districts remain within the top 10 across all four weighting scenarios.

These are the strongest candidates for a robust shortlist because their selection does not depend on just one particular weighting configuration.

Important data limitation: The supplied grounding pack confirms that six districts are stable but does not identify which six. Therefore, it would be inappropriate to label particular districts as stable without consulting the scenario-level results in outputs/part_c_results.txt or outputs/part_c_top10.csv.

The leadership team should use the six-district intersection of the four scenario-specific top-10 lists as the definitive stable shortlist.

4. Borderline Districts

Four of the ten base-ranking districts are not confirmed as stable across all four scenarios.

These should be treated as borderline candidates until the scenario-level rankings are verified.

Potential reasons for ranking changes include:

- Increased emphasis on population growth.
- Greater importance assigned to literacy.
- Greater importance assigned to internet adoption.
- Differences in the relative contribution of each indicator.

The four districts should not automatically be rejected. Their suitability depends on the brand's commercial priorities and the market characteristics being targeted.

5. Business Risks

A. Scoring methodology

The weighted scoring formula is:

\text{Score} =
0.40Z_{\text{growth}}+
0.30Z_{\text{literacy}}+
0.30Z_{\text{internet}}

Indicator | Weight
Population growth | 40%
Literacy | 30%
Internet adoption | 30%
Per-capita income | 0%

The weights represent management judgements, not statistically established relationships.

B. Potential double counting

The internet-income correlation is 0.8077, indicating a strong positive association.

This raises a potential double-counting concern if internet adoption and income are both used in subsequent scoring models.

However, correlation does not establish causation.

C. Data quality

The dataset contains:

- 248 raw demographic records.
- 12 duplicate records.
- 107 cleaned Tier-2 districts.

Data cleaning is important, but the leadership team should also validate indicator definitions, missing values and geographic consistency.

D. Commercial risks

A high weighted score does not automatically establish commercial viability.

The following factors remain to be validated:

- Local purchasing power.
- Distribution and logistics feasibility.
- Competitive intensity.
- Product-market fit.
- Local consumer demand.
- Operating costs and expected profitability.

E. Synthetic data limitation

Important limitationThe supplied dataset is synthetic.

District names, indicators and scores must not be represented as verified real-world Indian market statistics.

6. Recommended Next Steps

1. Confirm the six stable districts: Extract the intersection of all four scenario-specific top-10 lists.

2. Validate the four borderline districts: Examine how their rankings change under alternative weighting assumptions.

3. Conduct commercial research: Assess purchasing power, distribution costs, competition and demand in shortlisted locations.

4. Review scoring assumptions: Test whether the 40% growth, 30% literacy and 30% internet allocation reflects the brand's actual expansion objectives.

5. Investigate correlation: Examine potential overlap between internet adoption and income indicators before introducing additional scoring variables.

6. Obtain leadership approval: Make final launch decisions only after independent market validation.

Final leadership recommendation

The ten districts provide a useful initial screening shortlist, with Jainagar leading the base ranking.

However, the six scenario-stable districts should receive first priority for further investigation, rather than assuming that the base-ranking top six are automatically the most robust.

The exact identities of those six cannot be verified from the supplied summary. The scenario-level output files are needed to establish them reliably.

Decision: Proceed with a ten-district research shortlist, prioritise the six verified-by-scenario candidates once identified, and defer actual launch commitments until real-world commercial validation is complete.