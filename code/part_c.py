# ============================================================
# BITSoM CAPSTONE PROJECT
# INDIA TIER-2 OPPORTUNITY MAP
# PART C: SCORING, SENSITIVITY ANALYSIS AND FINDINGS
# ============================================================

import sys
sys.path.insert(0, ".")

import os

from part_a import prepare_data
from helpers import fmt, count_distinct


# ============================================================
# PART C.1: CALCULATE DISTRICT SCORES
# ============================================================

def calculate_scores():

    # Load cleaned Tier-2 data from Part A
    cleaned, tier2, part_a_results = prepare_data()

    # Calculate z-scores using pandas sample standard deviation

    tier2["z_growth"] = (
        (tier2["growth_pct"] - tier2["growth_pct"].mean())
        / tier2["growth_pct"].std()
    )

    tier2["z_literacy"] = (
        (tier2["literacy_pct"] - tier2["literacy_pct"].mean())
        / tier2["literacy_pct"].std()
    )

    tier2["z_internet"] = (
        (
            tier2["internet_users_pct"]
            - tier2["internet_users_pct"].mean()
        )
        / tier2["internet_users_pct"].std()
    )

    # Base scoring formula
    tier2["score"] = (
        0.40 * tier2["z_growth"]
        + 0.30 * tier2["z_literacy"]
        + 0.30 * tier2["z_internet"]
    )

    # Rank districts by highest score
    ranked = tier2.sort_values(
        by="score",
        ascending=False
    )

    # Select top 10 districts
    top10 = ranked.head(10).copy()

    # Keep exact required columns
    top10 = top10[
        [
            "district_id",
            "state",
            "district",
            "z_growth",
            "z_literacy",
            "z_internet",
            "score"
        ]
    ]

    return ranked, top10


# ============================================================
# PART C.2: SENSITIVITY ANALYSIS
# ============================================================

def sensitivity_analysis(ranked, top10):

    # Alternative weighting scenarios
    weight_sets = {
        "growth": (0.60, 0.20, 0.20),
        "literacy": (0.20, 0.50, 0.30),
        "digital": (0.25, 0.25, 0.50)
    }

    # Base top 10 district IDs
    base_ids = set(top10["district_id"])

    alternative_top10 = {}
    overlap_results = {}

    # Calculate alternative rankings
    for scenario, weights in weight_sets.items():

        w_growth, w_literacy, w_internet = weights

        scenario_ranked = ranked.copy()

        scenario_ranked["scenario_score"] = (
            w_growth * scenario_ranked["z_growth"]
            + w_literacy * scenario_ranked["z_literacy"]
            + w_internet * scenario_ranked["z_internet"]
        )

        scenario_ranked = scenario_ranked.sort_values(
            by="scenario_score",
            ascending=False
        )

        scenario_ids = set(
            scenario_ranked.head(10)["district_id"]
        )

        alternative_top10[scenario] = scenario_ids

        overlap_results[scenario] = len(
            base_ids.intersection(scenario_ids)
        )

    # Identify districts stable across all four scenarios
    stable_ids = base_ids.copy()

    for scenario_ids in alternative_top10.values():
        stable_ids = stable_ids.intersection(scenario_ids)

    stable_ids_sorted = sorted(stable_ids)

    if stable_ids_sorted:
        stable_in_all_four_ids = "; ".join(
            str(int(district_id))
            for district_id in stable_ids_sorted
        )
    else:
        stable_in_all_four_ids = "none"

    # Count states represented in the shortlist
    top10_states_distinct = count_distinct(top10["state"])

    # Store all 15 required keys in assignment order
    results = {
        "rank_1_district_id": int(ranked.iloc[0]["district_id"]),
        "rank_1_score": float(ranked.iloc[0]["score"]),

        "rank_2_district_id": int(ranked.iloc[1]["district_id"]),
        "rank_2_score": float(ranked.iloc[1]["score"]),

        "rank_3_district_id": int(ranked.iloc[2]["district_id"]),
        "rank_3_score": float(ranked.iloc[2]["score"]),

        "rank_10_district_id": int(ranked.iloc[9]["district_id"]),
        "rank_10_score": float(ranked.iloc[9]["score"]),

        "rank_11_score": float(ranked.iloc[10]["score"]),

        "overlap_with_base_growth": int(overlap_results["growth"]),
        "overlap_with_base_literacy": int(overlap_results["literacy"]),
        "overlap_with_base_digital": int(overlap_results["digital"]),

        "stable_in_all_four_count": int(len(stable_ids)),
        "stable_in_all_four_ids": stable_in_all_four_ids,

        "top10_states_distinct": int(top10_states_distinct)
    }

    return results


# ============================================================
# PART C.3: GENERATE BUSINESS FINDINGS
# ============================================================

def generate_findings(top10, results):

    os.makedirs("docs", exist_ok=True)

    # Identify stable districts
    stable_text = results["stable_in_all_four_ids"]

    if stable_text == "none":
        stable_ids = set()
    else:
        stable_ids = {
            int(value.strip())
            for value in stable_text.split(";")
        }

    # Identify borderline districts
    borderline_ids = [
        int(district_id)
        for district_id in top10["district_id"]
        if int(district_id) not in stable_ids
    ]

    # Calculate gap between rank 10 and rank 11
    gap = (
        results["rank_10_score"]
        - results["rank_11_score"]
    )

    # Prepare Markdown content
    lines = [
        "# Part C.3: Shortlist and Business Findings",
        "",
        "## A. Recommended Top 10 Districts",
        "",
        "The shortlist uses the following weights:",
        "",
        "- Population growth: 40%",
        "- Literacy: 30%",
        "- Internet adoption: 30%",
        "",
        "| Rank | District ID | District | State | Score |",
        "|---|---|---|---|---|"
    ]

    # Add the actual top 10 districts
    for rank, (_, row) in enumerate(top10.iterrows(), start=1):

        lines.append(
            f"| {rank} | {int(row['district_id'])} | "
            f"{row['district']} | {row['state']} | "
            f"{row['score']:.4f} |"
        )

    # Add business findings
    lines.extend([
        "",
        "## B. Stable and Borderline Districts",
        "",
        f"Stable districts under all four weighting scenarios: "
        f"{results['stable_in_all_four_count']}",
        "",
        f"Stable district IDs: {stable_text}",
        "",
        "Stable districts should be prioritised for detailed "
        "commercial feasibility checks because they remain "
        "in the top ten under all tested weights.",
        "",
        "Borderline district IDs: "
        + (
            "; ".join(str(x) for x in borderline_ids)
            if borderline_ids else "none"
        ),
        "",
        "Borderline districts require additional validation "
        "because their inclusion changes under at least "
        "one alternative weighting scenario.",
        "",
        "## C. Tenth Versus Eleventh District",
        "",
        f"Rank 10 score: {results['rank_10_score']:.4f}",
        "",
        f"Rank 11 score: {results['rank_11_score']:.4f}",
        "",
        f"Score gap: {gap:.4f}",
        "",
        "A smaller gap indicates that the shortlist cutoff "
        "may be sensitive to changes in weights or data.",
        "",
        "## D. Geographic Coverage",
        "",
        f"The shortlist covers "
        f"{results['top10_states_distinct']} distinct states.",
        "",
        "Launching across multiple states may increase "
        "distribution complexity, local marketing costs "
        "and operational coordination requirements.",
        "",
        "## E. Business Caveats",
        "",
        "1. The scoring weights are management judgements, "
        "not statistically discovered facts.",
        "",
        "2. Correlation does not prove causation. Higher "
        "literacy or internet adoption does not by itself "
        "prove stronger consumer demand.",
        "",
        "3. The data is synthetic and uses district averages "
        "and one population-growth interval. It cannot "
        "replace real market validation.",
        "",
        "## Recommendation",
        "",
        "Use stable districts as the first group for "
        "commercial feasibility assessment. Treat borderline "
        "districts as a secondary list requiring additional "
        "market research before investment."
    ])

    # Write findings to Markdown file
    with open(
        "docs/part_c_findings.md",
        "w",
        encoding="utf-8"
    ) as file:

        file.write("\n".join(lines) + "\n")


# ============================================================
# MAIN PROGRAM
# ============================================================

if __name__ == "__main__":

    # Create required folders
    os.makedirs("outputs", exist_ok=True)
    os.makedirs("docs", exist_ok=True)

    # PART C.1: Calculate scores
    ranked, top10 = calculate_scores()

    # Save top 10 CSV
    top10.to_csv(
        "outputs/part_c_top10.csv",
        index=False,
        float_format="%.4f"
    )

    # PART C.2: Sensitivity analysis
    results = sensitivity_analysis(ranked, top10)

    # Save all required results
    with open(
        "outputs/part_c_results.txt",
        "w",
        encoding="utf-8"
    ) as file:

        for key, value in results.items():
            file.write(f"{key} = {fmt(value)}\n")

    # PART C.3: Generate findings
    generate_findings(top10, results)

    # Display results
    print("\n====================================")
    print("PART C: COMPLETED SUCCESSFULLY")
    print("====================================")

    print("\nTOP 10 DISTRICTS")
    print(top10.to_string(index=False))

    print("\nSENSITIVITY ANALYSIS RESULTS")

    for key, value in results.items():
        print(f"{key} = {fmt(value)}")

    print("\nFILES GENERATED:")
    print("outputs/part_c_top10.csv")
    print("outputs/part_c_results.txt")
    print("docs/part_c_findings.md")

    print("\nAll Part C files generated successfully!")