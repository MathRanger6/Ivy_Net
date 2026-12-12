from pathlib import Path
import hashlib,re,json
OUT=Path(__file__).resolve().parent
ROOT=next(p for p in OUT.parents if (p/'datasets/mbb').is_dir())
BRANCH=ROOT/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md'
PREFIX='comparability_own1_3_EW8_9_25'
REL='../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/'
def link(label,suffix):return f'[{label}]({REL}{PREFIX}{suffix})'
heading='### 11 December 2026 — comparability check: own performance and minutes within eight peer bins'
old=BRANCH.read_text()
assert heading not in old
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
protected={str(p):sha(p) for p in OUT.iterdir() if p.suffix in ['.png','.svg','.csv','.gz','.json']}
entry=heading+'''

**Question and why we asked it:** Following the four-band exploration, NVECTOR proposed 1.5–2.5 SD as a working region to investigate, retaining 1.0–1.5 and 2.5–3.0 SD as neighboring comparisons. This was a hypothesis, not a fitted or locked band of excellence. Before interpreting differences in draft rates as evidence about peer environments, we asked whether players in different peer bins were actually similar within each own-performance band. A half-SD restriction still permits variation in own scoring performance, and the same points-per-minute rate may reflect very different amounts of playing time.

**Scope approved and implemented:** Four disjoint bands, 1.0–<1.5, 1.5–<2.0, 2.0–<2.5 and 2.5–<3.0 SD. This follows the recommendation to inspect the central candidate range and its neighbors; it is not the earlier four-band display beginning at 0.5 SD. All earlier 0.5–2.5 and upper-band figures are preserved.

**Exactly what stayed fixed:** The same expanded 2009–2025 final-season membership, full eligible teammate environments, stored own PPM z and LOO scores, outcomes recorded through 2025, and eight equal-width peer intervals used in the preceding figures. Shared peer endpoints remain approximately −0.6140 to 0.6491. The left view includes all selected final seasons; the right excludes all 2024–2025 final-season players regardless of outcome. No new minutes restriction, score transformation, matching, weighting or model fitting was applied.

**Sample:** Full view = 5,061 players / 534 recorded draftees. By increasing band: 2,644/203, 1,499/169, 657/116 and 261/46. Earlier-final-season view = 4,058/474, comprising 2,075/180, 1,224/148, 543/104 and 216/42. These totals differ from the preceding lower-four-band check because this comparison replaces 0.5–1.0 with 2.5–3.0 SD, not because the underlying sample construction changed.

#### How to read the two new figures

Each row is one own-performance band; columns are the two cohort views. The horizontal axis uses the same eight numerical LOO peer intervals in every panel. Each cell has its player count above it.

Boxes span the 25th–75th percentiles, the horizontal line marks the median, and the white diamond marks the mean. Whiskers run to the empirical 5th and 95th percentiles; individual values beyond those limits are shown as dots with horizontal jitter only. These are distribution summaries, not confidence intervals or significance tests. Quantiles use linear interpolation, and the seven-player upper-band tail must be interpreted with its small sample in mind.

Own-performance rows each span their corresponding half-SD range, with matching left/right scales. Minutes use one common 0–1,600 scale. Minutes are total **recorded minutes on the selected final eligible team-season**, not career totals or minutes per game. No minutes were clipped or winsorized. The team-season game-coverage filter does not establish complete individual playing records.

#### Own-performance distributions

'''+ '!'+link('Own PPM distributions within each band and peer bin','_perf_distributions.png')+'''

**What we learned:**

- In the first three bands, the full-view mean own scores vary across the eight peer bins within approximately 1.214–1.244, 1.706–1.760 and 2.193–2.235 SD, respectively. The boxes generally overlap substantially. This supports rough comparability on measured scoring rate, not exact matching or equivalence of latent ability.
- In the 2.0–2.5 SD band, the final two peer-bin means are 2.202 and 2.206 SD in the full view, and 2.210 and 2.206 after excluding recent final seasons. Thus the draft-rate decline between those cells is not accompanied by a large drop in average own PPM z. The medians and distribution shapes are not identical: full-view medians are 2.185 and 2.152.
- The 1.5–2.0 band's final cell has slightly higher mean own performance than the preceding cell in both views (1.735 to 1.760 full; 1.733 to 1.770 earlier).
- The sparse 2.5–3.0 upper-peer tail differs more: its mean rises from 2.714 to 2.866 in the full view and 2.724 to 2.852 in the earlier view. Final-cell counts are only ten and seven. Half-SD banding does not remove all residual own-performance differences.

#### Recorded-minutes distributions

'''+ '!'+link('Recorded season-minutes distributions within each band and peer bin','_minutes_distributions.png')+'''

**What we learned:**

1. **Comparable scoring rates do not imply comparable recorded playing time.** The minutes boxes show pronounced variation within bands. The clearest immediate example is the 2.0–2.5 SD band.
2. **For that band, median minutes fall from 841 in peer bin 7 to 404 in bin 8**, with 31 and 19 players. After removing recent final seasons, the corresponding medians are 917.5 and 469 minutes, with 28 and 13 players. The observed draft rates in those same EW8 cells were 7/31 versus 2/19 in the full view and 7/28 versus 2/13 in the earlier view.
3. The final cell mixes very different exposures: its middle 50% spans 55.5–981.5 minutes in the full view and 51–1,008 minutes in the earlier view. Reporting only its mean or median would conceal that heterogeneity.
4. In the 1.5–2.0 SD band, the final two median minutes are 845 and 791 full, and 850 and 794 earlier. Its final-bin lower quartiles are only 62.5 and 44.5 minutes, despite the much higher medians. Low-minute records are therefore not confined to the highest PPM band.
5. In the 2.5–3.0 band, final-two-bin medians fall from 579 to 327 minutes in the full view but rise from 451 to 572 in the earlier view. There are only 15/10 and 10/7 players in those cells. We must not generalize one monotonic minutes pattern across all bands or cohort views.

#### Interpretation and the next bounded question

The check strengthens one narrow observation: the 2.0–2.5 SD tail's similar mean scoring rates coexist with materially different recorded minutes. Consequently, we should describe the current comparison as **similar observed scoring rates across peer environments**, not as identical overall performance, experience or ability.

The minutes difference does not establish why it occurs. It could reflect role, injuries, duration of participation, incomplete game coverage, or a relationship between teammates and playing opportunities. If peer competition affects minutes, minutes may be part of the mechanism rather than simply something to control away. These plots do not distinguish those explanations and do not establish that minutes explain the draft-rate decline. PPM based on very few minutes also has less observational support.

**Proposed next bounded check, not yet performed:** Inspect the low-minute records contributing to the 2.0–2.5 SD band's highest peer bins alongside the preceding bins: recorded game appearances and their dates, team game coverage, selected team/season and transfer handling where applicable. Establish whether the small totals reflect genuinely limited participation or incomplete records before choosing a higher minutes threshold, adjusting an outcome model, or redefining the BOE. Keep the comparison's settings fixed during that audit. The class-label follow-up limitation also remains open.

The 1.5–2.5 SD candidate region remains a working hypothesis, not a new default or an empirically fitted boundary. No manuscript change follows automatically from this diagnostic.

#### Files, verification and preservation

'''+ ' · '.join(link(label,suffix) for label,suffix in [('Own-performance PNG','_perf_distributions.png'),('own-performance SVG','_perf_distributions.svg'),('minutes PNG','_minutes_distributions.png'),('minutes SVG','_minutes_distributions.svg'),('all cell counts and distribution summaries','_cell_distributions.csv'),('band sample totals','_band_summary.csv'),('diagnostic summary','_diagnostic_summary.csv'),('player membership','_membership.csv.gz'),('settings and provenance','_provenance.json')])+f' · [reproduction]({REL}build_comparability_EW8.py)'+'''

**Validation:** All 64 band × peer-bin × cohort cells reproduce the counts and recorded draftee totals of the preceding EW8 plots. Every selected player has finite own/peer scores and minutes meeting the existing 20-minute floor. Both figures were visually checked. Source data and all preceding plots and supporting files passed preservation checks. The plot provenance's branch-unchanged statement describes the generation step; this later documentation update is separate.

**Return point:** The requested comparability check is complete. The important new issue is recorded minutes and exposure comparability, especially in the 2.0–2.5 SD high-peer tail. All previous versions remain available; no new filter, causal conclusion, fitted BOE or preferred binning has been adopted.
'''
for p in re.findall(r'\]\(([^)]+)\)',entry):assert (BRANCH.parent/p).resolve().exists(),p
backup=OUT/'branch_record_before_comparability_EW8_20261211.md'
if not backup.exists():backup.write_text(old)
else:assert backup.read_text()==old
new=old.replace('**Latest exploration update — 11 December 2026:**','**Previous exploration update — 11 December 2026:**',1)
pos=new.index('\n')+1
pointer='\n**Latest exploration update — 11 December 2026:** The eight-bin comparability check is complete for 1.0–3.0 SD in half-SD bands. Own scoring rates are broadly similar across peer bins in the central bands, but recorded minutes differ substantially; see the new own-performance and minutes figures and findings at the end. Earlier figures and settings remain preserved.\n'
new=new[:pos]+pointer+new[pos:]+'\n\n'+entry+'\n'
BRANCH.write_text(new)
assert BRANCH.read_text()==new
assert all(sha(Path(p))==h for p,h in protected.items())
print(json.dumps({'updated':str(BRANCH),'existing_artifacts_preserved':len(protected),'new_links_checked':len(re.findall(r'\]\(([^)]+)\)',entry)),'saved':True},indent=2))

