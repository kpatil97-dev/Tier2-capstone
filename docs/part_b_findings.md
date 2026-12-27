# Part B.3: Findings and Business Interpretation

## A. State-Level Performance

The Tier-2 analysis covers [state_count_tier2] states.

### Population Growth

[state: top_state_by_growth] has the highest average
population growth at [top_state_growth_pct]%.

This suggests that the state's Tier-2 districts
have comparatively strong demographic growth.

### Literacy

[state: top_state_by_literacy] leads in average
literacy at [top_state_literacy_pct]%.

Higher literacy may be relevant when planning
consumer communication and market education.

### Internet Adoption

[state: top_state_by_internet] has the highest
average internet adoption at [top_state_internet_pct]%.

This may make digital channels relevant for
reaching consumers in that state.

### Overall Interpretation

Compare the three leading states above.

If they are different, no single state leads
all three indicators.

If one state leads more than one indicator,
it shows strength across those dimensions,
but that does not automatically make it the
best launch location.

## B. Indicator Overlap and Weighting Decision

The correlation analysis identified
[pairs_above_0_70_count] indicator pair(s)
with an absolute correlation above 0.70.

The flagged pair(s) are:

[pairs_above_0_70]

The correlation between internet adoption
and per-capita income is:

[corr_internet_income]

The correlation between literacy and income is:

[corr_literacy_income]

### Weighting Decision

The final district score will use:

- Population growth: 40%
- Literacy: 30%
- Internet adoption: 30%
- Per-capita income: 0%

Income is excluded from the weighted score
because the assignment's scoring model uses
the three selected criteria, while income
remains a purchasing-power guardrail.

If income and internet adoption are strongly
correlated in the calculated results, giving
both substantial weights could double-count
related information.

## C. Indicators That Provide Different Information

The correlation between population growth
and literacy is:

[corr_growth_literacy]

The correlation between population growth
and internet adoption is:

[corr_growth_internet]

The correlation between literacy and internet
adoption is:

[corr_literacy_internet]

Indicators with correlations closer to zero
provide more distinct information about the
districts.

Using relatively independent indicators helps
the scoring model evaluate different dimensions
of launch attractiveness.

## D. Correlation Does Not Mean Causation

A possible lurking variable is household income.

For example, districts with higher household
income may have both better educational access
and greater internet adoption.

Therefore, a positive relationship between
literacy and internet adoption does not prove
that literacy causes internet adoption.

The cause is unknown from this dataset.

## E. Limitations of District-Level Averages

District averages may hide differences between
individual consumers.

For example, a district with high average
internet adoption may still contain communities
with limited connectivity.

The brand should therefore validate its
shortlist using more detailed customer research
before making a launch investment.

## Conclusion

The analysis supports using population growth,
literacy and internet adoption as the three
criteria in Part C.

The weighted scoring model will help rank
Tier-2 districts, but the results should be
interpreted alongside data-quality limitations
and purchasing-power considerations.