# Basketball evidence update and pending decisions

**Date:** 3 December 2026  
**Working document:** `../drafts/20261202_Ch3_basketball_section_DRAFT.docx`  
**Evidence:** [SCOUT's response](20261203_SCOUT_Response_Ch3_basketball_evidence_check.md)

## Changes authorized by Charles

Add the supported sample-construction counts and linkage explanation to the Word draft, preserving the substantive methods explanations, figures, and required same-performance/different-peers comparison. The first update used seven targeted paragraph replacements, including the internal update date. A subsequent three-paragraph update resolved the 174-player accounting and removed its obsolete placeholders. The working filename remains unchanged.

The added flow counts are a later reconstruction of the pipeline, not a contemporaneous log of the original figure-producing run. The final 22,795 players and 615 draft selections match the saved canonical totals. SCOUT also reports identical player IDs between the current reconstruction and the saved naïve membership; this does not establish a complete historical row-level outcome/peer-value comparison for B2.

## The 174 linked players absent from the analytical sample — resolved

The lookup contains 789 linked ESPN athlete IDs; 615 appear in the final sample and 174 do not. SCOUT's subsequent record-level classification, checked by NVECTOR on 3 December, accounts for all 174:

- **173:** recorded college seasons occur only before 2009, outside the analytical window.
- **1:** Ricky Ledo (ESPN athlete ID 2991143), linked to the 2013 draft, has no qualifying recorded college playing time.

The 173 window exclusions have draft years 2005 (36), 2006 (42), 2007 (47), 2008 (47), and 2009 (1). All 174 have ESPN records somewhere in the source collection. None enters the eligible player-season panel, so none is lost at the subsequent leave-one-out or final-season stage.

Evidence: [SCOUT's record-level breakdown](_scratch_missing_lookup_174_breakdown.csv). The filename is retained as supplied; the file was not deleted, moved, or added to the dissertation appendix.

Charles initially recalled reviewing every case and suspected non-NCAA pathways explained the 174. The record check instead identifies 173 pre-window cases and one case lacking playable college-performance data. This resolves the sample-accounting question without making a claim about the total extent of his manual review.

### Ricky Ledo: linked outcome without qualifying performance

Charles investigated Ledo and brought the explanation to SCOUT. Providence's contemporary announcement confirms that the NCAA did not permit him to compete in 2012–13, that he practiced with the team without appearing in games, and that he was selected in the 2013 draft. [Providence College Athletics, “Ricky Ledo Selected In The Second Round Of The NBA Draft,” published June 28, 2013](https://friars.com/news/2013/6/28/Ricky_Ledo_Selected_In_The_Second_Round_Of_The_NBA_Draft).

An NBA account identifies academic ineligibility as the reason he did not play. [Cleveland Cavaliers, “Slightly Different Draft Facts,” June 25, 2013](https://www.nba.com/cavaliers/features/draft-facts-130625).

NVECTOR inspected the retained raw ESPN CSV directly. Its only row for athlete 2991143 is dated January 16, 2014, with season 2014, a blank minutes field, and did_not_play=True. Under the existing aggregation, the minutes total is zero and fails the 20-minute floor. This should be described as one retained record with no qualifying playing time, not evidence of a game actually played or an observed college season. The external account supports why there is no substantive college-performance record; it does not independently explain why the raw feed contains that later roster entry.

The chapter now accounts for the 173 window exclusions and one no-playing-time exclusion. This worked example and its external sources remain in the notes. A match score of 100 alone is not proof of correct linkage, and resolving these exclusions does not validate every other lookup match.

### Manual-review extent remains separate

The nine saved review labels show that manual review occurred. They do not establish the number of cases Charles actually reviewed. The 91 college-name mapping entries are additional evidence of reconciliation work, not a count of reviewed people. The full review-history and linkage-error audit remain future-paper work.

## Why the top 7% was useful

Charles recalled that, with a final-sample recorded draft share of approximately 2.7%, examining the top 7% of own performance prevented the much larger population of low-draft-probability players from obscuring meaningful shape in the peer-environment plot.

This is a rationale for a high-performer descriptive slice. It neither defines draft locks nor establishes equal own performance within the slice. The choice remains open for discussion. No existing plot was replaced, no new band was chosen, and no new analysis was run in this editing task.

The dissertation still requires the same-performance/different-peers comparison. Its strong placeholder remains in the draft. A broad high-performer plot and a narrower conditional comparison can serve different explanatory purposes; neither should be substituted for the other without discussion.

## What remains open

- Player-team-season count before the minute restriction and remaining sample-flow details.
- Complete historical row-level validation of the B2 measures.
- Final band definitions and figure for the required conditional comparison.
- Citation completion through Zotero; no bibliographic fields were changed.

The full linkage-error audit and broader robustness experiments remain future-paper work. The current draft's descriptions of peer construction and outcome coverage already agree with the detailed SCOUT findings and were preserved. SCOUT's closing filter-order sentence is internally inconsistent; his detailed account and the inspected aggregation code support applying the game and minute restrictions before the canonical peer calculation.

