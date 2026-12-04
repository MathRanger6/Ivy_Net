# Question for PEER: tenure department and decision-year coverage

**Date:** 3 December 2026  
**From:** Charles and NVECTOR  
**Purpose:** Close the department/year coverage placeholder in Chapter 3.

## The question

**How many distinct departments, and which decision years, actually contribute to (a) the retained 389-person peer sample and (b) its 279-person common sample with usable own performance?**

The collection target of 168 departments and the full panel's 2000–2024 span do not establish coverage in either analytical sample. We need the coverage of the people actually retained.

## Start here

- Your completed common-sample check: [20261203_PEER_Response_Ch3_tenure_common_sample.md](/Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/5-Manuscript/03_Data_and_Empirics/notes/20261203_PEER_Response_Ch3_tenure_common_sample.md).
- Updated Word draft: [20261202_Ch3_tenure_section_DRAFT.docx](/Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/5-Manuscript/03_Data_and_Empirics/drafts/20261202_Ch3_tenure_section_DRAFT.docx), especially the coverage placeholder in X.8.
- The retained figure is the 17 November ten-equal-width-bin departmental leave-one-out plot, `HERO_tenure_ew10_decision_dept_loo_infHM_canonical`. Use the same reconstruction and inputs you just checked.

## Counts already resolved

- Peer sample: **389 people, 191 promotions, 198 attrition outcomes**.
- Common sample: **279 people, 146 promotions, 133 attrition outcomes**.
- Peer-sample cases without own performance: **110 people, 45 promotions, 65 attrition outcomes**.

Keep these outcome and sample definitions fixed. The decision year is the last observed assistant year, not necessarily the year of the tenure decision or the first appearance of a promoted title.

## Please return

1. For each of the two samples: distinct department count, earliest and latest decision year, number of distinct decision years, and number of distinct department–decision-year combinations.
2. Counts of people and recorded promotions by decision year, showing any gaps inside the reported range. Provide equivalent counts by department so we can see whether the common-sample restriction removes entire departments or mainly removes people within them.
3. The number of departments represented in the 389 but absent from the 279, if any. Briefly identify any substantial concentration of cases in a small number of departments or years; this is descriptive accounting, not a new significance test.
4. The department identifier and decision-year fields used, plus the source files and code locations. Distinguish historical saved evidence from current read-only reconstruction. Flag any missing department/year values and reconcile all totals.
5. One proposed manuscript paragraph stating the actual coverage and the effect of restricting to the common sample.

Count departments using the analytical grouping key, rather than assuming that distinct names, URLs, or universities are interchangeable. Flag an obvious identifier ambiguity if found; do not launch a full institutional-identity audit.

## Scope and response

This is another focused evidence check. Do not change outcome rules, scrape data, extend publication coverage, choose performance bands, regenerate figures, or edit Word. Restrict focal cases without changing the departmental roster or recomputing their peers on the smaller focal sample.

Save your response beside this note as **20261203_PEER_Response_Ch3_tenure_department_year_coverage.md**. If convenient, save the aggregate department and year counts as two clearly named companion CSVs. No new person-level export is needed. If a count cannot be verified, identify the missing evidence and leave that item open.

