# Question for PEER: tenure's common sample for own-performance and peer comparisons

**Date:** 3 December 2026  
**From:** Charles and NVECTOR  
**Purpose:** Resolve one sample-coverage question needed to finish Chapter 3.

## The question

**Of the 389 people in the retained departmental-peer figure, how many also have a usable own-career publication rate in the same decision year, and how many of those people have each recorded outcome?**

The current draft reports 280 people with an own-career rate among the earlier 391 resolved cases. Two of the 391 lack a usable peer measure, leaving 389 people, including 191 recorded promotions. We do not yet know whether either of those two excluded cases is among the 280. Do not assume the intersection is 280 or subtract two without checking the IDs.

## Start here

- Current Word draft: [20261202_Ch3_tenure_section_DRAFT.docx](/Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/5-Manuscript/03_Data_and_Empirics/drafts/20261202_Ch3_tenure_section_DRAFT.docx).
- Your earlier response: [20261113_PEER_Response_Ch3_tenure.md](/Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/5-Manuscript/03_Data_and_Empirics/notes/20261113_PEER_Response_Ch3_tenure.md).
- Historical preparation code: [decision_hero_prep.py](/Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/tenure/tenure_pipeline/decision_hero_prep.py).
- Historical figure script: [tenure_pass_a_decision_hero.py](/Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/tenure/scripts/tenure_pass_a_decision_hero.py).

Your November response identifies the 2 September decision-year run, with whole-department leave-one-out career publication rates, as the source of the 391/389/280 counts. The **current draft presents ten equal-width bins**, with a ten-quantile-bin alternative described in the text; your earlier response discussed sixteen quantile bins. Confirm the relevant cohort identity rather than silently substituting an older figure merely because totals match.

## Please return

1. The exact intersection count: usable own performance **and** usable departmental peer performance among the retained 389.
2. Recorded promotions and attrition in that intersection, and the corresponding counts among the 389 excluded for unavailable own performance.
3. Whether either of the two peer-missing cases from the 391 had a usable own rate. This should reconcile the reported 280 with the final intersection.
4. The saved files and join keys supporting those counts. Distinguish historical artifacts from any read-only reconstruction using current code. Explain what constitutes a usable rate; distinguish a legitimate zero from missing or undefined values.
5. A short explanation of why own rates are unavailable. Your earlier response identifies HIGH/MEDIUM focal match eligibility versus a HIGH-only career-rate file; verify how much of the actual missingness this explains instead of assigning every missing rate to that cause.
6. Suggested manuscript wording stating the common sample and its limits. If there is an existing own-performance figure for precisely that sample, identify it; otherwise say that a new figure is needed.

Use the existing career-publication-rate definition and decision-year convention. Preserve the broader departmental roster when identifying the focal-person intersection: restricting the people plotted must not silently redefine their peers.

## Scope

This is a focused evidence check, not authorization to change the outcome rules, extend publication coverage, scrape data, choose performance bands, or regenerate canonical figures. Do not edit the Word draft. Missing own performance must not be coded as zero.

The existing 389-person peer figure can remain as a descriptive result. A directly comparable own-performance/peer pair would need the verified common sample, with any additional exclusions reported. We will decide what to display after seeing the counts.

Save your answer beside this note as **20261203_PEER_Response_Ch3_tenure_common_sample.md**. If required files are elsewhere or unavailable, identify them precisely and leave the count open.

