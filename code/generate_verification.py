from pathlib import Path
import csv


def read_results(path):
    results = {}

    with open(path, encoding="utf-8") as file:
        for line in file:
            if " = " in line:
                key, value = line.strip().split(" = ", 1)
                results[key] = value

    return results


b = read_results("outputs/part_b_results.txt")
c = read_results("outputs/part_c_results.txt")

with open(
    "outputs/part_c_top10.csv",
    newline="",
    encoding="utf-8"
) as file:
    top10 = list(csv.DictReader(file))


def verdict(actual, claimed, numeric=False):
    if numeric:
        return (
            "supported"
            if abs(float(actual) - float(claimed)) <= 0.0005
            else "contradicted"
        )

    return (
        "supported"
        if str(actual) == str(claimed)
        else "contradicted"
    )


claims = [
    (
        "Jainagar ranks first",
        "Jainagar",
        top10[0]["district"],
        "outputs/part_c_top10.csv",
        False
    ),
    (
        "Rank 1 score is 1.9207",
        "1.9207",
        top10[0]["score"],
        "outputs/part_c_top10.csv",
        True
    ),
    (
        "Jaigarh ranks second",
        "Jaigarh",
        top10[1]["district"],
        "outputs/part_c_top10.csv",
        False
    ),
    (
        "Rank 2 score is 1.5845",
        "1.5845",
        top10[1]["score"],
        "outputs/part_c_top10.csv",
        True
    ),
    (
        "Six districts are stable",
        "6",
        c["stable_in_all_four_count"],
        "outputs/part_c_results.txt",
        False
    ),
    (
        "Internet-income correlation is 0.8077",
        "0.8077",
        b["corr_internet_income"],
        "outputs/part_b_results.txt",
        True
    ),
    (
        "Ramwada ranks tenth",
        "Ramwada",
        top10[9]["district"],
        "outputs/part_c_top10.csv",
        False
    ),
    (
        "Rank 10 score is 0.8868",
        "0.8868",
        top10[9]["score"],
        "outputs/part_c_top10.csv",
        True
    )
]

lines = [
    "# Part D.2: AI Verification Log",
    "",
    "## Purpose",
    "",
    "Verify claims made by the guided AI assistant "
    "against the project's calculated outputs.",
    "",
    "| Claim | AI Value | Verified Value | Source | Verdict |",
    "|---|---|---|---|---|"
]

for claim, ai_value, actual, source, numeric in claims:

    result = verdict(actual, ai_value, numeric)

    lines.append(
        f"| {claim} | {ai_value} | {actual} | "
        f"{source} | {result} |"
    )


lines.extend([
    "",
    "## Defects and Limitations",
    "",
    "### 1. Baseline lacked project grounding",
    "",
    "The baseline assistant did not provide the required "
    "ten synthetic districts or calculated scores. "
    "It requested additional information and suggested "
    "external market indicators instead.",
    "",
    "### 2. Guided assistant could not identify stable districts",
    "",
    "The guided assistant stated that six districts were "
    "stable but could not identify them individually.",
    "",
    f"The verified stable district IDs are: "
    f"{c['stable_in_all_four_ids']}.",
    "",
    "This limitation arose because the grounding pack "
    "contained the stable count but did not include "
    "the stable district IDs.",
    "",
    "## Baseline Versus Guided Comparison",
    "",
    "1. The baseline assistant lacked project-specific data "
    "and could not produce the required shortlist.",
    "",
    "2. The guided assistant used the grounding pack to "
    "provide district rankings, scores and business risks.",
    "",
    "3. Grounding improved the answer, but it did not "
    "eliminate the need to verify claims and provide "
    "complete stability information.",
    "",
    "## Accountability",
    "",
    "The analyst remains responsible for checking AI "
    "outputs before presenting recommendations to leadership."
])

Path("agent").mkdir(exist_ok=True)

Path("agent/verification_log.md").write_text(
    "\n".join(lines) + "\n",
    encoding="utf-8"
)

print("Verification log generated successfully!")
print("Claims checked:", len(claims))
print("Saved: agent/verification_log.md")