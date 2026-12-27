from pathlib import Path
import csv
from datetime import date


# Read results files
def read_results(path):
    results = {}

    with open(path, encoding="utf-8") as file:
        for line in file:
            if " = " in line:
                key, value = line.strip().split(" = ", 1)
                results[key] = value

    return results


a = read_results("outputs/part_a_results.txt")
b = read_results("outputs/part_b_results.txt")
c = read_results("outputs/part_c_results.txt")


# Read top 10 districts
with open(
    "outputs/part_c_top10.csv",
    newline="",
    encoding="utf-8"
) as file:
    top10 = list(csv.DictReader(file))


top_district = top10[0]["district"]
top_state = top10[0]["state"]

top_score = c["rank_1_score"]
stable_count = c["stable_in_all_four_count"]
states_count = c["top10_states_distinct"]

tier2_count = a["districts_Tier_2"]
duplicate_count = a["duplicate_rows"]

internet_income_corr = b["corr_internet_income"]

# Fixed review date for the memo
review_date = "15 January 2027"


# Prepare executive memo
memo = f"""# Executive Memo

**To:** Consumer Brand Leadership Team

**From:** Market Expansion Strategy Team

**Subject:** Tier-2 District Launch Shortlist

**Date:** {date.today().strftime('%d %B %Y')}

## Problem

The brand needs to identify ten Tier-2 districts for a
potential consumer-product launch. Selecting markets using
population alone could overlook literacy, digital adoption
and other important considerations.

## Challenge

The synthetic dataset required cleaning before analysis.
We removed {duplicate_count} duplicate demographic records
and assessed {tier2_count} eligible Tier-2 districts.

Internet adoption and per-capita income show a correlation
of {internet_income_corr}, creating a potential double-counting
risk if both indicators receive scoring weights. Correlation
does not establish causation; cause unknown.

## Resolution

We ranked districts using population growth (40%),
literacy (30%) and internet adoption (30%).

{top_district}, {top_state}, ranks first with a weighted
score of {top_score}.

The shortlist covers {states_count} states, and
{stable_count} districts remain in the top ten under all
four tested weighting scenarios.

I recommend prioritising the stable districts for commercial
feasibility assessment while treating the remaining candidates
as conditional.

The main caveat is that the data is synthetic and does not
establish actual consumer demand, purchasing power or
distribution feasibility.

**Next step:** The Market Expansion Strategy Manager should
complete initial demand and distribution validation by
{review_date} before any launch approval.
"""


# Save memo
Path("docs").mkdir(exist_ok=True)

output_path = Path("docs/executive_memo.md")

output_path.write_text(
    memo,
    encoding="utf-8"
)


# Count words
word_count = len(memo.split())

print("Executive memo generated successfully!")
print("Saved:", output_path)
print("Word count:", word_count)

if word_count <= 300:
    print("Word limit: PASS")
else:
    print("Word limit: FAIL - reduce the memo")