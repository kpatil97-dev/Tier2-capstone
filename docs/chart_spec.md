# Part D.3: Chart Specifications

## Chart 1: Top 10 District Launch Scores

**Business question:** Which shortlisted districts have the highest launch-attractiveness scores?

**Chart type:** Horizontal bar chart.

**Rule:** Comparison. Bars make district rankings easy to compare.

**X-axis:** Weighted launch score (z-score-based, unitless).

**Y-axis:** District name (category).

**Baseline:** Zero. Scores are measured relative to the Tier-2 pool, so zero represents the weighted average benchmark. The axis should include zero to avoid exaggerating differences.

**Colour:** Use a colour-blind-friendly palette. Use blue for ordinary shortlisted districts and green for stable districts where verified. Avoid rainbow colours.

### Values

| Rank | District | State | Score |
|---|---|---|---|
| 1 | Jainagar | West Bengal | 1.9207 |
| 2 | Jaigarh | Tamil Nadu | 1.5845 |
| 3 | Surnagar | Kerala | 1.5521 |
| 4 | Shivgarh | Kerala | 1.3984 |
| 5 | Devora | Tamil Nadu | 1.2279 |
| 6 | Devganj | Kerala | 1.1946 |
| 7 | Bhaur | Odisha | 1.0724 |
| 8 | Lakpally | Tamil Nadu | 1.0523 |
| 9 | Laknagar | Kerala | 0.9229 |
| 10 | Ramwada | Punjab | 0.8868 |

## Chart 2: State-Level Population Growth

**Business question:** Which states have the highest average population growth among Tier-2 districts?

**Chart type:** Horizontal bar chart.

**Rule:** Comparison across state categories.

**X-axis:** Mean population growth (%).

**Y-axis:** State name (category).

**Baseline:** Zero. Starting bars at zero prevents visual exaggeration of growth differences.

**Colour:** Use one consistent blue hue, with slightly stronger saturation for higher values. Avoid rainbow colours.

### Values

| State | Districts | Mean Growth (%) |
|---|---|---|
| Tamil Nadu | 9 | 15.7766 |
| Odisha | 9 | 13.3074 |
| West Bengal | 9 | 12.2599 |
| Madhya Pradesh | 8 | 11.7846 |
| Rajasthan | 9 | 11.0295 |
| Kerala | 9 | 10.8830 |
| Punjab | 9 | 10.7597 |
| Gujarat | 9 | 10.4663 |
| Uttar Pradesh | 9 | 9.9677 |
| Karnataka | 9 | 9.9246 |
| Maharashtra | 9 | 9.7517 |
| Bihar | 9 | 9.7468 |

## Chart 3: Indicator Correlation Matrix

**Business question:** Which indicators overlap and may cause double counting in the score?

**Chart type:** Correlation heatmap.

**Rule:** Relationship. A heatmap shows relationships between indicator pairs.

**X-axis:** Indicator name (category).

**Y-axis:** Indicator name (category).

**Cell values:** Pearson correlation coefficient (unitless, from -1 to +1).

**Baseline:** Zero is the neutral correlation reference, not a bar-chart baseline. Use a symmetric colour scale from -1 to +1.

**Colour:** Use a colour-blind-friendly diverging palette centred on zero. Avoid rainbow colours.

### Values

| Indicator | Growth | Literacy | Internet | Income |
|---|---|---|---|---|
| growth_pct | 1.0000 | 0.1664 | -0.0237 | 0.0356 |
| literacy_pct | 0.1664 | 1.0000 | 0.4018 | 0.3111 |
| internet_users_pct | -0.0237 | 0.4018 | 1.0000 | 0.8077 |
| per_capita_income_inr | 0.0356 | 0.3111 | 0.8077 | 1.0000 |

## Dashboard Layout

The dashboard would use a tiled layout with three charts.

The top-left panel would show the top 10 district scores, while the top-right panel would show state-level population growth.

The correlation heatmap would occupy the bottom section.

The state-level chart would act as a filter for the district ranking chart. Selecting a state would highlight or filter districts belonging to that state.

The dashboard would provide a state-selection filter so leadership can examine individual markets.

The correlation heatmap would remain based on the complete Tier-2 pool unless the dashboard explicitly indicates otherwise.

## Data Sources

- outputs/part_c_top10.csv
- outputs/part_b_state_table.csv
- outputs/part_b_correlation.csv

All chart values come from the project's calculated outputs.
