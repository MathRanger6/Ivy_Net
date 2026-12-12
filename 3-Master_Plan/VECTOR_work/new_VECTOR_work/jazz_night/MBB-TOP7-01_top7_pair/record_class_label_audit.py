from pathlib import Path
import json
OUT=Path(__file__).resolve().parent
ROOT=next(p for p in OUT.parents if (p/'datasets/mbb').is_dir())
p=ROOT/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md'
heading='### 11 December 2026 — class-based recent-cohort follow-up: data audit before plotting'
entry='\n\n'+heading+"""

**Question and motivation:** Charles proposed removing freshmen, sophomores and juniors from recent final seasons rather than removing every 2024–2025 player. NVECTOR suggested retaining all recorded draftees and applying the class restriction to recent zeros. Charles authorized checking label completeness and reliability, and plotting only if the data support it.

**Finding:** No usable class-year field was located in the saved source files checked. The expanded cohort, game-level box CSV, game-level feather (both saved locations), saved player-season analysis file and athlete spine cache have no class/experience/eligibility column. The raw and linked supplemental college statistics also lack class; their observed coverage ends in 2021. The similarly named all_seasons file is NBA data and cannot supply historical NCAA class labels. Repository filename and documentation searches did not locate a saved historical college roster table for this purpose. This establishes a limitation of the inspected local files, not that ESPN lacks such information.

**Coverage in the current expanded cohort:**
- Final season 2024: 1,638 players, 43 recorded draftees, 1,595 zeros; no verified class labels.
- Final season 2025: 4,507 players, 46 recorded draftees, 4,461 zeros; no verified class labels.
- Total: 6,145 recent-final-season players, 89 positives and 6,056 zeros. Verified class-label coverage from the inspected files is 0%. Reliability and class consistency cannot be assessed without labels.

**The immediate three-band comparison:** Among 1.5 ≤ own PPM z < 3, 434 recent players would need classification: 128 from 2024 (15 positives, 113 zeros) and 306 from 2025 (22 positives, 284 zeros). Thus 37 have recorded draft selections, and 397 have no recorded selection through 2025. Removing all recent cohorts, as in our existing right-hand panels, removes all 434. The proposed class-based restriction would instead require deciding which of the 397 zeros are verified underclassmen, seniors/graduate players, or unknown.

**Decision:** Do not generate a class-restricted plot from the current files. Treat all class labels as unknown; do not infer class from the number of observed seasons, apparent first appearance, age, or absence in the next year. No inferred class labels or replacement outcomes were introduced. All existing figures and data remain intact.

**Potential retrieval route, not yet validated:** The local sportsdataverse game-roster function documents experience_years, experience_display_value and experience_abbreviation. It retrieves athlete metadata through referenced URLs. The presence of this code does not demonstrate that a historical query returns season-specific class. Before using it, verify labels against archived team rosters for the relevant seasons, especially repeat seniors, redshirts, transfers and graduate students. A current biography must not be silently attached to a past player-season.

**Next bounded step:** Obtain historical class labels keyed by ESPN athlete ID, final observed season and selected team for the saved recent-player queue. Prioritize the 434 players in the displayed bands, particularly the 397 zeros, and audit a selection of known draftees as well. Save raw labels, source URL, source season, retrieval date and any contradictions. Report coverage by season, band and draft outcome; distinguish missing from conflicting labels. Decide explicitly how to handle graduate/fifth-year and unknown cases before applying the rule. Being labeled a senior does not by itself establish exhausted eligibility.

**Interpretation if this later becomes feasible:** Keeping every positive but removing some zeros creates an outcome-dependent sample and mechanically increases rates wherever zeros are removed. Show it only as an exploratory follow-up restriction alongside the unchanged full and whole-cohort-exclusion views. It is not an unbiased estimate of eventual selection or a censoring correction. Own scores, LOO peer scores and peer-bin boundaries must stay fixed; filtering displayed focal players must not rebuild their teammate environments.

"""
rel='../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/'
entry+=f'**Saved evidence:** [Coverage by season]({rel}class_label_audit_2024_2025_coverage.csv), [recent-player queue]({rel}class_label_audit_2024_2025_needed_labels.csv), [counts by own-performance band]({rel}class_label_audit_2024_2025_by_band.csv), [source-schema inventory and provenance]({rel}class_label_audit_2024_2025_provenance.json), [reproducible audit]({rel}audit_recent_class_labels.py). The queue includes the full recent cohort; in_three_band_plot identifies the 434 immediate cases.\n\n'
entry+='**Return point:** Local completeness audit finished. Reliability remains unassessable; class-based comparison was not run because its data prerequisite failed. The existing 8/10/12/16-bin comparisons remain the current views. No manuscript or canonical-settings changes.\n'
m=json.loads((OUT/'class_label_audit_2024_2025_provenance.json').read_text())
assert m['previous_artifacts_preserved'] and m['no_plot_created']
s=p.read_text()
assert heading not in s
p.write_text(s+entry)
assert p.read_text()==s+entry
print('Class-label audit and conditional comparison decision appended to branch record.')

