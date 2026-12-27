import sys
sys.path.insert(0, ".")

import os
import pandas as pd

from helpers import (
    load_csv,
    drop_exact_duplicates,
    count_distinct,
    fmt
)


# --------------------------------------------------
# FUNCTION: STANDARDISE STATE NAMES
# --------------------------------------------------

def standardise_state(state):

    state = state.strip().lower()

    state_mapping = {
        "m.p.": "Madhya Pradesh",
        "u.p.": "Uttar Pradesh",
        "tamilnadu": "Tamil Nadu",
        "w. bengal": "West Bengal"
    }

    if state in state_mapping:
        return state_mapping[state]

    return state.title()


# --------------------------------------------------
# FUNCTION: CLEAN AND PREPARE DATA
# --------------------------------------------------

def prepare_data():

    # STEP 1: LOAD RAW DATA

    demo = load_csv("data/demographics_raw.csv")
    econ = load_csv("data/digital_economy_raw.csv")

    raw_demographic_rows = len(demo)
    economy_rows = len(econ)

    # STEP 2: REMOVE EXACT DUPLICATES

    demo_clean = drop_exact_duplicates(demo).copy()

    demographic_rows_after_dedupe = len(demo_clean)

    duplicate_rows = (
        raw_demographic_rows
        - demographic_rows_after_dedupe
    )

    # STEP 3: COUNT DEFECTS BEFORE REPLACEMENT

    distinct_state_spellings_before = count_distinct(
        demo_clean["state"]
    )

    impossible_literacy = int(
        (demo_clean["literacy_pct"] > 100).sum()
    )

    zero_population_2021 = int(
        (demo_clean["population_2021"] == 0).sum()
    )

    blank_internet = int(
        econ["internet_users_pct"].isna().sum()
    )

    blank_smartphone = int(
        econ["smartphone_users_pct"].isna().sum()
    )

    # STEP 4: STANDARDISE STATE NAMES

    demo_clean["state"] = demo_clean["state"].map(
        standardise_state
    )

    distinct_state_after = count_distinct(
        demo_clean["state"]
    )

    # STEP 5: FIX IMPOSSIBLE LITERACY VALUES

    valid_literacy = demo_clean.loc[
        demo_clean["literacy_pct"] <= 100,
        "literacy_pct"
    ]

    median_valid_literacy = valid_literacy.median()

    demo_clean.loc[
        demo_clean["literacy_pct"] > 100,
        "literacy_pct"
    ] = median_valid_literacy

    # STEP 6: FILL MISSING DIGITAL VALUES

    # Calculate means BEFORE filling blanks.
    mean_internet_observed = (
        econ["internet_users_pct"].mean()
    )

    mean_smartphone_observed = (
        econ["smartphone_users_pct"].mean()
    )

    econ["internet_users_pct"] = (
        econ["internet_users_pct"].fillna(
            mean_internet_observed
        )
    )

    econ["smartphone_users_pct"] = (
        econ["smartphone_users_pct"].fillna(
            mean_smartphone_observed
        )
    )

    # STEP 7: INNER JOIN BOTH TABLES

    merged = pd.merge(
        demo_clean,
        econ,
        on="district_id",
        how="inner"
    )

    inner_merge_rows = len(merged)

    economy_only_rows = (
        economy_rows - inner_merge_rows
    )

    # STEP 8: DROP ZERO-POPULATION ROWS

    cleaned = merged[
        merged["population_2021"] > 0
    ].copy()

    rows_after_dropping_zero_population = len(cleaned)

    # STEP 9: CALCULATE POPULATION GROWTH

    cleaned["growth_pct"] = (
        (
            cleaned["population_2021"]
            - cleaned["population_2011"]
        )
        / cleaned["population_2011"]
    ) * 100

    # STEP 10: COUNT DISTRICTS BY TIER

    districts_Tier_1 = int(
        (cleaned["city_tier"] == "Tier-1").sum()
    )

    districts_Tier_2 = int(
        (cleaned["city_tier"] == "Tier-2").sum()
    )

    districts_Tier_3 = int(
        (cleaned["city_tier"] == "Tier-3").sum()
    )

    # STEP 11: CREATE TIER-2 POOL

    tier2 = cleaned[
        cleaned["city_tier"] == "Tier-2"
    ].copy()

    # STEP 12: CALCULATE TIER-2 MEANS

    tier2_mean_growth_pct = tier2["growth_pct"].mean()

    tier2_mean_literacy_pct = (
        tier2["literacy_pct"].mean()
    )

    tier2_mean_internet_pct = (
        tier2["internet_users_pct"].mean()
    )

    tier2_mean_income_inr = (
        tier2["per_capita_income_inr"].mean()
    )

    # Store results in the exact assignment order.

    results = {
        "raw_demographic_rows": int(raw_demographic_rows),
        "duplicate_rows": int(duplicate_rows),
        "demographic_rows_after_dedupe": int(
            demographic_rows_after_dedupe
        ),
        "distinct_state_spellings_before": int(
            distinct_state_spellings_before
        ),
        "distinct_state_after": int(distinct_state_after),
        "impossible_literacy": int(impossible_literacy),
        "zero_population_2021": int(zero_population_2021),
        "median_valid_literacy": float(
            median_valid_literacy
        ),
        "blank_internet": int(blank_internet),
        "blank_smartphone": int(blank_smartphone),
        "mean_internet_observed": float(
            mean_internet_observed
        ),
        "mean_smartphone_observed": float(
            mean_smartphone_observed
        ),
        "economy_rows": int(economy_rows),
        "inner_merge_rows": int(inner_merge_rows),
        "economy_only_rows": int(economy_only_rows),
        "rows_after_dropping_zero_population": int(
            rows_after_dropping_zero_population
        ),
        "districts_Tier_1": districts_Tier_1,
        "districts_Tier_2": districts_Tier_2,
        "districts_Tier_3": districts_Tier_3,
        "tier2_mean_growth_pct": float(
            tier2_mean_growth_pct
        ),
        "tier2_mean_literacy_pct": float(
            tier2_mean_literacy_pct
        ),
        "tier2_mean_internet_pct": float(
            tier2_mean_internet_pct
        ),
        "tier2_mean_income_inr": float(
            tier2_mean_income_inr
        )
    }

    return cleaned, tier2, results


# --------------------------------------------------
# MAIN: WRITE RESULTS ONLY WHEN RUN DIRECTLY
# --------------------------------------------------

if __name__ == "__main__":

    cleaned, tier2, results = prepare_data()

    os.makedirs("outputs", exist_ok=True)

    output_path = "outputs/part_a_results.txt"

    with open(output_path, "w", encoding="utf-8") as file:

        for key, value in results.items():
            file.write(f"{key} = {fmt(value)}\n")

    print("PART A: DATA CLEANING COMPLETED")
    print("--------------------------------")

    for key, value in results.items():
        print(f"{key} = {fmt(value)}")

    print("--------------------------------")
    print(f"Results saved to: {output_path}")