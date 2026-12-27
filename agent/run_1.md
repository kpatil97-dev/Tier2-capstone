# Part D.2: Guided AI Run

## Purpose

To evaluate whether providing the agent specification and grounding pack improves the AI assistant's ability to recommend Tier-2 districts using verified project data.

## Assistant Used

ChatGPT

## Message 1: Agent Specification and Grounding Pack

[PASTE YOUR EXACT FIRST MESSAGE HERE]

This must include the complete contents of:

- agent/agent_spec.md
- agent/grounding_pack.md

Do not replace the original message with a summary.

## Message 2: Exact User Question

Which ten Tier-2 districts should the brand shortlist for launch, and which of them are safe under any reasonable weighting?

## Assistant Reply (Verbatim)

### 1. Executive Summary

The brand should use the 10 districts in the base-case ranking as its initial launch shortlist, but should not treat all ten as equally robust candidates.

The project confirms that six districts remain in the top 10 across all four weighting scenarios. These are the strongest candidates in terms of ranking stability.

However, the supplied grounding pack does not identify those six districts individually. I would not label any particular district as definitively stable without the scenario-level results.

### 2. Top 10 Districts to Shortlist

Based on the verified base weighted scores:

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

### 3. Which Districts Are Safe Under Different Weightings?

6 of 10 are confirmed stable as a group.

The project establishes that six districts retain their top-10 positions across all four weighting scenarios.

But there is an important distinction:

1. Ranking stability: A district stays in the top 10 when weights change.
2. Commercial safety: A district has validated demand, purchasing power and viable distribution economics.

The first is supported by the project findings. The second has not been established.

I cannot reliably name the six stable districts from the summary data provided.

### 4. Business Risks

Before selecting launch locations, leadership should consider:

1. **Synthetic data:** These results are analytical outputs from a synthetic dataset, not actual Indian market statistics.
2. **Income exclusion:** Per-capita income receives zero weight, so high scores do not necessarily imply strong purchasing power.
3. **Potential double-counting:** Internet adoption and income have a correlation of 0.8077. This warrants checking for overlapping economic signals.
4. **Distribution feasibility:** The model does not establish logistics costs, retailer access or distribution economics.
5. **Consumer demand:** Demographic attractiveness does not prove purchase intent or repeat demand.

### 5. Recommended Next Steps

My recommendation to leadership is:

1. Retain all ten districts as the initial screening shortlist.
2. Prioritise the six confirmed scenario-stable districts once their identities are verified.
3. Treat the remaining four as more sensitive candidates.
4. Validate consumer demand, purchasing power and distribution feasibility before approving launches.

### 6. Final Recommendation

Shortlist all ten districts, but do not approve ten launches.

The six scenario-stable districts should receive first priority for commercial due diligence. The other four should remain conditional candidates.

To identify the exact six, please share `outputs/part_c_results.txt` or the four scenario-level rankings. That will allow me to produce a definitive stable-versus-borderline district table without guessing.