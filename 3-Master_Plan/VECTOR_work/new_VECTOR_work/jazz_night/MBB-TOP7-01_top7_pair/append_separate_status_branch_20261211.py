from pathlib import Path
import re,json,hashlib
OUT=Path(__file__).resolve().parent
ROOT=next(p for p in OUT.parents if (p/'datasets/mbb').is_dir())
BRANCH=ROOT/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md'
PREFIX='game_minutes_vs_PPM_separate_draft_status_v1_20261211'
MARKER='### 11 December 2026 — separate draft-status panels: removing color overlap'
addition='''

### 11 December 2026 — separate draft-status panels: removing color overlap

**Why we made this comparison:** Charles asked whether we could show drafted and non-drafted players separately so that one color would not hide the other. In the previous panels, orange was drawn over blue at overlapping minutes/PPM coordinates. This made it difficult to see where both groups had observations, particularly in the dense center of the distribution. The purpose is to improve visibility of the same data, not to search for new eligibility settings or a stronger peer effect.

**What changed:** There is now one figure for all eligible seasons and one for the saved final eligible season. Within each figure, the top row shows players with no recorded draft by 2025 and the bottom row shows recorded draftees. The four columns retain the exact same same-game LOO teammate-PPM ranges: 0–<0.2, 0.2–<0.4, 0.4–<0.6 and ≥0.6. Minutes remains the horizontal axis, from 0 to 70. Both the full PPM scale (0–7.2) and the detail scale (0–2.5) are retained as separate versions.

The same colors and log-scaled coordinate-count marker areas are retained. Opacity is now identical for the two separated groups (0.5), rather than the differing opacities used for the overlay. No within-group normalization, smoothing or sampling was introduced. All underlying coordinates, player eligibility, outcomes, positive-minute appearances, peer scores and final-season choices are unchanged. In particular, peer scores are computed using the original eligible teammates, **not recomputed within draft-status groups**.

#### All eligible seasons: separate groups

![All-season game minutes versus PPM, separated by recorded draft status](PREFIX_all_seasons_detail_0_2p5.png)

[All-season full-range version, including the observations above 2.5 PPM](PREFIX_all_seasons_full_range.png).

The blue row contains **1,799,860 game records from 27,560 players** without a recorded draft by 2025. The orange row contains **58,997 game records from 795 recorded draftees**. Of the records with positive minutes below five, 175,470 belong to the blue group and 895 to the orange group; all remain in the analysis. The detail view has 828 blue and four orange records above its upper display limit, all retained in the full-range figure and saved records.

#### Final eligible season: separate groups

![Final eligible season game minutes versus PPM, separated by recorded draft status](PREFIX_final_season_detail_0_2p5.png)

[Final-season full-range version, including the observations above 2.5 PPM](PREFIX_final_season_full_range.png).

The blue row contains **675,637 game records from 27,560 players**; the orange row contains **26,203 game records from 795 recorded draftees**. Positive-minute appearances below five minutes number 70,488 and 55 respectively. The 348 records above the detail view's 2.5 PPM limit all belong to the blue group. These are descriptions of recorded game appearances, not counts of distinct low-minute players or independently validated extreme performances.

#### What becomes clearer, and what remains unchanged scientifically

1. **Both distributions are now visible at the same coordinates.** The blue cloud no longer disappears behind orange markers. High-rate brief appearances remain visible, including those without recorded draft selection. Separating the groups also exposes how sparse some orange peer-range panels actually are.
2. **The playing-time and scoring-rate differences are easier to inspect.** For example, in the final-season 0.2–<0.4 peer range, median game minutes are 33 for recorded draftees versus 22 for the other group; median game PPM is approximately 0.471 versus 0.286. In the ≥0.6 range, the respective medians are 30 versus 18 minutes and approximately 0.457 versus 0.333 PPM. These are game-record-weighted descriptive medians, not player-balanced or adjusted comparisons. The higher-peer drafted panel has only 130 records from 116 players.
3. **Separation removes occlusion, not unequal representation.** The groups contain 795 versus 27,560 players, and players contribute different numbers of games. Marker areas are not normalized within groups. A denser blue cloud therefore cannot be interpreted as a lower probability of selection at those coordinates, and a sparse orange region does not by itself identify blocked opportunity.
4. **This remains a broad exploratory display.** No own-performance band has been applied here. We have not matched equally talented players, estimated a draft probability surface, or shown that peer performance caused differences in playing time or selection. The arithmetic curves from points divided by minutes and the previously documented source-quality issues remain relevant.

“No recorded draft by 2025” remains the accurate label: incomplete future follow-up is not resolved by placing records in separate rows. Zero-minute records remain saved but have no finite PPM coordinate. No player or positive-minute appearance was removed in this display change, and no formal roster-pressure threshold was introduced.

#### Preservation, accounting and return point

The two status groups reproduce every prior peer panel's total game-record count, drafted-record count and count above the detail display. Together they retain all **28,355 players** in both season views. All earlier PNG files were fingerprinted before and after this run and are unchanged. No manuscript or original data was modified.

[Panel counts and descriptive medians](PREFIX_panel_counts.csv) · [cohort/status counts](PREFIX_cohort_status_counts.csv) · [settings, source fingerprint and preservation checks](PREFIX_provenance.json).

**Return point:** Use these separated views to inspect where the two groups overlap in observed opportunity and scoring rate, while retaining the previous overlays for reference. Any subsequent normalized distribution or conditional selection-rate comparison should be declared as a new display or analysis, with its denominator stated. The unresolved choice between same-game realized peer production and pregame roster strength remains open.
'''.replace('PREFIX',PREFIX)
addition=re.sub(r'\]\(([^)]+)\)',lambda m:'](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/'+m.group(1)+')',addition)
if __name__=='__main__':
 old=BRANCH.read_bytes()
 expected=json.loads((OUT/f'{PREFIX}_branch_precheck.json').read_text())['sha256']
 assert hashlib.sha256(old).hexdigest()==expected,'Branch changed; reread before appending.'
 assert MARKER not in old.decode()
 backup=OUT/'MBB-TOP7-01_before_separate_draft_status_panels_20261211.md'
 assert not backup.exists()
 backup.write_bytes(old)
 s=old.decode().replace('**Latest exploration update — 11 December 2026:**','**Previous exploration update — 11 December 2026:**',1)
 first,rest=s.split('\n',1)
 latest='\n\n**Latest exploration update — 11 December 2026:** Added separate draft-status rows for the minutes-versus-game-PPM comparison, preserving both season views, peer ranges and full/detail axes. The new final section explains the visibility problem motivating this change, records exact group counts and what is clearer, and preserves the prior overlaid versions.\n'
 BRANCH.write_text(first+latest+rest+addition)
 for p in re.findall(r'\]\(([^)]+)\)',addition):assert (BRANCH.parent/p).exists(),p
 (OUT/f'{PREFIX}_branch_receipt.json').write_text(json.dumps(dict(before_sha256=expected,after_sha256=hashlib.sha256(BRANCH.read_bytes()).hexdigest(),backup=str(backup)),indent=2)+'\n')
 print('Branch record updated with motivation, four plot links, accounting and interpretation. Previous record preserved; new links verified.')
