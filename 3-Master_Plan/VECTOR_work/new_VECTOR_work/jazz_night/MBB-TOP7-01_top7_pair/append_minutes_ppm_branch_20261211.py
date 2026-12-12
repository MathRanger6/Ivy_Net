from pathlib import Path
import hashlib,re,json
OUT=Path(__file__).resolve().parent
ROOT=next(p for p in OUT.parents if (p/'datasets/mbb').is_dir())
BRANCH=ROOT/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md'
PREFIX='game_minutes_vs_PPM_same_game_peer_v1_20261211'
marker='### 11 December 2026 — minutes versus game PPM: making scoring rate visible'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
text='''

### 11 December 2026 — minutes versus game PPM: making scoring rate visible

**Charles's next question:** The minutes-versus-points panels were a useful start; could we instead put game PPM on the vertical axis? The motivation is to see productive short appearances directly as scoring rates, while keeping the amount of playing time visible. Ten points in five minutes now appears at (5 minutes, 2 PPM), rather than requiring the reader to infer the rate from a diagonal slope. This continues the scarcity-of-distinction investigation; it does not impose a new definition of talent.

**What changed:** Only the focal vertical coordinate changes, from game points to game points divided by game minutes. The horizontal coordinate remains game minutes. The four columns retain the same same-game LOO teammate-PPM ranges: 0–<0.2, 0.2–<0.4, 0.4–<0.6 and ≥0.6. The rows remain all eligible seasons and the saved final eligible team-season, for 2009–2025. The peer definition, player eligibility, recorded draft outcomes and final-season choices are unchanged. No own-performance band or new minutes threshold was introduced. The previous points panels and 3D figure remain intact.

![Full-range game PPM versus minutes, across the unchanged peer ranges](PREFIX_full_range.png)

**Full-range version:** The largest recorded game PPM is 7.0, so the shared vertical scale extends to 7.2. All positive-minute, otherwise plottable records contribute. This preserves the high-rate brief appearances rather than clipping or winsorizing them. These are retained source values, not a claim that every extreme has been independently verified.

![Detail view of game PPM versus minutes, from zero to 2.5 PPM](PREFIX_detail_0_2p5.png)

**Detail version:** A second, explicitly labeled view shows 0–2.5 PPM so the main distribution can be read more easily. The full-range version and saved records retain the higher values. Above this display range are 832 all-season records and 348 final-season records; each panel reports its own count. This is a display zoom only, not an eligibility change or a change to the peer means.

#### Who remains, and why zero-minute records are treated separately

The ratio display contains **1,858,857 all-season game records** and **701,840 final-season game records**. Both still represent **all 28,355 players and all 795 recorded draftees** in the preceding pilot. In particular, all 176,365 all-season and 70,543 final-season positive-minute appearances shorter than five minutes remain. No player was removed by this change of axes.

Zero-minute observations have no defined points-per-minute rate. The preceding 3D/points views contain 437,233 such plottable all-season rows and 202,169 final-season rows; these remain in the underlying records but cannot appear on a finite PPM axis. This includes explicit nonparticipation, other recorded zero-minute entries, and the previously flagged positive-point/zero-minute anomalies. We have not assigned those cases zero performance or infinite talent. A positive-minute appearance with zero points still has a valid rate of zero and remains plotted.

The panels use all eligible positive-minute records, aggregated at identical coordinates; no display sample is used. Marker area is log-scaled record count. The same player can appear repeatedly and in multiple peer columns. Orange is drawn over blue and the colors overlap, so orange prominence is not a draft rate or a measure of selection advantage.

#### What the new axes make clearer

High observed rates in short appearances are now easy to locate without discarding them. Horizontal lines correspond to the same observed scoring rate over different amounts of participation. This makes the contrast motivating the experiment more explicit, while leaving open whether similar observed rates represent similar repeatable ability, role or game circumstances.

The curved bands in these plots are partly arithmetic: a fixed number of points divided by increasing minutes traces a curve. The discrete recorded scores and minute values produce visible repeated curves and alignments. These shapes are not fitted performance relationships or evidence of a peer-pressure mechanism. Minutes also appears both on the horizontal axis and in the PPM denominator; the apparent spread at short durations cannot be interpreted independently of that construction.

The broad overlap of drafted and other players' records remains. Neither the full-range nor the zoomed display establishes why a particular player was selected. The peer axis still describes teammates' realized same-game scoring, not their pregame strength or all competition for roster opportunities. The previous section's open pressure-definition question remains the next substantive choice; we have not answered it merely by changing axes.

#### Files and preservation

[Full-range PNG](PREFIX_full_range.png) · [detail PNG](PREFIX_detail_0_2p5.png) · [panel counts](PREFIX_panel_counts.csv) · [cohort accounting](PREFIX_cohort_counts.csv) · [coordinate counts](PREFIX_coordinate_counts.csv.gz) · [settings and preservation checks](PREFIX_provenance.json).

**Return point:** Compare the scoring-rate view with the preceding points view before choosing a summary or fitted comparison. Keep limited participation visible and retain both versions. All prior PNGs were checked unchanged; no manuscript or source data was modified.
'''.replace('PREFIX',PREFIX)
text=re.sub(r'\]\(([^)]+)\)',lambda m:'](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/'+m.group(1)+')',text)
if __name__=='__main__':
 old=BRANCH.read_bytes()
 assert marker not in old.decode(),'Already appended.'
 backup=OUT/'MBB-TOP7-01_before_minutes_vs_PPM_extension_20261211.md'
 assert not backup.exists()
 backup.write_bytes(old)
 s=old.decode().replace('**Latest exploration update — 11 December 2026:**','**Previous exploration update — 11 December 2026:**',1)
 first,rest=s.split('\n',1)
 notice='\n\n**Latest exploration update — 11 December 2026:** Added minutes-versus-game-PPM companion panels using the same peer ranges and both season views. Full-range and clearly labeled detail versions are preserved alongside minutes/points and 3D. The new final section records why we changed the axis, zero-minute accounting, and the arithmetic patterns in a rate-versus-denominator plot.\n'
 BRANCH.write_text(first+notice+rest+text)
 for p in re.findall(r'\]\(([^)]+)\)',text):assert (BRANCH.parent/p).exists(),p
 (OUT/f'{PREFIX}_branch_receipt.json').write_text(json.dumps(dict(before_sha256=hashlib.sha256(old).hexdigest(),after_sha256=sha(BRANCH),backup=str(backup)),indent=2))
 print('Added motivation, both figures, accounting and interpretation to branch record; verified links.')
