from pathlib import Path
import csv


# -----------------------------------------
# READ RESULTS
# -----------------------------------------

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


# -----------------------------------------
# READ CSV TABLES
# -----------------------------------------

def read_csv(path):
    with open(path, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


state_rows = read_csv("outputs/part_b_state_table.csv")
top10_rows = read_csv("outputs/part_c_top10.csv")
corr_rows = read_csv("outputs/part_b_correlation.csv")


# -----------------------------------------
# CREATE CHART SPECIFICATION
# -----------------------------------------

lines = [
    "# Part D.3: Chart Specifications",
    "",
    "## Chart 1: Top 10 District Launch Scores",
    "",
    "**Business question:** Which shortlisted districts "
    "have the highest launch-attractiveness scores?",
    "",
    "**Chart type:** Horizontal bar chart.",
    "",
    "**Rule:** Comparison. Bars make district rankings "
    "easy to compare.",
    "",
    "**X-axis:** Weighted launch score (z-score-based, "
    "unitless).",
    "",
    "**Y-axis:** District name (category).",
    "",
    "**Baseline:** Zero. Scores are measured relative "
    "to the Tier-2 pool, so zero represents the "
    "weighted average benchmark. The axis should "
    "include zero to avoid exaggerating differences.",
    "",
    "**Colour:** Use a colour-blind-friendly palette. "
    "Use blue for ordinary shortlisted districts "
    "and green for stable districts where verified. "
    "Avoid rainbow colours.",
    "",
    "### Values",
    "",
    "| Rank | District | State | Score |",
    "|---|---|---|---|"
]

for rank, row in enumerate(top10_rows, start=1):
    lines.append(
        f"| {rank} | {row['district']} | "
        f"{row['state']} | {row['score']} |"
    )


# -----------------------------------------
# CHART 2
# -----------------------------------------

lines.extend([
    "",
    "## Chart 2: State-Level Population Growth",
    "",
    "**Business question:** Which states have the "
    "highest average population growth among "
    "Tier-2 districts?",
    "",
    "**Chart type:** Horizontal bar chart.",
    "",
    "**Rule:** Comparison across state categories.",
    "",
    "**X-axis:** Mean population growth (%).",
    "",
    "**Y-axis:** State name (category).",
    "",
    "**Baseline:** Zero. Starting bars at zero "
    "prevents visual exaggeration of growth differences.",
    "",
    "**Colour:** Use one consistent blue hue, with "
    "slightly stronger saturation for higher values. "
    "Avoid rainbow colours.",
    "",
    "### Values",
    "",
    "| State | Districts | Mean Growth (%) |",
    "|---|---|---|"
])

for row in state_rows:
    lines.append(
        f"| {row['state']} | {row['districts']} | "
        f"{row['mean_growth_pct']} |"
    )


# -----------------------------------------
# CHART 3
# -----------------------------------------

lines.extend([
    "",
    "## Chart 3: Indicator Correlation Matrix",
    "",
    "**Business question:** Which indicators overlap "
    "and may cause double counting in the score?",
    "",
    "**Chart type:** Correlation heatmap.",
    "",
    "**Rule:** Relationship. A heatmap shows "
    "relationships between indicator pairs.",
    "",
    "**X-axis:** Indicator name (category).",
    "",
    "**Y-axis:** Indicator name (category).",
    "",
    "**Cell values:** Pearson correlation coefficient "
    "(unitless, from -1 to +1).",
    "",
    "**Baseline:** Zero is the neutral correlation "
    "reference, not a bar-chart baseline. "
    "Use a symmetric colour scale from -1 to +1.",
    "",
    "**Colour:** Use a colour-blind-friendly diverging "
    "palette centred on zero. Avoid rainbow colours.",
    "",
    "### Values",
    "",
    "| Indicator | Growth | Literacy | Internet | Income |",
    "|---|---|---|---|---|"
])

for row in corr_rows:
    lines.append(
        f"| {row['indicator']} | "
        f"{row['growth_pct']} | "
        f"{row['literacy_pct']} | "
        f"{row['internet_users_pct']} | "
        f"{row['per_capita_income_inr']} |"
    )


# -----------------------------------------
# DASHBOARD DESCRIPTION
# -----------------------------------------

lines.extend([
    "",
    "## Dashboard Layout",
    "",
    "The dashboard would use a tiled layout with "
    "three charts.",
    "",
    "The top-left panel would show the top 10 "
    "district scores, while the top-right panel "
    "would show state-level population growth.",
    "",
    "The correlation heatmap would occupy the "
    "bottom section.",
    "",
    "The state-level chart would act as a filter "
    "for the district ranking chart. Selecting "
    "a state would highlight or filter districts "
    "belonging to that state.",
    "",
    "The dashboard would provide a state-selection "
    "filter so leadership can examine individual "
    "markets.",
    "",
    "The correlation heatmap would remain based "
    "on the complete Tier-2 pool unless the "
    "dashboard explicitly indicates otherwise.",
    "",
    "## Data Sources",
    "",
    "- outputs/part_c_top10.csv",
    "- outputs/part_b_state_table.csv",
    "- outputs/part_b_correlation.csv",
    "",
    "All chart values come from the project's "
    "calculated outputs."
])


# -----------------------------------------
# SAVE FILE
# -----------------------------------------

Path("docs").mkdir(exist_ok=True)

Path("docs/chart_spec.md").write_text(
    "\n".join(lines) + "\n",
    encoding="utf-8"
)

print("Chart specification generated successfully!")
print("Saved: docs/chart_spec.md")
print("Charts specified: 3")