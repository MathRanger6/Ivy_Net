# Questions for SCOUT: Chapter 3 basketball evidence check

**Date:** 3 December 2026  
**From:** Charles and NVECTOR  
**Purpose:** Resolve the remaining basketball methods questions from saved code, data, and run records, so Charles does not have to reconstruct them from memory.

## Scope and requested deliverable

We are finishing the dissertation data and empirics chapter. Preserve the substantive explanations of the work. This is an evidence check of the existing canonical analysis, not a request for a new parameter sweep, a new performance metric, or replacement figures.

Please answer the numbered questions below in a response note beside this file, named `20261203_SCOUT_Response_Ch3_basketball_evidence_check.md`. For each answer, provide:

- What the retained analysis actually did, supported by a specific file, code location, saved command, or run artifact.
- Whether the evidence concerns the historical figure-producing run or only the current code.
- Any correction needed in the current draft, with suggested manuscript wording.
- Anything still unknown, distinguishing an essential dissertation issue from a future-paper audit.

Do not treat an intended workflow as proof that it was executed. If an answer cannot be recovered, say so and give us a precise placeholder. Please do not edit the Word draft or overwrite historical caches and figures.

## Read these first

- Current basketball Word draft: [20261202_Ch3_basketball_section_DRAFT.docx](/Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/5-Manuscript/03_Data_and_Empirics/drafts/20261202_Ch3_basketball_section_DRAFT.docx).
- Your earlier response: [20261113_SCOUT_Response_Ch3_basketball.md](/Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/5-Manuscript/03_Data_and_Empirics/notes/20261113_SCOUT_Response_Ch3_basketball.md).
- Canonical own-performance reproduction: [provenance.json](/Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/3-Master_Plan/re_entry/jazz_night/04_canonical_naive/provenance.json).
- Canonical B2 run: [EW10 provenance](/Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/3-Master_Plan/re_entry/HEROs_and_PASSes/sports_sandbox/b13_sports_heroes/HERO_ew10_allt_min20_mg10_9_21_last_ps_b13_parity_ew10_loo_lastps_ever_provenance.json).
- Earlier decisions and source history: [SCOUT_and_COMPASS_Q_and_A.md](/Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/3-Master_Plan/re_entry/SCOUT_and_COMPASS/SCOUT_and_COMPASS_Q_and_A.md).

## What is already confirmed

The saved own-performance Q16 CSV and peer-environment B2 EW10 CSV both sum to **22,795 players and 615 recorded draft selections**, approximately **2.70%**. NVECTOR checked the totals directly on 3 December; draft counts were recovered as bin size times saved draft rate and agreed with integer counts to numerical precision.

The declared settings are **2009–2021; PPM standardized within season; all colleges; final eligible observed season per player; at least 20 total recorded minutes; more than 10 captured team games; ever-drafted labeling through the register ending in 2021**. The canonical reproduction records a maximum-minutes-team choice when needed in the final season.

Equal totals do not by themselves prove identical player membership. That is part of Question 2.

**Source acquisition is settled:** Charles confirms that he downloaded the draft register from Matt OP's Kaggle dataset, *NBA Draft Basketball Player Data 1989–2021*. The retained file was independently verified as byte-for-byte identical to that release: 1,922 rows and 24 columns. The publisher credits Basketball-Reference. Do not reopen the download-route question or substitute hoopR as the source of this draft register. The original acquisition date remains unverified.

## Questions needed to finish the dissertation account

### 1. What matching and human-review work was actually completed?

When a draft record failed to match automatically or produced an ambiguous candidate, what happened next? Locate evidence of completed manual review, accepted corrections, rejected matches, college aliases, player-name normalization, and year checks. Your November response establishes that QA exports and review pause points existed; does the saved record establish which reviews were actually performed?

Identify the lookup file used for the canonical figures. Explain how unresolved matches affected the outcome labels. In particular, distinguish a player with no recorded draft match from a verified undrafted player.

Recover linkage counts if they are readily available, separating draft records outside the observed college population, matched college players, unresolved potentially eligible college matches, and matched players later excluded by analysis filters. Do not divide 615 by all 1,922 register records and call that the linkage success rate. We need a defensible description of the work; a full false-match audit can remain for the paper.

### 2. Can we recover the sample flow and verify that both figures use the same players?

Use the exact historical input or a demonstrably matching frozen source. Locate saved counts first. If a lightweight, read-only reconstruction is needed, keep its outputs separate and document which source it reconstructs.

Please recover, where possible:

1. Game-level rows in 2009–2021, before and after removal of placeholder player names.
2. Team-seasons and game-level rows before and after the more-than-ten-games requirement.
3. Player-team-seasons before and after the 20-total-minute requirement.
4. Rows lacking a defined own-performance or peer measure, and any resulting exclusions.
5. The final-season and multiple-team reductions to 22,795 unique players, including 615 drafted players.

Label the unit of every count. Confirm identical player IDs and outcome labels between the canonical naïve and B2 figures if player-level artifacts allow it; otherwise state that only matching totals and specifications have been verified. Do not substitute the 2011–2021 Jazz sample or another performance metric.

Unavailable intermediate counts may remain placeholders. A discrepancy in the final sample or outcome needs our attention now.

### 3. Who actually contributes to the peer mean, and in what order are the filters applied?

Resolve an apparent difference between accounts. Your November response says the leave-one-out mean was recomputed before a later minimum-minutes filter. The current draft says the game and minute restrictions precede peer construction. Both could describe different stages if the source cache had already been filtered.

Trace the historical cache construction as well as the plotting script. Establish:

- Whether teammates below 20 recorded minutes could contribute to a retained player's peer mean.
- Whether team-seasons with ten or fewer games had already been excluded.
- Which population supplies the mean and standard deviation for within-season PPM standardization.
- Whether the peer environment is constructed on the team-season roster before reducing focal observations to final seasons.
- Whether winsorization changes peer-axis values only, and where it occurs relative to binning and other transformations.

Give us the correct plain-language description for the retained figures. Keep **B2, the leave-one-out teammate mean**, distinct from the full-team mean, own performance minus a peer mean, and roster pressure.

### 4. What do “final observed season” and “ever drafted” mean in this exact run?

Confirm the selection order for the last eligible season and the maximum-minutes team. Does the outcome lookup attach draft status irrespective of draft year, and does the retained data allow a player to appear as drafted before the season used to represent him?

The draft already explains that careers continuing beyond 2021 can have later draft outcomes missing from the register. Identify any additional material qualification needed. Do not silently restrict the cohort, extend the register, or replace the figures; report any proposed change for discussion first.

### 5. Does the source and coverage description need any essential correction?

Confirm whether recorded games against non–Division I opponents contribute to team-season PPM totals and whether such opponents' player records can enter the eligible population after the captured-games filter. Avoid describing the sample as a complete Division I census unless the evidence supports that.

Check that the draft distinguishes the ESPN box-score acquisition route from the Kaggle draft register. Provide the existing source records or citations we should use, including dataset/software versions only where recoverable. We do not need to reconstruct an unrecorded download date to finish this section.

## Required comparison still to be produced

The chapter requires a **same-performance, different-peers comparison**. This remains a strong dissertation placeholder, not a finding. Please identify any existing saved analysis that could support it on the canonical PPM sample, with its actual band definitions, counts, and peer axis. If none matches, say so. Do not label a broad top-percentile group as holding performance fixed, choose bands to manufacture a downturn, or launch new sweeps under this request.

## Details that can remain with the future paper

A complete linkage-error audit, new metric comparisons, broader threshold and band searches, alternative windows, and extensive robustness checks need not delay the dissertation description. Preserve useful findings and their sources, but clearly separate them from issues that change the meaning of the figures we are presenting.

Please finish your response with: **(1) corrections needed now, (2) placeholders safe to retain, and (3) any one decision Charles must make next.**



## 8 December 2026 addition — Recover the PPM comparisons by player position

Charles recalls comparing points-per-minute distributions across guards, forwards, and centers, both overall and separately for drafted and non-drafted players, and finding them visually very similar. We have added the approved explanation in X.5 of the basketball Word draft, immediately after the performance definition, with an OPEN verification placeholder. This is an author-recalled diagnostic pending artifact verification, not a completed significance or equivalence test and not evidence that position has no independent association with draft selection.

Please locate the existing plots and their generating notebook/script, saved data, and configuration. Report:

1. Exact plot paths and which displays show the overall, drafted, and non-drafted comparisons. Distinguish saved results from code that was never run.
2. Season window, colleges included, games/minutes thresholds and their units, and whether the observations are all player-seasons or one final season per player; treatment of multiple teams and duplicate observations.
3. Whether the plotted measure is raw PPM or season-standardized PPM; ratio of season totals versus another aggregation; any trimming/winsorization and when it was applied.
4. Position source, category definitions, handling of hybrid/missing positions, and whether categories are mutually exclusive. State counts by position and draft-status group.
5. Draft lookup/version and outcome-window definition. Explain whether non-drafted means no matched draft record or another definition.
6. Whether the plots support the recalled visual similarity and whether any formal tests were actually performed. Report visible differences and limitations candidly; do not infer statistical equivalence from similar-looking curves.
7. Whether the original plots use the current canonical cohort (2009–2021, all colleges, more than ten captured team games, at least 20 season-total minutes, final eligible season, recorded draft outcome through 2021). If they precede the fragmentary-season correction or use different filters, identify the difference and recommend how to qualify the paragraph. Do not silently apply the historical result to the current sample.

Respond in a dated addendum to your existing basketball evidence-check response, referring to this heading and supplying specific evidence paths. If no artifact is recoverable, retain the placeholder and identify what remains unknown. Locate existing evidence first; no new sweep, regeneration, manuscript edit, or alteration of historical outputs is requested by this note.
