# PEER response: tenure common sample for own performance and peer comparisons

**Date:** 3 December 2026  
**To:** Charles and NVECTOR  
**Evidence check only.** The Word draft was not edited. No figure was written. Missing own rates were not coded as zero.

The retained departmental-peer figure is the 17 November 2026 ten equal-width bin plot, `HERO_tenure_ew10_decision_dept_loo_infHM_canonical`. Its saved binned table sums to **389** people and **191** promotions. The preparation block in that file is the same cohort as the 2 September sixteen-quantile plot: 391 resolved cases, the same assistant-year histogram, 280 with an own rate, 2 dropped for a missing peer rate, then 191 promotions and 198 attrition. Binning changed. The people did not.

## 1. Intersection

**279** of the 389 have a usable own-career publication rate in the same decision year and a usable departmental peer rate.

## 2. Outcomes

| Group | People | Promoted | Attrition | Of the attrition, off the tenure track |
|---|---:|---:|---:|---:|
| Own rate and peer rate | 279 | 146 | 133 | 36 |
| In the 389, own rate unavailable | 110 | 45 | 65 | 11 |
| Retained peer figure | 389 | 191 | 198 | 47 |

Off the tenure track is a subset of attrition, not a third outcome. 146 + 45 = 191 and 133 + 65 = 198.

## 3. The two people dropped from the 391

Both are attrition, so the peer figure’s promotion count stays 191. They are not the same on the own-rate question.

| faculty_id | Match | Own career rate in the decision year | In the reported 280? |
|---|---|---|---|
| `george_mason_university\|ms isa` | HIGH | yes (0.476 works per career year) | yes |
| `mississippi_state_university\|shaowei wang` | MEDIUM | no career row | no |

The reported 280 is the resolved cohort, before the peer-rate drop. Removing the one person who had an own rate but no peer rate leaves **279**. The other excluded person was already outside the 280. Subtracting both excluded people from 280 would be wrong.

## 4. Files, keys, and what “usable” means

**Historical artifacts, not recomputed here**

- Peer figure and its counts: `3-Master_Plan/re_entry/HEROs_and_PASSes/tenure_sandbox/hero/HERO_tenure_ew10_decision_dept_loo_infHM_canonical_provenance.json` (date in the file: 2026-11-17) and `HERO_tenure_ew10_decision_dept_loo_infHM_canonical_binned.csv`.
- The 280 with an own rate, and the own-performance plots of those 280: `HERO_tenure_q10_decision_own_career_infHM_provenance.json` and `HERO_tenure_q16_decision_own_career_infHM_provenance.json` (both 2026-09-02). Those plots keep 146 promotions and 134 attrition.
- Cohort file for the 391, with `pubs_per_career_year` already stored: `tenure/tenure_pipeline/decision_year_cohort.jsonl` and `decision_year_cohort_meta.json` (built 2026-09-02). The column `poolq_loo_mean` in that file is the older assistant-only pool. It is not the departmental peer rate in the retained figure.

**Read-only reconstruction**

No person-level file of the 389 was saved with both rates. The intersection was counted by running `prepare_decision_hero_persons` in `tenure/tenure_pipeline/decision_hero_prep.py` in memory, with `x_metric="decision_loo"`, on the two inputs named in the provenance: `faculty_panel_with_pools.jsonl` and `author_year_career_master.jsonl`. Nothing was written. The function returned the saved preparation counts exactly: 391, 280, 191, 200, 389, and 2 dropped.

Join key: `faculty_id`, then the decision year, which is that person’s last assistant year.

A usable rate is `pubs_per_career_year` when that value is present, including a legitimate zero. A missing row and an undefined rate are both null. They are not entered as zero. In this intersection, none of the 279 own rates is exactly zero. The rate is cumulative counted works divided by years since the first counted publication. In the first publication year the age is 0 and the rate is null.

The peer rate is the mean of other faculty’s career rates on the whole department roster in that year. People without a rate are left out of the mean. Restricting the 389 to the 279 does not change who those peers are.

## 5. Why 111 of the 391 have no own rate

The career file used for this run contains HIGH matches only (`author_year_career_master_meta.json`: 3,630 authors, all HIGH; the note says MEDIUM has no works rows). That explains most of the gap and not all of it.

| Why there is no usable own rate | People in the 391 | Of those, still inside the 389 |
|---|---:|---:|
| MEDIUM match, no career rows | 95 | 94 |
| HIGH match, decision year after the last year in the career file | 9 | 9 |
| HIGH match, decision year before the first year in the career file | 5 | 5 |
| HIGH match, no career rows | 1 | 1 |
| HIGH match, decision year is the first publication year, so the rate is undefined | 1 | 1 |
| Total without an own rate | 111 | 110 |

Every MEDIUM person in the 391 lacks an own rate. Of the 296 HIGH people, 280 have one and 16 do not. The sixteen are inside the 389. Their decision year falls outside the years the career file stores, or on the first publication year, or they have no career rows at all.

## 6. Wording, and the figure that would match

Suggested sentence, not inserted into the draft:

> Of the 389 people with a departmental peer rate, 279 also have their own career publication rate in the decision year: 146 were promoted and 133 were not. The other 110 remain in the peer figure and have no usable own rate, so they cannot be placed on an own-performance axis. One further resolved case has an own rate but no peer rate and is already outside the 389.

The saved own-performance figures (`HERO_tenure_q10_decision_own_career_infHM` and the sixteen-bin sibling) plot the **280**, not the 279. The extra person is the attrition case with an own rate and no peer rate. Promotion counts match the common sample (146). Attrition does not (134 in that figure, 133 in the intersection). A figure of own performance and peer rate on the same 279 people does not exist yet. The existing 389-person peer figure can stay as the descriptive peer result.

## What this check did not do

No outcome rule was changed. Publication coverage was not extended. The departmental roster was not narrowed. No canonical figure was regenerated.
