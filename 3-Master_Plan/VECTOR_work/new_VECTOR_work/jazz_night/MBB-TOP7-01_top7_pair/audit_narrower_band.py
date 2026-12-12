"""Read-only cohort audit; append findings to the existing branch record."""
from pathlib import Path
import hashlib,json
import pandas as pd
ROOT=next(p for p in Path(__file__).resolve().parents if (p/'sports').is_dir())
W=ROOT/'3-Master_Plan/VECTOR_work/new_VECTOR_work'
CACHE=W/'manuscript_figures/section_4_5/roster_pressure_comparison/cache'
a=pd.read_pickle(CACHE/'last.pkl');d=pd.read_pickle(CACHE/'dft.pkl')
old=d[d.perf.between(2,3)];new=a[a.perf.between(2,3)]
pair=pd.read_csv(Path(__file__).parent/'paired_player_membership.csv.gz')
assert len(new)==733 and new.Y_draft.sum()==135 and new.athlete_id.nunique()==733
assert set(new.athlete_id)<=set(pair.athlete_id)
assert len(old)==534 and old.Y_draft.sum()==175 and old.athlete_id.nunique()==441
k=['athlete_id','team_id','season']
result={'date':'2026-12-10','historical_panel7':{'rows':len(old),'unique_players':old.athlete_id.nunique(),'positive_rows':int(old.Y_draft.sum()),'distinct_drafted_players':old.loc[old.Y_draft.eq(1),'athlete_id'].nunique()},'canonical_z2_to_3':{'players':len(new),'drafted':int(new.Y_draft.sum()),'within_previous_top7':True,'draft_rate':float(new.Y_draft.mean())},'historical_records_also_canonical_final':len(old.merge(a[k],on=k)),'historical_records_also_canonical_band':len(old.merge(new[k],on=k)),'cache_sha256':{name:hashlib.sha256((CACHE/f'{name}.pkl').read_bytes()).hexdigest() for name in ['last','dft']},'new_plot_generated':False,'manuscript_changed':False}
(Path(__file__).parent/'narrower_band_audit.json').write_text(json.dumps(result,indent=2)+'\n')
p=ROOT/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md'
s=p.read_text();heading='### 10 December 2026 — narrower-band inventory and sample check'
assert heading not in s
s+='''

### 10 December 2026 — narrower-band inventory and sample check

**Question:** Which existing comparisons restrict own performance while varying peer environment, and can they follow the new top-7% pair without silently changing the study population?

**Existing candidate: historical Panel 7, own PPM z from 2 to 3.** This is the familiar narrower-band comparison. It restricts measured performance to a range; it does not match players exactly or establish a fitted band of excellence. The horizontal axis in the original comparison is leave-one-out mean teammate performance, not roster pressure.

![Existing Panel 7 comparisons in the two season windows](../VECTOR_work/new_VECTOR_work/manuscript_figures/section_4_5/pd46_statistics/window_comparison_figures/panel7_windows_side_by_side.png)

The 2011–2021 version has 425 player-season records and 143 positive records. The 2009–2021 version has 534 records and 175 positives, representing **441 distinct players and 142 distinct drafted players**. Both retain repeated player-seasons and restrict colleges to those represented by a draftee in the source window. The old chart's highlighted peak and tail are historical comparison choices; their presence is not a new inference result from this audit.

For the 2009–2021 LOO comparison, the previously labeled mid-peer bins 6–8 contain 35/100 positive records, versus 28/100 in the highest peer bins 14–16. The highest individual peer bin is 6/33 (18.2%). These describe historical player-season rates, not the current final-season players. The comparison is visibly irregular; we did not choose this artifact because it maximizes a decline or perform a new significance test.

**Why it is not the same sample:** Our current pair uses all eligible colleges and one final eligible observed season per player, selected from 22,795 people. Historical Panel 7 uses all eligible seasons at draft-producing colleges, with scores standardized within that restricted population. Thus even the same numerical z limits are not on precisely the same reference scale. The raw, unclipped LOO version in the [printable mosaic](../VECTOR_work/new_VECTOR_work/manuscript_figures/section_4_5/pd46_statistics/printable_mosaics/panel7_quantile.png) also differs from the historical winsorized peer scores retained in our new top-7% pair. Matching the years alone does not solve these differences.

**Other existing versions checked:**

- An all-college 2011–2021 LOO z = 2–3 comparison exists with 1,134 player-season records and 151 positive records. This removes the draft-producing-college restriction but still uses repeated seasons and a different window. [Saved settings](../re_entry/HEROs_and_PASSes/basic_data_plots/CCT_draft_rate_ai_band_poolq_loo_min20_ppm_z2_3_allt.json).
- The October 23 shared-versus-LOO roster-pressure figures use the same historical Panel 7 population (534 rows), while changing the peer metric to roster pressure with trial theta/gamma. They belong to a later metric comparison, not a direct continuation of the current LOO-mean plot. [Saved methods](../VECTOR_work/new_VECTOR_work/manuscript_figures/section_4_5/roster_pressure_comparison/runs/20261023_135229_519187/methods_and_provenance.json).
- The old all-college final-season overlay has the same 1,596/246 top-7% aggregate and broader percentile bands, but its horizontal axis is a shared T_j mean, not LOO. Its code constructs that mean from the already selected final-season data. It is not an interchangeable full-roster LOO comparison. [Saved overlay](../re_entry/HEROs_and_PASSes/sports_sandbox/reigning_hero/fhero/FHERO_pw4p7_overlay_lines_sharetj_allt_min20_mg10_ppm_09_21_last_ps.json).

**Current-cohort check (no new plot):** Applying 2 ≤ own PPM z ≤ 3 to the frozen canonical final-season file gives **733 unique players, including 135 draftees (18.4%)**. Every one is in our existing 1,596-player top-7% file. Only 311 historical Panel 7 records are also final-season records in the canonical cohort; 295 also fall in its z = 2–3 range. This directly demonstrates that the old 534-record curve cannot simply be relabeled as our narrower-band result. [Audit counts and source fingerprints](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/narrower_band_audit.json).

**Decision and return point:** Preserve the old plots as exploratory evidence. No verified saved narrower-band LOO plot on the exact current final-season construction was located in the reviewed artifact families. The next bounded task is a new descriptive peer comparison for the 733-player z = 2–3 subset, retaining the current PPM standardization, eligibility filters, full-roster LOO construction, and historical peer winsorization. Choose the binning before reading its shape and show counts and uncertainty. Do not restandardize within the band or recalculate peers using only band members. Treat z = 2–3 as a historical candidate band, not a confirmed model-derived band of excellence. No new cohort standard or band boundary has been locked; no manuscript or existing figure was edited.
'''
p.write_text(s)
assert heading in p.read_text()
print(json.dumps(result,indent=2));print('Branch record updated.')
