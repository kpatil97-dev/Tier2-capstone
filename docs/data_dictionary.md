# Data Dictionary: India Tier-2 Opportunity Map

## Purpose

This dictionary documents the two synthetic datasets
used to identify attractive Tier-2 districts for a
consumer-brand launch.

The project uses district-level demographic and
digital-economy indicators.

## Raw Data Dictionary

| Table | Column | Meaning | Unit or Allowed Values | Owning Team | Data-Quality Risk |
|---|---|---|---|---|---|
| Demographics | district_id | Unique district identifier used to join datasets | Integer | Data Engineering | Some districts have no matching demographic record; see economy_only_rows in Part A. |
| Demographics | state | State containing the district | Indian state name | Data Governance | Inconsistent state spellings occur; see distinct_state_spellings_before in Part A. |
| Demographics | district | Name of the district | Text | Market Research | District names are synthetic and must not be treated as real locations. |
| Demographics | city_tier | Classification of district | Tier-1, Tier-2, Tier-3 | Market Strategy | Incorrect classification could include unsuitable districts in the shortlist. |
| Demographics | population_2011 | Population in the first census interval | Persons | Demographic Research | Population errors could distort the calculated growth rate. |
| Demographics | population_2021 | Simulated population in the second census interval | Persons | Demographic Research | Some values are zero; see zero_population_2021 in Part A. |
| Demographics | literacy_pct | Share of literate people | Percentage, 0–100 | Education Insights | Some values exceed 100; see impossible_literacy in Part A. |
| Demographics | urban_pct | Share of population living in urban areas | Percentage, 0–100 | Urban Market Research | District averages may hide differences between urban and rural consumers. |
| Digital Economy | district_id | District identifier used to join economic indicators | Integer | Data Engineering | Some IDs do not match demographic records; see economy_only_rows in Part A. |
| Digital Economy | per_capita_income_inr | Average annual income per person | INR per person per year | Commercial Finance | District averages may hide income inequality and purchasing-power differences. |
| Digital Economy | internet_users_pct | Share of people using the internet | Percentage, 0–100 | Digital Strategy | Some values are blank and replaced using the observed mean; see blank_internet in Part A. |
| Digital Economy | smartphone_users_pct | Share of people using smartphones | Percentage, 0–100 | Digital Strategy | Some values are blank and replaced using the observed mean; see blank_smartphone in Part A. |

## Data Quality Rules

1. Remove exact duplicate demographic records, keeping
   the first occurrence.

2. Standardise inconsistent state names.

3. Replace impossible literacy percentages above 100
   with the median of valid literacy values.

4. Replace missing internet usage percentages with the
   observed mean.

5. Replace missing smartphone usage percentages with
   the observed mean.

6. Join both datasets using district_id.

7. Remove records where population_2021 equals zero.

8. Calculate population growth percentage.

9. Restrict subsequent analysis to Tier-2 districts.

## Data Limitations

- All district names and indicators are synthetic.
- The dataset does not represent actual Indian districts.
- District averages do not describe every consumer.
- Correlation does not establish causation.
- Missing values and unmatched records may affect
  the reliability of the final shortlist.

## Source

Data generated using generate_data.py.

Cleaning results recorded in outputs/part_a_results.txt.