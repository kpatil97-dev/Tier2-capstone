# ============================================================
# BITSoM CAPSTONE PROJECT
# INDIA TIER-2 OPPORTUNITY MAP
# PART B: STATE ANALYSIS AND CORRELATION
# ============================================================

import sys
sys.path.insert(0, ".")

import os
import pandas as pd

from part_a import prepare_data
from helpers import fmt, count_distinct


# ============================================================
# PART B.1: STATE-LEVEL ANALYSIS
# ============================================================

def state_level_analysis():

    # STEP 1: LOAD CLEANED TIER-2 DATA FROM PART A

    cleaned, tier2, part_a_results = prepare_data()

    # STEP 2: GROUP DISTRICTS BY STATE

    state_table = pd.DataFrame({

        "districts": tier2.groupby("state")[
            "district_id"
        ].count(),

        "mean_growth_pct": tier2.groupby("state")[
            "growth_pct"
        ].mean(),

        "mean_literacy_pct": tier2.groupby("state")[
            "literacy_pct"
        ].mean(),

        "mean_internet_pct": tier2.groupby("state")[
            "internet_users_pct"
        ].mean()

    })

    # STEP 3: SORT STATES BY AVERAGE POPULATION GROWTH

    state_table = state_table.sort_values(
        by="mean_growth_pct",
        ascending=False
    )

    # STEP 4: SAVE STATE TABLE

    os.makedirs("outputs", exist_ok=True)

    state_table.to_csv(
        "outputs/part_b_state_table.csv",
        index_label="state",
        float_format="%.4f"
    )

    # STEP 5: COUNT DISTINCT STATES

    state_count_tier2 = count_distinct(
        tier2["state"]
    )

    # STEP 6: IDENTIFY TOP STATE BY GROWTH

    top_state_by_growth = state_table.index[0]

    top_state_growth_pct = state_table.iloc[0][
        "mean_growth_pct"
    ]

    # STEP 7: IDENTIFY TOP STATE BY LITERACY

    literacy_sorted = state_table.sort_values(
        by="mean_literacy_pct",
        ascending=False
    )

    top_state_by_literacy = literacy_sorted.index[0]

    top_state_literacy_pct = literacy_sorted.iloc[0][
        "mean_literacy_pct"
    ]

    # STEP 8: IDENTIFY TOP STATE BY INTERNET ADOPTION

    internet_sorted = state_table.sort_values(
        by="mean_internet_pct",
        ascending=False
    )

    top_state_by_internet = internet_sorted.index[0]

    top_state_internet_pct = internet_sorted.iloc[0][
        "mean_internet_pct"
    ]

    # STEP 9: STORE PART B.1 RESULTS

    results = {

        "state_count_tier2": int(
            state_count_tier2
        ),

        "top_state_by_growth": top_state_by_growth,

        "top_state_growth_pct": float(
            top_state_growth_pct
        ),

        "top_state_by_literacy": top_state_by_literacy,

        "top_state_literacy_pct": float(
            top_state_literacy_pct
        ),

        "top_state_by_internet": top_state_by_internet,

        "top_state_internet_pct": float(
            top_state_internet_pct
        )

    }

    return state_table, results


# ============================================================
# PART B.2: CORRELATION ANALYSIS
# ============================================================

def correlation_analysis():

    # STEP 1: LOAD CLEANED TIER-2 DATA

    cleaned, tier2, part_a_results = prepare_data()

    # STEP 2: SELECT FOUR INDICATORS

    indicators = [
        "growth_pct",
        "literacy_pct",
        "internet_users_pct",
        "per_capita_income_inr"
    ]

    # STEP 3: CALCULATE CORRELATION MATRIX

    correlation_matrix = tier2[indicators].corr()

    # STEP 4: SAVE CORRELATION MATRIX

    os.makedirs("outputs", exist_ok=True)

    correlation_matrix.to_csv(
        "outputs/part_b_correlation.csv",
        index_label="indicator",
        float_format="%.4f"
    )

    # STEP 5: EXTRACT REQUIRED CORRELATIONS

    corr_growth_literacy = correlation_matrix.loc[
        "growth_pct",
        "literacy_pct"
    ]

    corr_growth_internet = correlation_matrix.loc[
        "growth_pct",
        "internet_users_pct"
    ]

    corr_literacy_internet = correlation_matrix.loc[
        "literacy_pct",
        "internet_users_pct"
    ]

    corr_internet_income = correlation_matrix.loc[
        "internet_users_pct",
        "per_capita_income_inr"
    ]

    corr_literacy_income = correlation_matrix.loc[
        "literacy_pct",
        "per_capita_income_inr"
    ]

    # STEP 6: IDENTIFY HIGH CORRELATION PAIRS

    high_correlation_pairs = []

    for i in range(len(indicators)):

        for j in range(i + 1, len(indicators)):

            indicator_a = indicators[i]
            indicator_b = indicators[j]

            correlation = correlation_matrix.loc[
                indicator_a,
                indicator_b
            ]

            if abs(correlation) > 0.70:

                high_correlation_pairs.append(
                    f"{indicator_a} & {indicator_b}"
                )

    # STEP 7: FORMAT HIGH CORRELATION RESULTS

    if high_correlation_pairs:

        pairs_above_0_70 = "; ".join(
            high_correlation_pairs
        )

    else:

        pairs_above_0_70 = "none"

    pairs_above_0_70_count = len(
        high_correlation_pairs
    )

    # STEP 8: STORE PART B.2 RESULTS

    results = {

        "corr_growth_literacy": float(
            corr_growth_literacy
        ),

        "corr_growth_internet": float(
            corr_growth_internet
        ),

        "corr_literacy_internet": float(
            corr_literacy_internet
        ),

        "corr_internet_income": float(
            corr_internet_income
        ),

        "corr_literacy_income": float(
            corr_literacy_income
        ),

        "pairs_above_0_70": pairs_above_0_70,

        "pairs_above_0_70_count": int(
            pairs_above_0_70_count
        )

    }

    return correlation_matrix, results


# ============================================================
# MAIN PROGRAM
# ============================================================

if __name__ == "__main__":

    # RUN PART B.1

    state_table, state_results = (
        state_level_analysis()
    )

    # RUN PART B.2

    correlation_matrix, correlation_results = (
        correlation_analysis()
    )

    # COMBINE ALL 14 REQUIRED RESULTS

    all_results = {
        **state_results,
        **correlation_results
    }

    # SAVE RESULTS

    with open(
        "outputs/part_b_results.txt",
        "w",
        encoding="utf-8"
    ) as file:

        for key, value in all_results.items():

            file.write(
                f"{key} = {fmt(value)}\n"
            )

    # DISPLAY RESULTS

    print("\n================================")
    print("PART B: ANALYSIS COMPLETED")
    print("================================")

    print("\nPART B.1: STATE-LEVEL RESULTS")

    for key, value in state_results.items():

        print(
            f"{key} = {fmt(value)}"
        )

    print("\nPART B.2: CORRELATION RESULTS")

    for key, value in correlation_results.items():

        print(
            f"{key} = {fmt(value)}"
        )

    print("\nCORRELATION MATRIX")

    print(correlation_matrix)

    print("\nFILES GENERATED:")

    print("outputs/part_b_results.txt")
    print("outputs/part_b_state_table.csv")
    print("outputs/part_b_correlation.csv")