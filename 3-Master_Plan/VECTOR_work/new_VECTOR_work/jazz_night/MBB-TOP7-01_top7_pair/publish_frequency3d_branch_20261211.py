from pathlib import Path
import re,json,hashlib
OUT=Path(__file__).resolve().parent
ROOT=next(p for p in OUT.parents if (p/'datasets/mbb').is_dir())
BRANCH=ROOT/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md'
CANVAS=Path('/Users/charleslevine/.cursor/projects/Users-charleslevine-Library-CloudStorage-Dropbox-1-Documents-00-Dissertation-0-Next-Chapter-Code-and-Data-New-SQL-and-PY-Code-Cursor-Workspace-PDE/canvases/MBB-game-frequency-towers.canvas.tsx')
PREFIX='game_minutes_PPM_frequency3D_v1_20261211'
MARKER='### 11 December 2026 — frequency towers: make repeated performances visible as height'
addition='''

### 11 December 2026 — frequency towers: make repeated performances visible as height

**The idea and why we tried it:** Looking at the separate minutes/PPM scatter plots, Charles proposed tilting each plot and stacking the observations vertically at their minutes/PPM coordinates. His question was whether this would make the number of occurrences more informative and tangible. The objective is to distinguish a combination observed a handful of times from one repeated thousands of times, without discarding the rare productive short appearances that motivated this entire line of exploration.

The original scatter displays represented frequency through log-scaled dot area. The normalized heatmaps represented percentages through color and grouped neighboring observations into rectangles. Here we return to **exact observed combinations** and encode their frequency as vertical height. This is another representation of the same evidence, not another eligibility search or a newly fitted relationship.

#### What each tower means

The floor remains **minutes in the game × game PPM**. A vertical stem rises from each exact observed coordinate to its frequency, with a small dot marking the top. We use a stem rather than literally drawing thousands of stacked dots, so the height remains readable without millions of redundant markers. No new bins, smoothing or interpolation are introduced.

This third axis has a different meaning from the first game-level 3D exploration: **height now means frequency**, not teammate performance. Peer environment remains the four columns, using the unchanged same-game LOO teammate-PPM ranges 0–<0.2, 0.2–<0.4, 0.4–<0.6 and ≥0.6. Blue panels show no recorded draft by 2025; orange panels show recorded draftees.

Two height definitions are saved:

- **Count:** Number of game records at the exact minutes/PPM combination. The common vertical range is 0–35,000 across both statuses, all peer ranges and both season views.
- **Percentage:** That count divided by all positive-minute plottable game records in the same season view, draft-status group and peer range, multiplied by 100. Every full-range panel sums to 100%. The common vertical range is 0–3% across all panels and both season views.

The percentages use the within-peer normalization from the preceding comparison, not the alternative whole-status denominator. A percentage tower is not a probability of being drafted, and counts describe repeated game appearances rather than distinct people. Grouping by exact combinations makes individual percentages smaller than the preceding heatmap cells, which collected many combinations together.

#### All eligible seasons

![All-season frequency towers with count heights](PREFIX_all_seasons_counts_detail_0_2p5.png)

![All-season frequency towers with within-panel percentage heights](PREFIX_all_seasons_percentages_detail_0_2p5.png)

Full-range all-season versions: [counts](PREFIX_all_seasons_counts_full_range.png) · [percentages](PREFIX_all_seasons_percentages_full_range.png).

#### Final eligible season

![Final-season frequency towers with count heights](PREFIX_final_season_counts_detail_0_2p5.png)

![Final-season frequency towers with within-panel percentage heights](PREFIX_final_season_percentages_detail_0_2p5.png)

Full-range final-season versions: [counts](PREFIX_final_season_counts_full_range.png) · [percentages](PREFIX_final_season_percentages_full_range.png).

Both sets preserve minutes from 0 to 70 and the prior full PPM range of 0–7.2. The detail displays show 0–2.5 PPM. Higher values remain in the full-range versions and saved records, and detail views do not renormalize the percentages. All previous counts above the display remain applicable. No player, positive-minute appearance, peer definition, draft label or final-season choice changed.

#### What the towers reveal—and what the view makes harder

1. **Common brief, zero-scoring appearances create prominent towers.** For example, in the all-season 0.2–<0.4 peer range, two recorded minutes and zero points occurs 33,619 times among players without a recorded draft, about 2.324% of that panel. One minute/zero points and three minutes/zero points also recur frequently. These are positive-minute, zero-point appearances, not DNP records. Their prominence is about frequency, not an assertion that productive brief appearances do not matter.
2. **A common count scale exposes the group-size imbalance but compresses drafted-player detail.** The largest exact-coordinate count among recorded draftees is 182, at 34 minutes and 15 points (approximately 0.441 PPM) in the all-season middle peer range. In the final-season view, that combination occurs 106 times. Against a shared 35,000-record height scale, these towers necessarily look almost flat. We retained the common scale so that visual heights do not silently represent different numbers in adjacent panels.
3. **Percentage height makes shapes more comparable, but sparse panels remain sparse.** In the final-season drafted ≥0.6 peer panel, three occurrences at a coordinate already represent about 2.308% of 130 game records. A tall relative tower there is not stronger evidence than a shorter tower supported by many more observations elsewhere. The original game and player counts remain in each title.
4. **Exact coordinates produce a field of spikes rather than a smooth landscape.** This preserves detail but fragments nearby performances across many stems. Some of the curved alignments still arise from points divided by minutes. We did not smooth them into an inferred ability or selection surface.
5. **The oblique view is informative, but not uniformly clearer than the flat plots.** It makes frequency concrete and shows which exact combinations recur. Perspective and tall zero-scoring towers can obscure shorter ones; rare productive appearances can be difficult to see near the floor. Rotation helps. The flat scatter plots remain useful for locating those appearances, and the normalized heatmaps remain useful for broad distribution shape. No earlier representation is replaced.

We therefore learned about how to display the data, not a new causal result. These views do not show that a low-minute player's environment caused nonselection, establish repeatable talent from one game, or resolve which peer-pressure construct is best.

#### Rotatable view, accounting and preservation

A self-contained interactive explorer provides a selected peer range with the two draft-status groups side by side. Controls switch all/final seasons, counts/percentages, full/detail PPM and synchronized viewing angle. Clicking a tower tip reports its exact minutes, PPM, count and panel percentage. It uses all **16,086 saved exact-coordinate rows** across the two season views, not a random display sample. Rotating or changing the display does not alter the data or denominators.

Every panel's coordinate counts reproduce the preceding separated plot counts, and every full percentage panel sums to 100%. The same 1,858,857 all-season and 701,840 final-season positive-minute game records remain. Zero-minute records retain undefined PPM and remain saved outside these ratio displays. Known source-quality flags and incomplete draft follow-up remain unresolved as previously documented.

[Exact-coordinate counts and percentages](PREFIX_exact_coordinate_counts_percentages.csv.gz) · [definitions and preservation checks](PREFIX_provenance.json) · [portable interactive source](MBB-game-frequency-towers.canvas.tsx).

**Return point:** Compare frequency height with the preserved flat views before deciding which best communicates common patterns versus exceptional brief showings. Any later binned or smoothed 3D landscape would be a separate declared display choice. No new score, threshold, BOE boundary, selection fit or manuscript change was made. All prior PNG files were fingerprinted and verified unchanged.
'''.replace('PREFIX',PREFIX)
addition=re.sub(r'\]\(([^)]+)\)',lambda m:'](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/'+m.group(1)+')',addition)
addition+='\n[Open the rotatable frequency-tower explorer](<'+str(CANVAS)+'>).\n'
if __name__=='__main__':
 old=BRANCH.read_bytes();expected=json.loads((OUT/f'{PREFIX}_branch_precheck.json').read_text())['sha256']
 assert hashlib.sha256(old).hexdigest()==expected,'Branch changed; reread before appending.'
 assert MARKER not in old.decode()
 backup=OUT/'MBB-TOP7-01_before_exact_frequency_towers_20261211.md'
 assert not backup.exists();backup.write_bytes(old)
 CANVAS.write_bytes((OUT/'MBB-game-frequency-towers.canvas.tsx').read_bytes())
 s=old.decode().replace('**Latest exploration update — 11 December 2026:**','**Previous exploration update — 11 December 2026:**',1)
 first,rest=s.split('\n',1)
 notice='\n\n**Latest exploration update — 11 December 2026:** Added exact-coordinate 3D frequency towers with count and within-panel percentage heights, both season views, full/detail axes and a rotatable explorer. The new final section records why Charles proposed stacking the observations, what frequency height reveals, and the limits of perspective and sparse panels. All flat versions and data remain preserved.\n'
 BRANCH.write_text(first+notice+rest+addition)
 for p in re.findall(r'\]\(([^)]+)\)',addition):
  target=Path(p.strip('<>')) if p.startswith('<') else BRANCH.parent/p
  assert target.exists(),str(target)
 (OUT/f'{PREFIX}_publication_receipt.json').write_text(json.dumps(dict(before_sha256=expected,after_sha256=hashlib.sha256(BRANCH.read_bytes()).hexdigest(),backup=str(backup),canvas=str(CANVAS)),indent=2)+'\n')
 print('Published explorer and branch-record entry with motivation, eight figures, findings and limitations. Prior record and all figures preserved; links verified.')
