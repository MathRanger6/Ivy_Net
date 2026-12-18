# Chapter 4 · Return to the writing

[Start](00_START_HERE.md) · [Word](../../5-Manuscript/04_Model/drafts/Ch4_Model_Shared_Working_Draft.docx) · [Desk guide](../../5-Manuscript/04_Model/notes/Chapter_4_Desk_Guide.md) · [Checklist](../../5-Manuscript/04_Model/notes/Chapter_4_Open_Work_Checklist.md) · [Alex’s comments](../../5-Manuscript/04_Model/notes/Chapter_4_Alex_Comment_Review.md) · [Run history](../../3-Master_Plan/Branch_Documents/Ch4-MODEL-01_fixed_rosters_and_selection.md)

**The chapter has a result worth explaining now.** A roster penalty can move a place from one player to another even when the average curve barely moves. We then asked whether the winners reveal the rule that selected them. On these rosters the rules often looked alike. On actual basketball outcomes neither fitted penalty improved prediction beyond scoring alone.

## Start with one paragraph

In §4.5.2, **Penalty strength and score scale**, find “A particularly interesting consequence arises when” immediately after the interpretation of Equation (4.22). This is the suggested return point from the saved copy and the discussion about full-group pressure. If Charles has already cleared it, move to §4.5.3.

**The issue to check** is whether the reader can tell what falls. With the full-roster mean a player contributes to the penalty applied to everyone on his team. Close to the threshold, with a sufficiently steep and strong penalty in a small group, his own score can fall as his performance improves. His advantage over unchanged teammates still increases because they receive the same change in penalty. Players on other teams do not share it. A lower score by itself does not establish that he lost a place.

The proposed check is local. For a score of performance minus λ times mean relevance, the smallest slope is 1 − λγ/(4n). A negative slope near θ requires λγ > 4n. Equality gives zero slope at θ alone. Leaving the focal player out of his own pressure removes this direct feedback. A choice between definitions needs a substantive argument about the setting. Do not change the whole chapter by default.

**First confirmed correction further ahead.** In §4.5.3, find “Scarcity and competitive relevance therefore enter”. The final sentence says “Figure 4-3 below”. A later paragraph already directs the reader to Appendix 4A.7. Removing the redundant final sentence would clear the misleading pointer. Keep the separate introduction immediately above Figure 4-3 in the appendix.

## Continue in reading order

| Stop and Find | What the reader needs | Check |
|---|---|---|
| §4.5.3 “Scarcity and the selection margin” | Who can actually lose a place? Introduce the consequence of moving the cutoff. Avoid defining N and K again unless the population changes. Separate experiments varying capacity alone from ones moving the threshold too. | AG-35–38. A prediction of θ from K is still open under MOD-09. |
| §4.5.4 “The group average used on the horizontal axis” | State which curve is being explained. A generic whole-group mean may be appropriate for the theory. The actual replay sorts by the other teammates’ mean standardized scoring. Whole-roster average contender weight enters SCORE. | AG-39–40, MOD-03, [run.py](../../3-Master_Plan/VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_lambda/run.py) lines 33–56. Check the bridge into §4.5.5 and both captions before changing any symbol. |
| §4.5.5 “Selection on fixed basketball rosters” | The eight peer bins stay fixed. A replacement counts one place changing hands. The rates summarize groups, while the replacement count follows individuals. | Figures 4-5a and 4-5b. [Penalty and paired winners](../../3-Master_Plan/VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_lambda/paired_results.csv) and [Temperature and selection](../../3-Master_Plan/VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_temperature/settings.json). |
| §4.6 “Generating artificial groups with controlled sorting” | The six-player example explains how peers change. The detailed assignment process belongs with Levine–Gates. | [Chapter 4 to 5 handoff](../../5-Manuscript/04_Model/notes/Ch4_to_Ch5_Assignment_Math.md) and MOD-11. Verify the later chapter target once it exists. |
| §4.7 “What the completed mechanism experiments establish” | Replace any surviving progress-report language with the scientific question. Name the response in each comparison. Distinguish counts, fractions of places and rates among candidates. | AG-41–46. Preserve the denominator comparison in §4.7.4. |
| §4.8 “Estimating roster pressure and testing draft predictions” | Explain the change from known synthetic rules to unknown actual decisions. State what was supplied, estimated, kept fixed and withheld. Check whether the December 17 M2 comparison is included before describing the chapter as covering all three. | AG-47–50 and AG-57. [NLBWU §§3–6](../../3-Master_Plan/re_entry/Ch4_Now_Lets_Back_Way_Up.md), [December 17 observed design](../../3-Master_Plan/VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_observed_loo/design.md), MOD-09 and MOD-13. |
| Appendix 4A and 4B | Separate legacy selection, the old Bernoulli fit and current tests. Check captions, field targets, citations and the source register after placements stabilize. | AG-50–57, MOD-05, MOD-06 and MOD-11. |

AG numbers locate entries in the [16 December review](../../5-Manuscript/04_Model/notes/Chapter_4_Alex_Comment_Review.md). See the [before-and-after passages](../../5-Manuscript/04_Model/notes/Chapter_4_Alex_Comment_Review.html). Recheck each against the actual sentence in the current draft. A heading may already have changed.

## What can stay closed for this pass?

- **§4.4.3 has the numerical example.** Find “The distinction between” near the two teams with equal averages. It shows why a mean can lose information. MOD-07 asks whether that demonstration suffices for the claim. A claim that one measure forecasts better would need a direct comparison against mean performance. The M1 versus M2 test changes membership of the pressure calculation.
- **Keep the placement decisions.** JN-03 v2 follows §4.3.2. Figure 4-2 stays in the text. Figure 4-4 gave way to the Chapter 3 pointer. Find the joint change in capacity and threshold, older 4-5, 4-7 and 4-8 in Appendix 4A by content if numbers drift. Keep the historical likelihood there.
- **Keep research scope explicit.** MOD-09 and MOD-13 are decisions for Charles and Alex. MOD-12 is future-paper work. Record gaps where they matter and keep writing. The [eight MOD locations](Open_Work_Locations.md) give the exact checklist lines.

## For Alex tomorrow

**What we learned.** With the rule and data under our control, we could make pressure change who advanced. Yet even when we supplied the winner list and guaranteed that one of two pressure rules generated it, estimating temperature brought correct rule identification down from 67.7% to 57.0%. Estimating the penalty alone left it at 67.7%. The two rules can produce similar outcomes for different reasons.

**What happened on real data.** Both penalties fitted to the earlier players were zero. They changed none of the 4,961 later forecasts. The result limits the predictive claim we can make for basketball. It leaves a testable question about when recognition occurs.

**One decision worth bringing to Alex.** Should the dissertation stop with the basketball forecast and a dated Army prediction, or also test whether stronger peers first affect the next evaluation, before asking about promotion? See [Two Army predictions](../../3-Master_Plan/Branch_Documents/20261217_Ch4_Army_Predictions_MOD-13.md). No new Army result is assumed.

[Run-by-run sources](01_Research_and_Dissertation_Master_Index.md#reproduce-the-evidence-trail) · [Brief for Alex](../../5-Manuscript/04_Model/notes/20261217_Ch4_Roster_Pressure_for_Alex.docx) · [Now, let’s back way up](../../3-Master_Plan/re_entry/Ch4_Now_Lets_Back_Way_Up.docx)
