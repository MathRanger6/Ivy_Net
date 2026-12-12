from pathlib import Path
import json,hashlib,re
OUT=Path(__file__).resolve().parent
ROOT=next(p for p in OUT.parents if (p/'datasets/mbb').is_dir())
BRANCH=ROOT/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md'
CANVAS=Path('/Users/charleslevine/.cursor/projects/Users-charleslevine-Library-CloudStorage-Dropbox-1-Documents-00-Dissertation-0-Next-Chapter-Code-and-Data-New-SQL-and-PY-Code-Cursor-Workspace-PDE/canvases/MBB-game-frequency-towers-scales-v2.canvas.tsx')
OLD_CANVAS=CANVAS.with_name('MBB-game-frequency-towers.canvas.tsx')
ROW='game_minutes_PPM_frequency3D_row_scales_v1_20261211'
PANEL='game_minutes_PPM_frequency3D_panel_scales_v1_20261211'
MARKER='### 11 December 2026 — change height scales to inspect the drafted-player distributions'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
addition='''

### 11 December 2026 — change height scales to inspect the drafted-player distributions

**Charles's request:** Explain the rotatable explorer and adjust the heights so the drafted-player plots do not look nearly flat, while preserving the original versions and explicitly labeling different scales. This follows directly from the preceding finding that the common count ceiling of 35,000 makes a drafted coordinate with at most 182 occurrences almost invisible vertically.

**The motivation:** We want to inspect the locations and shapes of the drafted-player distribution. A shared scale is useful for comparing absolute counts, but can make the smaller group's internal structure unreadable. Changing the height scale makes that structure visible; it does not increase the number of observations or strengthen the evidence.

#### The explorer is an interactive chart, like a widget

The PNG figures are static. The explorer is a separate interactive chart with controls for season view, peer range, count versus percentage height, full versus detailed PPM range, and viewing angle. Rotation is synchronized across the two draft-status panels. Clicking a tower tip reports the exact coordinate's count and percentage. The new version adds a height-scale selector. All controls affect display only; there is no live data update, recalculation of eligibility, or fitted model behind the controls.

The first explorer is preserved. The second is saved under an explicitly versioned name and can show the original shared scale, separate draft-status scales, or separate panel scales. Its default is count heights with separate panel scales, to address the immediate visibility problem. The numeric limit appears above each interactive panel and on its vertical axis, with a warning whenever heights differ.

#### First adjustment: one scale per draft-status row

The count figures use **0–35,000 for the blue row** and **0–200 for the orange row**. This enlarges drafted-player count heights by a factor of 175 relative to the shared-scale drawing. All four peer columns within a row use the same limit, and those limits remain fixed between all seasons and final eligible season.

The percentage figures use **0–3% for the blue row** and **0–2.5% for the orange row**, a modest 1.2-fold vertical enlargement. Percentage values and their full-panel denominators remain unchanged. The smaller adjustment reflects that percentage normalization had already removed much of the sample-size imbalance; the largest drafted percentage still comes from a sparse peer panel.

Row-scale detail figures: [all-season counts](ROW_all_seasons_counts_detail_0_2p5.png) · [final-season counts](ROW_final_season_counts_detail_0_2p5.png) · [all-season percentages](ROW_all_seasons_percentages_detail_0_2p5.png) · [final-season percentages](ROW_final_season_percentages_detail_0_2p5.png).

**What this showed:** The drafted distribution in the populous middle peer range becomes readable. The rare outer peer ranges can still look flat because their largest coordinate counts are much smaller: the drafted maxima across the four peer ranges are 23, 182, 47 and 4. A single orange-row ceiling of 200 therefore does not fully solve visibility in all columns.

#### Second adjustment: a labeled scale for each panel

To inspect those sparse columns, we also saved panel-specific limits. Each limit is held fixed for the corresponding draft-status/peer-range panel across both season views. A prominent warning and every panel title state that height scales differ. This is not silent automatic scaling from one season view to another.

Count ceilings, from lowest to highest peer range:

- No recorded draft by 2025: **2,000; 35,000; 5,000; 250**.
- Recorded draftees: **25; 200; 50; 5**.

Percentage ceilings, in the same order:

- No recorded draft by 2025: **2%; 3%; 2.5%; 3%**.
- Recorded draftees: **1%; 0.6%; 0.7%; 2.5%**.

These ceilings cover every exact-coordinate value in both season views. No tower is clipped vertically. Percentages continue to sum to 100% over each full-range panel; they were not renormalized to fill the new axes.

![All-season counts with an explicitly labeled height scale for every panel](PANEL_all_seasons_counts_detail_0_2p5.png)

![Final-season counts with an explicitly labeled height scale for every panel](PANEL_final_season_counts_detail_0_2p5.png)

Panel-scale percentage detail figures: [all seasons](PANEL_all_seasons_percentages_detail_0_2p5.png) · [final eligible season](PANEL_final_season_percentages_detail_0_2p5.png).

#### What changes in interpretation

The drafted-player towers are no longer compressed against the floor, and their concentration at substantial playing time and moderate scoring rates is easier to inspect. This is existing structure made visible, not a new empirical result. Common brief zero-point combinations in the blue group remain visible too.

With panel-specific scales, **compare the location and shape of the distribution, not apparent height between panels**. A high-looking orange tower in the ≥0.6 peer range may represent only four games, while a high-looking blue tower elsewhere may represent tens of thousands. The visible height does not indicate equal support or comparable precision. Read the numeric axis and original game/player counts.

The original shared-scale counts remain the reference for absolute frequency comparisons. The original shared-scale percentage figures remain the reference for direct comparison of relative heights. The new enlarged versions are for examining internal structure. Corresponding panels can still be compared between all seasons and final season because their limits are held fixed, although the underlying numbers of game records differ as before.

The floor axes, peer ranges, exact coordinate frequencies, eligibility, outcomes and final-season choices are unchanged. Both full PPM range (0–7.2) and detail (0–2.5) versions are saved. The detail range retains the full-panel percentage denominator and the same above-display observations as before. Low-minute positive appearances remain, zero-minute records retain undefined PPM, and no new bins, smoothing or selection model were introduced.

#### Full-range versions and preservation

Row-scale full range: [all counts](ROW_all_seasons_counts_full_range.png) · [final counts](ROW_final_season_counts_full_range.png) · [all percentages](ROW_all_seasons_percentages_full_range.png) · [final percentages](ROW_final_season_percentages_full_range.png).

Panel-scale full range: [all counts](PANEL_all_seasons_counts_full_range.png) · [final counts](PANEL_final_season_counts_full_range.png) · [all percentages](PANEL_all_seasons_percentages_full_range.png) · [final percentages](PANEL_final_season_percentages_full_range.png).

[Row-scale settings and checks](ROW_provenance.json) · [panel-scale settings and checks](PANEL_provenance.json) · [portable version-two interactive source](MBB-game-frequency-towers-scales-v2.canvas.tsx).

The existing figures were fingerprinted and verified unchanged. The initial explorer is retained alongside version two. New limits were checked against all saved counts and percentages, and the generated interactive source passed its syntax check. No manuscript or source data was modified.

**Return point:** Use the enlarged displays to inspect shapes, and the preserved shared-scale displays to compare heights. Rescaling cannot resolve sparse evidence, source-quality questions, incomplete follow-up or the choice of peer-pressure definition. It helps us see what the existing records contain without claiming those open questions have been settled.
'''.replace('ROW',ROW).replace('PANEL',PANEL)
addition=re.sub(r'\]\(([^)]+)\)',lambda m:'](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/'+m.group(1)+')',addition)
addition+='\n[Open version two of the rotatable explorer, with height-scale controls](<'+str(CANVAS)+'>).\n'
if __name__=='__main__':
 old=BRANCH.read_bytes();expected=json.loads((OUT/'frequency3d_scales_publication_precheck.json').read_text())
 assert hashlib.sha256(old).hexdigest()==expected['branch_sha256'],'Branch changed; reread.'
 assert sha(OLD_CANVAS)==expected['original_canvas_sha256']
 assert MARKER not in old.decode()
 backup=OUT/'MBB-TOP7-01_before_frequency_height_scale_comparison_20261211.md'
 assert not backup.exists();backup.write_bytes(old)
 CANVAS.write_bytes((OUT/'MBB-game-frequency-towers-scales-v2.canvas.tsx').read_bytes())
 first,rest=old.decode().replace('**Latest exploration update — 11 December 2026:**','**Previous exploration update — 11 December 2026:**',1).split('\n',1)
 notice='\n\n**Latest exploration update — 11 December 2026:** Added clearly labeled row-specific and panel-specific frequency height scales so drafted-player distributions are readable. The new final section explains the interactive explorer, preserves all shared-scale references, lists exact ceilings, and distinguishes shape inspection from direct height comparison. Both season views and all data remain unchanged.\n'
 BRANCH.write_text(first+notice+rest+addition)
 for p in re.findall(r'\]\(([^)]+)\)',addition):
  target=Path(p.strip('<>')) if p.startswith('<') else BRANCH.parent/p
  assert target.exists(),str(target)
 assert sha(OLD_CANVAS)==expected['original_canvas_sha256']
 expected.update(branch_after_sha256=sha(BRANCH),backup=str(backup),new_canvas=str(CANVAS))
 (OUT/'frequency3d_scales_publication_receipt.json').write_text(json.dumps(expected,indent=2)+'\n')
 print('Published height-scale comparison and version-two explorer. Original explorer and prior record preserved; every new document link verified.')
