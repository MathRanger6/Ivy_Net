"""Read-only audit of saved class labels before any class-based cohort restriction."""
from pathlib import Path
import json, hashlib
import pandas as pd
import pyarrow as pa
import pyarrow.ipc as ipc
OUT=Path(__file__).resolve().parent
ROOT=next(p for p in OUT.parents if (p/'datasets/mbb').is_dir())
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
sources=[
'datasets/mbb/draft_extension_2022_2025/PASS_A_membership_q16_allt_min20_mg10_9_25_last_ps.csv.gz',
'datasets/mbb/mbb_df_player_box.csv',
'datasets/mbb/player_season_panel_530.csv',
'datasets/mbb/draft_extension_2022_2025/espn_athlete_spine_cache.csv',
'datasets/mbb/DO_NOT_ERASE/bpm_player_season_raw.csv',
'datasets/mbb/DO_NOT_ERASE/bpm_player_season_matched.csv',
'datasets/mbb/sports_dataframes/mbb_df_player_box_2002_2025.feather',
'big_dfs/mbb_df_player_box_2002_2025.feather',
'big_dfs/mbb_df_team_box_2002_2025.feather',
'big_dfs/mbb_df_sched_2002_2025.feather']
protected={str(p):sha(p) for p in OUT.iterdir() if p.name.startswith(('product_A_','product_B_')) and p.suffix in ['.csv','.gz','.json','.png','.svg']}
inventory=[]
for f in sources:
    p=ROOT/f
    if p.suffix=='.feather':
        with pa.memory_map(str(p),'r') as h: columns=ipc.open_file(h).schema.names
    else: columns=pd.read_csv(p,nrows=0).columns.tolist()
    candidates=[c for c in columns if any(k in c.lower() for k in ['class','experience','eligib'])]
    inventory.append({'path':f,'bytes':p.stat().st_size,'columns':columns,'candidate_class_fields':candidates})
assert all(not x['candidate_class_fields'] for x in inventory)
source=ROOT/sources[0]
d=pd.read_csv(source)
recent=d.loc[d.season.isin([2024,2025])].copy()
assert d.athlete_id.is_unique
recent['class_label_status']='not_available_in_saved_sources'
recent['class_label']=pd.NA
recent['in_three_band_plot']=recent.perf.ge(1.5)&recent.perf.lt(3)
recent['own_band']=pd.cut(recent.perf,[1.5,2,2.5,3],right=False,labels=['1.5–<2.0','2.0–<2.5','2.5–<3.0'])
recent.to_csv(OUT/'class_label_audit_2024_2025_needed_labels.csv',index=False)
rows=[]
for scope,sub in [('Entire expanded cohort',recent),('Three displayed bands',recent[recent.in_three_band_plot])]:
    for year,group in sub.groupby('season'):
        rows.append({'scope':scope,'final_season':int(year),'players':len(group),'drafted':int(group.Y_draft.sum()),
                     'no_selection_through_2025':int(group.Y_draft.eq(0).sum()),'verified_class_labels':0,
                     'unknown_class':len(group),'class_label_coverage':0.0})
summary=pd.DataFrame(rows)
summary.to_csv(OUT/'class_label_audit_2024_2025_coverage.csv',index=False)
bands=recent[recent.in_three_band_plot].groupby(['season','own_band'],observed=True).agg(players=('athlete_id','size'),drafts=('Y_draft','sum')).reset_index()
bands.to_csv(OUT/'class_label_audit_2024_2025_by_band.csv',index=False)
assert len(recent[recent.in_three_band_plot])==434
assert recent.loc[recent.in_three_band_plot,'Y_draft'].sum()==37
assert all(sha(Path(p))==v for p,v in protected.items())
meta={'date':'2026-12-11','status':'Comparison not run: no saved class labels located for the target cohort',
      'scope':'Existing local college box scores, saved cohorts, supplemental statistics and cached athlete metadata; no historical class labels acquired from external sources.',
      'source_membership_sha256':sha(source),'inventory':inventory,'summary':rows,
      'reliability':'Not assessable without season-specific labels. Missing field is not evidence of inaccurate labels or absence from ESPN itself.',
      'local_roster_code':'python_packages/sportsdataverse-py/sportsdataverse/mbb/mbb_game_rosters.py',
      'potential_fields':['experience_years','experience_display_value','experience_abbreviation'],
      'external_roster_availability_verified':False,
      'class_label_requirement':'Athlete ID + season + selected team; historical season-specific class, not current bio or count of observed seasons.',
      'proposed_restriction':'Earlier final seasons unchanged; for 2024/2025 retain recorded draftees and verified senior/graduate non-draftees; exclude verified freshman/sophomore/junior zeros. Unknown, conflicting or ambiguous classes require an explicit separate category. This is outcome-dependent sensitivity, not an unbiased ever-draft rate.',
      'no_plot_created':True,'manuscript_changed':False,'previous_artifacts_preserved':True,'preserved_sha256':protected}
(OUT/'class_label_audit_2024_2025_provenance.json').write_text(json.dumps(meta,indent=2)+'\n')
print(summary.to_string(index=False))
print(bands.to_string(index=False))
print('No class-based plot generated. Existing figures/data unchanged.')

