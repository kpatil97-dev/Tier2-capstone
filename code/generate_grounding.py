from pathlib import Path
import csv


# -----------------------------------------
# READ RESULTS FILES
# -----------------------------------------

def read_results(path):
    results = {}

    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            if " = " in line:
                key, value = line.strip().split(" = ", 1)
                results[key] = value

    return results


a = read_results("outputs/part_a_results.txt")
b = read_results("outputs/part_b_results.txt")
c = read_results("outputs/part_c_results.txt")


# -----------------------------------------
# READ TOP 10 CSV
# -----------------------------------------

with open(
    "outputs/part_c_top10.csv",
    newline="",
    encoding="utf-8"
) as file:
    top10 = list(csv.DictReader(file))


# -----------------------------------------
# BUILD GROUNDING PACK
# -----------------------------------------

lines = [
    "# Grounding Pack: Tier-2 Market Expansion Advisor",
    "",
    "## 1. Verified Business Facts",
    "",
    "| No. | Fact | Verified Value | Source File |",
    "|---|---|---|---|"
]

facts = [
    (
        "1",
        "Raw demographic records",
        a["raw_demographic_rows"],
        "outputs/part_a_results.txt"
    ),
    (
        "2",
        "Duplicate demographic records",
        a["duplicate_rows"],
        "outputs/part_a_results.txt"
    ),
    (
        "3",
        "Cleaned Tier-2 districts",
        a["districts_Tier_2"],
        "outputs/part_a_results.txt"
    ),
    (
        "4",
        "Average Tier-2 population growth (%)",
        a["tier2_mean_growth_pct"],
        "outputs/part_a_results.txt"
    ),
    (
        "5",
        "Average Tier-2 literacy (%)",
        a["tier2_mean_literacy_pct"],
        "outputs/part_a_results.txt"
    ),
    (
        "6",
        "Average Tier-2 internet adoption (%)",
        a["tier2_mean_internet_pct"],
        "outputs/part_a_results.txt"
    ),
    (
        "7",
        "Top state by population growth",
        b["top_state_by_growth"],
        "outputs/part_b_results.txt"
    ),
    (
        "8",
        "Internet-income correlation",
        b["corr_internet_income"],
        "outputs/part_b_results.txt"
    ),
    (
        "9",
        "Top-ranked district ID",
        c["rank_1_district_id"],
        "outputs/part_c_results.txt"
    ),
    (
        "10",
        "Top-ranked district score",
        c["rank_1_score"],
        "outputs/part_c_results.txt"
    ),
    (
        "11",
        "Districts stable under all four weighting scenarios",
        c["stable_in_all_four_count"],
        "outputs/part_c_results.txt"
    ),
    (
        "12",
        "States represented in the top 10",
        c["top10_states_distinct"],
        "outputs/part_c_results.txt"
    )
]

for number, fact, value, source in facts:
    lines.append(
        f"| {number} | {fact} | {value} | {source} |"
    )


# -----------------------------------------
# ADD TOP 10 SHORTLIST
# -----------------------------------------

lines.extend([
    "",
    "## 2. Verified Top 10 District Shortlist",
    "",
    "| Rank | District ID | District | State | Score |",
    "|---|---|---|---|---|"
])

for rank, row in enumerate(top10, start=1):
    lines.append(
        f"| {rank} | {row['district_id']} | "
        f"{row['district']} | {row['state']} | "
        f"{row['score']} |"
    )

lines.extend([
    "",
    "Source: outputs/part_c_top10.csv",
    "",
    "## 3. Decision Guidelines",
    "",
    "1. Use the base weighted score to rank Tier-2 districts.",
    "",
    "2. Prioritise districts that remain in the top 10 "
    "under all four weighting scenarios.",
    "",
    "3. Treat districts that drop out under alternative "
    "weights as borderline candidates.",
    "",
    "4. Do not recommend a launch based only on the "
    "weighted score; review purchasing power, "
    "distribution feasibility and local demand.",
    "",
    "5. Treat correlations above 0.70 in absolute value "
    "as warnings of potential double counting.",
    "",
    "## 4. Guardrails",
    "",
    "1. Never invent district names, rankings or scores.",
    "",
    "2. Never treat correlation as proof of causation.",
    "",
    "3. Never paste personally identifiable information "
    "into a cloud assistant.",
    "",
    "4. Never make final investment decisions without "
    "human approval.",
    "",
    "5. Always disclose that the dataset is synthetic.",
    "",
    "## 5. Scoring Formula",
    "",
    "score = 0.40 × z_growth + 0.30 × z_literacy "
    "+ 0.30 × z_internet",
    "",
    "Per-capita income receives no scoring weight.",
    "",
    "The scoring weights are management judgements, "
    "not statistically established facts."
])


# -----------------------------------------
# SAVE GROUNDING PACK
# -----------------------------------------

Path("agent").mkdir(exist_ok=True)

output_path = Path("agent/grounding_pack.md")

output_path.write_text(
    "\n".join(lines) + "\n",
    encoding="utf-8"
)

print("Grounding pack generated successfully!")
print(f"File saved: {output_path}")
print(f"Verified facts included: {len(facts)}")
print(f"Top 10 districts included: {len(top10)}")