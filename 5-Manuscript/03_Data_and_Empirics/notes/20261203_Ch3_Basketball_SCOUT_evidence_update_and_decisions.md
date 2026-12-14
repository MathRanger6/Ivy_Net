# Basketball proofreader checklist

Current as of 14 December 2026. The IDs match the notes printed beside the relevant passages in Word. When an item closes, record the evidence or decision here and retire its Word note.

## Required for dissertation

- [ ] **MBB-01** (X.3, Documentation). The draft register was obtained from Matt OP on Kaggle, whose release credits Basketball-Reference. Complete the Chicago 16 author-date citations for the register, ESPN box scores and the collection tools used.  
  **Done when** — Verify the citations and bibliography in the assembled chapter.  
  **Evidence** — Source register and SCOUT evidence. See the linked records below.

- [ ] **MBB-05** (X.5, Editorial). At chapter assembly, assign the position-comparison figure its final number and check its caption and cross-references against the assembled figure sequence.  
  **Done when** — Replace X.X and verify the figure references at assembly.  
  **Evidence** — Position comparison and chapter figure sequence. See the linked records below.

## Decision for Charles and Alex

- [ ] **MBB-03** (X.4, Decision). The main sample flow is established. Decide whether the dissertation also needs the count before the 20-minute floor, a fuller accounting of missing measures and multiple-team cases, or an individual-record check against the original full-sample peer figure. Record the decision and any additional counts requested.  
  **Done when** — Record the scope decision and any requested additional counts.  
  **Evidence** — Sample flow and historical figure records. See the linked records below.

## Future paper — beyond dissertation scope

- [ ] **MBB-02** (X.3, Research). All 174 linked draftees absent from the final sample have been accounted for. For the paper, reconstruct the extent of manual review and evaluate linkage errors. The nine surviving candidate labels establish a documented minimum.  
  **Done when** — Archive the review evidence and document the audit coverage.  
  **Evidence** — SCOUT evidence and manual-review record. See the linked records below.

- [ ] **MBB-04** (X.7, Research and coding). The dissertation reports the final-season comparison through 2021. For the paper, pursue the game histories, opportunity and peer exposure over time, player profiles from principal component analysis, and extended draft follow-up. The exploration records preserve the analyses already tried.  
  **Done when** — Identify the analyses selected for publication and verify the reported results against the exploration records.  
  **Evidence** — TOP7 and PCA branch records. See the linked records below.

## Completed in the dissertation draft

- [x] The 174 linked players absent from the analytical sample are accounted for.
- [x] The top-7% figure pair uses the same 1,596 players (Figure X.3).
- [x] Figure X.4 shows where draftees fall across the scoring distribution. Figure X.5 reports the eight-bin comparison within the 1–2 and 2–3 standard-deviation bands.
- [x] The position comparison is present. MBB-05 concerns final numbering.

[Data sources](20261113_Ch3_MBB_DATA_SOURCES_register.md), [SCOUT evidence](20261203_SCOUT_Response_Ch3_basketball_evidence_check.md), [position comparison](20261209_PEER_Response_Ch3_PPM_by_position.md), [top-7% exploration](../../../3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md), and [player-profile exploration](../../../3-Master_Plan/Branch_Documents/MBB-PCA-01_player_profiles.md).

## Evidence history from 3 December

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

This is a rationale for a high-performer descriptive slice. It neither defines draft locks nor establishes equal own performance within the slice. The choice was still open on 3 December. No existing plot was replaced, no new band was chosen, and no new analysis was run in this editing task.

On 3 December the draft carried a placeholder for the required same-performance/different-peers comparison. Figure X.5 now supplies that comparison. A broad high-performer plot and a narrower conditional comparison can serve different explanatory purposes; neither should be substituted for the other without discussion.

## Items open on 3 December

- Player-team-season count before the minute restriction and remaining sample-flow details.
- Complete historical row-level validation of the B2 measures.
- Final band definitions and the conditional figure were pending on 3 December and have since been completed.
- Citation completion through Zotero; no bibliographic fields were changed.

The full linkage-error audit and broader robustness experiments remain future-paper work. The current draft's descriptions of peer construction and outcome coverage already agree with the detailed SCOUT findings and were preserved. SCOUT's closing filter-order sentence is internally inconsistent; his detailed account and the inspected aggregation code support applying the game and minute restrictions before the canonical peer calculation.

