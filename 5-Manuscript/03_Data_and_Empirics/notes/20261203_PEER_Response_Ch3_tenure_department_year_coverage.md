# PEER response: tenure department and decision-year coverage

**Date:** 3 December 2026  
**To:** Charles and NVECTOR  
**Evidence check only.** The Word draft was not edited. No figure was written. Outcome counts are the ones already fixed: 389 / 191 / 198 and 279 / 146 / 133.

These counts are the focal people in the retained peer sample. They are not a count of scraped departments, and they do not shrink the peer roster. A person kept in the 279 still has the same departmental peers as in the 389.

## 1. Coverage of the two samples

| | 389 with a peer rate | 279 with a peer rate and an own rate |
|---|---:|---:|
| People | 389 | 279 |
| Promotions | 191 | 146 |
| Attrition | 198 | 133 |
| Distinct departments | **46** | **41** |
| Earliest decision year | 2000 | 2000 |
| Latest decision year | 2023 | 2023 |
| Distinct decision years | 23 | 23 |
| Distinct department–decision-year combinations | **151** | **130** |

The only empty year inside 2000–2023 is **2001**, in both samples. No retained decision falls in 2024. The panel’s 2000–2024 span is wider than the years that actually appear.

The collection list has 168 departments. Forty-six of those department identifiers contribute a person to the 389. That is the coverage of the analytical sample, not a statement that the other departments have no saved pages.

## 2. By year, and by department

People and promotions by decision year are in `20261203_PEER_tenure_coverage_by_decision_year.csv`. The year totals add to 389 and 191, and to 279 and 146. Attrition adds to 198 and 133.

The early years are thin. The year 2000 has 2 people, both attrition. The year 2004 has 1 person. The years 2021–2023 hold 112 of the 389 people (32, 45, and 35) and 65 of the 279 (15, 30, and 20). The single largest year is 2022, with 45 people in the peer sample and 30 in the common sample.

People and promotions by department are in `20261203_PEER_tenure_coverage_by_department.csv`. Those rows add to the same person and promotion totals. The common-sample restriction removes **5 departments entirely** and removes other people from departments that remain.

| What the restriction does | Departments | People | Promotions |
|---|---:|---:|---:|
| Department disappears | 5 | 6 | 1 |
| Department remains, at least one person loses an own rate | 28 | 104 | 44 |
| Department unchanged in headcount | 13 | 279 of the people who stay are in the 41 remaining departments | 146 |

Thirty-three departments lose at least one person. The largest losses inside departments that remain are Purdue (30 to 18), Michigan (19 to 8), Virginia (15 to 6), Georgia Tech (30 to 22), and MIT (32 to 25).

The five departments present in the 389 and absent from the 279 are Colorado School of Mines (2 people, 1 promotion), Arizona State (1), Binghamton (1), Montana State (1), and UC San Diego (1).

## 3. Concentration

No department dominates the sample. The largest, MIT, has 32 of the 389 people (26 promotions). The next two are Georgia Tech and Purdue, with 30 each. The ten largest departments hold 205 of the 389 people, about half. Seven departments contribute only one person to the 389. Five contribute only one person to the 279.

This is a description of the counts, not a test.

## 4. Identifiers, files, and reconciliation

The department key is `uni_slug`, the same field that builds the department roster in `build_dept_year_rosters`. The decision year is `decision_year` on the person row from `prepare_decision_hero_persons` in `tenure/tenure_pipeline/decision_hero_prep.py`. That year is the last observed assistant year.

Every one of the 389 has both fields. Every `faculty_id` begins with that person’s `uni_slug`. Among these 46 slugs, each slug has one university name, and no university name is attached to two slugs. Slug spelling is not uniform across the school list (`uc_riverside` beside `university_of_california_san_diego`). In this sample those are different departments, not two identifiers for one department. No full identity audit was done.

**Saved evidence.** The 17 November provenance and binned table establish the 389 and the 191 promotions. They do not record departments or decision years. The 2 September own-rate provenance establishes the 280, which is not this 279.

**Read-only reconstruction.** The same in-memory call as the common-sample check, on `faculty_panel_with_pools.jsonl` and `author_year_career_master.jsonl`. It again returned 389 people, 191 promotions, and 198 attrition, and 279 people, 146 promotions, and 133 attrition. University names were read from those same panel rows. No person-level file was written. The two CSVs are the aggregates only.

## 5. Proposed paragraph

Not inserted into the draft:

> The 389 people with a departmental peer rate come from 46 departments and 151 department-years. Their decision years, the last year each person is observed as an assistant, run from 2000 through 2023. No retained case falls in 2001, and none falls in 2024. The 279 who also have an own career rate come from 41 of those departments and 130 department-years, over the same span, still with no case in 2001. Five departments drop out entirely, accounting for 6 people and 1 promotion. The other 104 people without an own rate remain inside departments that stay in the sample. The peer group for each retained person is unchanged.

## What this check did not do

No outcome rule was changed. No pages were scraped. The peer roster was not recomputed on the 279. No figure was regenerated.
