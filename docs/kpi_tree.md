# KPI Tree: India Tier-2 Opportunity Map

## 1. North Star Metric

**Metric:** Launch attractiveness of the shortlist

**Definition:** Mean weighted score of the ten shortlisted
Tier-2 districts.

**Formula:**

North Star = Sum of top 10 district scores / 10

**Current value:** Pending Part C calculations.

**Owner:** Strategy and Market Expansion Team

## 2. Influencing Metrics

### A. Population Growth

**Metric:** Mean z_growth of shortlisted districts

**Formula:**

Mean z_growth = Sum of top 10 z_growth values / 10

**Current value:** Pending Part C.

**Owner:** Market Research Team

**Business impact:**
A higher average growth z-score increases the
North Star score when other criteria remain unchanged.

### B. Literacy

**Metric:** Mean z_literacy of shortlisted districts

**Formula:**

Mean z_literacy = Sum of top 10 z_literacy values / 10

**Current value:** Pending Part C.

**Owner:** Consumer Insights Team

**Business impact:**
A higher average literacy z-score increases the
North Star score when other criteria remain unchanged.

### C. Internet Adoption

**Metric:** Mean z_internet of shortlisted districts

**Formula:**

Mean z_internet = Sum of top 10 z_internet values / 10

**Current value:** Pending Part C.

**Owner:** Digital Strategy Team

**Business impact:**
A higher average internet adoption z-score increases
the North Star score when other criteria remain unchanged.

## 3. North Star Reconciliation

North Star =

0.40 × Mean z_growth
+ 0.30 × Mean z_literacy
+ 0.30 × Mean z_internet

**Calculated value:** Pending Part C.

The Tier-2 pool averages establish the zero points
used for z-score standardisation. Increasing a pool
average alone does not necessarily increase the
North Star because district scores depend on their
positions relative to the pool.

## 4. Guardrail Metrics

### A. Purchasing Power

**Metric:** Average per-capita income of Tier-2 districts

**Source:** outputs/part_a_results.txt

**Value:** Copy tier2_mean_income_inr from Part A results.

**Owner:** Commercial Finance Team

**Risk:**
A district with a high launch score may still have
limited purchasing power. Income must therefore
be reviewed before investment.

### B. Internet Data Imputation

**Metric:** Share of missing internet values

**Formula:**

blank_internet / economy_rows × 100

**Source:** outputs/part_a_results.txt

**Value:** Calculate using the two printed Part A values.

**Owner:** Data Quality Team

**Risk:**
A high proportion of imputed values may make
internet adoption appear more reliable than it is.

### C. Districts Excluded During the Join

**Metric:** Economy-only districts

**Source:** outputs/part_a_results.txt

**Value:** Copy economy_only_rows from Part A results.

**Owner:** Data Engineering Team

**Risk:**
Potential launch opportunities may be excluded
because demographic records are unavailable.

### D. Districts Excluded Due to Zero Population

**Metric:** Districts removed after the join

**Formula:**

inner_merge_rows - rows_after_dropping_zero_population

**Source:** outputs/part_a_results.txt

**Value:** Calculate using the printed Part A values.

**Owner:** Data Governance Team

**Risk:**
Removing districts with missing population records
may exclude potentially attractive markets.

## 5. Type of Analytics

This KPI tree is primarily descriptive because it
organises observed indicators and data-quality
measures.

Part C adds prescriptive decision support by
ranking districts using weighted scores and
testing the shortlist under alternative weights.

The scores are not forecasts of actual sales.