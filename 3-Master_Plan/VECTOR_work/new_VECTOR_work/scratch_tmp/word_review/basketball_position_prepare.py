from pathlib import Path
import shutil
r=Path('/Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE')
c=r/'5-Manuscript/03_Data_and_Empirics'
p=c/'drafts/20261202_Ch3_basketball_section_DRAFT.docx'
b=c/'drafts/backups/20261208_basketball_before_position_paragraph.docx'
if b.exists():raise SystemExit('Backup already exists; inspect before retry.')
shutil.copy2(p,b)
shutil.copy2(p,'/private/tmp/basketball_position_before.docx')
n=c/'notes/20261203_Questions_for_SCOUT_Ch3_basketball.md'
s=n.read_text()
heading='## 8 December 2026 addition — Recover the PPM comparisons by player position'
assert heading not in s
s+='''\n\n'''+heading+'''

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
'''
n.write_text(s)
print('Backup preserved and SCOUT position-comparison request appended to existing question list.')
