from pathlib import Path
import re,json,hashlib
OUT=Path(__file__).resolve().parent
ROOT=next(p for p in OUT.parents if (p/'datasets/mbb').is_dir())
BRANCH=ROOT/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md'
PREFIX='game_minutes_vs_PPM_normalized_draft_status_v1_20261211'
MARKER='### 11 December 2026 — normalize the draft-status distributions: compare proportions rather than totals'
addition='''

### 11 December 2026 — normalize the draft-status distributions: compare proportions rather than totals

**Motivating question:** Separating the colors removed occlusion, but it did not remove the large difference in sample sizes. Charles asked to normalize within the drafted and non-drafted groups so that their distributions could be compared. This is a change in how the same observations are summarized, not a change in who is eligible or a new attempt to select favorable filters.

The earlier scatter plots answer where observations occur and show coordinate counts. The normalized plots answer where a specified group's **proportion of game records** is concentrated. Both are useful: rare, productive short appearances can be central to the research question even when they form a small fraction of the population. Faint color in a normalized plot does not mean that those appearances were removed or judged unimportant.

#### Two denominators, made explicit

There are two sensible meanings of normalization in this four-column layout, and we saved both rather than silently mixing them:

1. **Within each draft-status group AND peer range:** Each full-range panel sums to 100%. Divide a cell's game-record count by the number of game records in that season view, draft-status group and peer range. This compares the shape of the minutes/PPM distribution for drafted and other players **conditional on the same peer range**. It intentionally gives common and rare peer ranges the same total mass within their own panels.
2. **Within each entire draft-status group:** The four full-range panels in each status row together sum to 100%. Divide each cell's count by all game records in that season view and draft-status group. This compares the joint distribution of minutes, PPM and peer range, preserving how often each peer range occurs. It does not force a rare peer column to have the same total mass as a common column.

These are distributions of game records given recorded draft status, not the probability of being drafted given performance or environment. No balancing of distinct players was introduced: a player with more observed games continues to contribute more records.

#### How the display changed

We replaced the log-sized scatter markers in the new versions with equal-sized rectangular cells: **five minutes × 0.1 game PPM**. Color shows percentage of the stated denominator in the cell. This makes the magnitude interpretable and comparable without relying on overlapping markers or log-scaled marker area. Both status rows use the same blue palette; their labels identify the groups. Darker means a larger percentage, not drafted status.

Cells are right-closed, with zero included in the first interval; positive-minute records only remain eligible for the PPM display. Exact 2.5 PPM observations stay inside the 0–2.5 detail view. The saved cell table contains all boundaries and percentages. No smoothing was applied.

The common linear color scale is 0–11% per cell for the within-peer version, and 0–9% for the whole-status version. Each scale is shared across both statuses, all four peer ranges and both season views, and was set to the rounded-up maximum observed cell percentage. Colors should be compared **within the same normalization version**; the two versions have different denominators and color limits.

The axes remain minutes from 0 to 70 and game PPM from 0 to 7.2, with separate 0–2.5 detail versions. Percentages in the detail versions retain the full-range denominator: we did not renormalize after zooming. Captions report the mass above the detail view. The peer ranges, eligibility, exact final-season choices, player outcomes and peer scores are unchanged.

#### Compare shapes within each peer range

![All-season normalized minutes/PPM distributions within each draft-status and peer-range group](PREFIX_all_seasons_within_peer_detail_0_2p5.png)

![Final-season normalized minutes/PPM distributions within each draft-status and peer-range group](PREFIX_final_season_within_peer_detail_0_2p5.png)

Full-range versions: [all seasons](PREFIX_all_seasons_within_peer_full_range.png) · [final eligible season](PREFIX_final_season_within_peer_full_range.png).

The top row remains players with no recorded draft by 2025; the bottom row remains recorded draftees. Every title retains the number of game records, the number of distinct players and the share of that draft-status group's games occurring in that peer range.

#### Preserve the relative prevalence of peer ranges

Whole-status normalization: [all-season detail](PREFIX_all_seasons_within_status_detail_0_2p5.png) · [final-season detail](PREFIX_final_season_within_status_detail_0_2p5.png) · [all-season full range](PREFIX_all_seasons_within_status_full_range.png) · [final-season full range](PREFIX_final_season_within_status_full_range.png).

For example, in the final-season view, the 0.2–<0.4 peer range contains **79.82%** of game records for players without a recorded draft and **77.85%** for recorded draftees. The ≥0.6 range contains only **0.59%** and **0.50%**, respectively. Those are proportions of each group's eligible positive-minute game records, not proportions of distinct players or probabilities of selection. The whole-status view makes the rarity of the extreme peer range visible instead of assigning it the same total mass as the middle range.

#### What becomes clearer

The within-peer views show a more concentrated distribution at substantial playing time and moderate-to-high game PPM among recorded draftees, especially in the final-season view. The other group's distribution includes a larger concentration of brief, low-scoring appearances. The underlying medians and counts have not changed; normalization makes concentration comparable despite the unequal group sizes.

Rare short appearances with high PPM remain in the cell counts, even when their percentage is too small to be prominent on the shared linear scale. The preserved scatter plots are the appropriate companion for locating individual rare showings. Neither display replaces the other or answers whether productive low-opportunity players were overlooked because of their peers.

Normalization also does not create additional evidence in sparse panels. The final-season drafted ≥0.6 panel still contains only **130 game records from 116 players**. Its darkest cell contains approximately 10.77% of those records—14 observations—not a large independent sample or a precisely estimated selection probability. Repeated observations, incomplete draft follow-up, and source-quality concerns remain as documented previously. No uncertainty or significance test was added in this display comparison.

#### Verification, files and return point

Every within-peer full panel was checked to sum to 100%, and every whole-status full row was checked to sum to 100%. Cell counts reproduce all previous status/peer panel counts exactly. The same 28,355 players, 795 recorded draftees, 1,858,857 all-season game records and 701,840 final-season game records remain represented. No low-minute positive appearance was dropped. All prior PNGs were fingerprinted and verified unchanged; no manuscript or original source data was modified.

[Cell counts, boundaries and both percentages](PREFIX_cell_percentages.csv.gz) · [peer-range shares and above-display accounting](PREFIX_peer_range_shares.csv) · [normalization definitions and preservation checks](PREFIX_provenance.json).

**Return point:** Use within-peer normalization to compare distribution shapes under the same peer range, whole-status normalization to retain the prevalence of peer environments, and the earlier scatter plots to inspect rare productive appearances. These remain descriptive game-record comparisons. We have not changed the pressure construct, selected a BOE boundary, or estimated a causal effect or selection rule.
'''.replace('PREFIX',PREFIX)
addition=re.sub(r'\]\(([^)]+)\)',lambda m:'](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/'+m.group(1)+')',addition)
if __name__=='__main__':
 old=BRANCH.read_bytes();expected=json.loads((OUT/f'{PREFIX}_branch_precheck.json').read_text())['sha256']
 assert hashlib.sha256(old).hexdigest()==expected,'Branch changed; reread before appending.'
 assert MARKER not in old.decode()
 backup=OUT/'MBB-TOP7-01_before_normalized_draft_status_distributions_20261211.md'
 assert not backup.exists();backup.write_bytes(old)
 s=old.decode().replace('**Latest exploration update — 11 December 2026:**','**Previous exploration update — 11 December 2026:**',1)
 first,rest=s.split('\n',1)
 notice='\n\n**Latest exploration update — 11 December 2026:** Added normalized minutes/PPM distributions by draft status. The new final section distinguishes normalization within each peer range from normalization across each entire draft-status group, preserves all scatter versions, and explains why rare productive appearances can be faint without being excluded. Counts, axes and peer definitions are unchanged.\n'
 BRANCH.write_text(first+notice+rest+addition)
 for p in re.findall(r'\]\(([^)]+)\)',addition):assert (BRANCH.parent/p).exists(),p
 (OUT/f'{PREFIX}_branch_receipt.json').write_text(json.dumps(dict(before_sha256=expected,after_sha256=hashlib.sha256(BRANCH.read_bytes()).hexdigest(),backup=str(backup)),indent=2)+'\n')
 print('Documented motivation, both normalization choices, all eight figures, findings and limits. Previous record preserved and links checked.')
