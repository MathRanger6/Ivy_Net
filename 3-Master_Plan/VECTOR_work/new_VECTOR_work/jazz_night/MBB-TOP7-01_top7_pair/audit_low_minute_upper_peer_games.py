"""Read-only game coverage audit of saved 2–2.5 SD upper-peer players."""
from pathlib import Path
import os,json,hashlib
OUT=Path(__file__).resolve().parent
ROOT=next(p for p in OUT.parents if (p/'datasets/mbb').is_dir())
import numpy as np
import pandas as pd
PREFIX='audit_low_minutes_z2_2p5_EW8_bins7_8_20261211'
BOX=ROOT/'datasets/mbb/mbb_df_player_box.csv'
SCHED=ROOT/'datasets/mbb/mbb_df_sched.csv'
TEAM=ROOT/'datasets/mbb/mbb_df_team_box.csv'
MEM=OUT/'comparability_own1_3_EW8_9_25_membership.csv.gz'
BRANCH=ROOT/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
protected={str(p):sha(p) for p in OUT.iterdir() if p.suffix in ['.png','.svg','.csv','.gz','.json'] and not p.name.startswith(PREFIX)}
protected[str(MEM)]=sha(MEM);protected[str(BRANCH)]=sha(BRANCH)
source_stats={str(p):[p.stat().st_size,p.stat().st_mtime_ns] for p in [BOX,SCHED,TEAM]}
s=pd.read_csv(MEM)
s=s[s.own_band.eq('2.0–<2.5')&s.peer_bin.isin([7,8])].copy()
assert len(s)==50 and s.athlete_id.is_unique
ids=set(s.athlete_id);ts=set(zip(s.team_id,s.season))
cols=['game_id','season','game_date','athlete_id','athlete_display_name','team_id','team_short_display_name','minutes','points','starter','did_not_play','active','team_score']
kept=[];gamekeys=[]
for d in pd.read_csv(BOX,usecols=cols,chunksize=200000,low_memory=False):
 for c in ['game_id','season','athlete_id','team_id','minutes','points','team_score']:d[c]=pd.to_numeric(d[c],errors='coerce')
 d=d.dropna(subset=['athlete_id','team_id','season'])
 d=d[d.season.between(2009,2025)&d.athlete_display_name.astype(str).str.strip().ne('-')]
 gamekeys.append(d[['team_id','season','game_id']].drop_duplicates())
 want=d.athlete_id.isin(ids)|pd.MultiIndex.from_frame(d[['team_id','season']]).isin(ts)
 kept.append(d[want].copy())
raw=pd.concat(kept,ignore_index=True)
gkeys=pd.concat(gamekeys,ignore_index=True).drop_duplicates()
gcounts=gkeys.groupby(['team_id','season']).game_id.nunique()
raw['date']=pd.to_datetime(raw.game_date,errors='coerce')
focal=raw[raw.athlete_id.isin(ids)].copy()
focal.to_csv(OUT/f'{PREFIX}_focal_game_records.csv.gz',index=False)
def truecol(x):return x.astype(str).str.lower().isin(['true','1','1.0'])
sched=pd.read_csv(SCHED,usecols=['game_id','season','home_id','away_id','status_type_completed','game_date','status_type_name'],low_memory=False)
for c in ['game_id','season','home_id','away_id']:sched[c]=pd.to_numeric(sched[c],errors='coerce')
sch=pd.concat([sched.rename(columns={'home_id':'team_id'}),sched.rename(columns={'away_id':'team_id'})],ignore_index=True)
sch=sch[pd.MultiIndex.from_frame(sch[['team_id','season']]).isin(ts)].copy()
sch['completed']=truecol(sch.status_type_completed)
sch.to_csv(OUT/f'{PREFIX}_matched_schedule_rows.csv.gz',index=False)
tb=pd.read_csv(TEAM,usecols=['game_id','season','team_id','game_date','team_score'],low_memory=False)
for c in ['game_id','season','team_id']:tb[c]=pd.to_numeric(tb[c],errors='coerce')
tb=tb[pd.MultiIndex.from_frame(tb[['team_id','season']]).isin(ts)]
details=[];missing=[];rows=[];histories=[]
for rr in s.itertuples():
 teamraw=raw[raw.team_id.eq(rr.team_id)&raw.season.eq(rr.season)]
 p=teamraw[teamraw.athlete_id.eq(rr.athlete_id)].copy()
 assert np.isclose(p.minutes.sum(),rr.minutes) and np.isclose(p.points.sum(),rr.points)
 games=teamraw.groupby('game_id').agg(date=('date','min'),sum_minutes=('minutes','sum'),sum_points=('points','sum'),team_score=('team_score','first'),n_records=('athlete_id','size'),n_athletes=('athlete_id','nunique'))
 games['points_agree']=games.sum_points.eq(games.team_score)
 teamids=set(games.index)
 schp=sch[sch.team_id.eq(rr.team_id)&sch.season.eq(rr.season)&sch.completed]
 schids=set(schp.game_id.dropna())
 tbids=set(tb.loc[tb.team_id.eq(rr.team_id)&tb.season.eq(rr.season),'game_id'].dropna())
 pgids=set(p.game_id.dropna());pos=p[p.minutes.gt(0)]
 row=rr._asdict();row.pop('Index',None)
 row.update(audit_under_200_minutes=bool(rr.minutes<200),raw_rows=len(p),player_games=p.game_id.nunique(),positive_minute_games=pos.game_id.nunique(),zero_minute_rows=int(p.minutes.eq(0).sum()),missing_minute_rows=int(p.minutes.isna().sum()),explicit_dnp_rows=int(truecol(p.did_not_play).sum()),starter_rows=int(truecol(p.starter).sum()),duplicate_player_game_rows=int(p.duplicated(['game_id']).sum()),player_first_date=str(p.date.min().date()),player_last_date=str(p.date.max().date()),positive_first_date=str(pos.date.min().date()),positive_last_date=str(pos.date.max().date()),team_games=len(teamids),team_first_date=str(games.date.min().date()),team_last_date=str(games.date.max().date()),minutes_per_positive_game=float(rr.minutes/pos.game_id.nunique()),median_minutes_positive=float(pos.minutes.median()),max_minutes_game=float(p.minutes.max()),team_games_without_player_row=len(teamids-pgids),schedule_completed_games=len(schids),schedule_completed_without_player_box=len(schids-teamids),player_box_games_not_completed_schedule=len(teamids-schids),team_box_games=len(tbids),team_box_without_player_box=len(tbids-teamids),games_points_sum_agrees=int(games.points_agree.sum()),games_points_sum_disagrees=int((~games.points_agree).sum()),team_game_minutes_min=float(games.sum_minutes.min()),team_game_minutes_max=float(games.sum_minutes.max()),team_games_total_minutes_below_190=int(games.sum_minutes.lt(190).sum()))
 for gid in sorted(schids-teamids):missing.append(dict(athlete_id=rr.athlete_id,team_id=rr.team_id,season=rr.season,game_id=gid,reason='completed_schedule_without_team_player_box'))
 for gid in sorted(teamids):
  cell=p[p.game_id.eq(gid)]
  g=games.loc[gid]
  details.append(dict(athlete_id=rr.athlete_id,name=rr.athlete_display_name,team_id=rr.team_id,season=rr.season,peer_bin=rr.peer_bin,game_id=gid,date=str(g.date.date()),player_row_present=len(cell)>0,player_rows=len(cell),minutes=float(cell.minutes.sum()) if len(cell) else np.nan,points=float(cell.points.sum()) if len(cell) else np.nan,explicit_dnp=bool(truecol(cell.did_not_play).any()),team_points_agree=bool(g.points_agree),team_sum_minutes=float(g.sum_minutes)))
 hist=focal[focal.athlete_id.eq(rr.athlete_id)].groupby(['team_id','season'],as_index=False).agg(minutes=('minutes','sum'),points=('points','sum'),games=('game_id','nunique'),name=('team_short_display_name','last'))
 hist['team_games']=[int(gcounts.loc[(x.team_id,x.season)]) for x in hist.itertuples()]
 hist['eligible']=hist.minutes.ge(20)&hist.team_games.gt(10)
 hist['athlete_id']=rr.athlete_id
 hist['selected']=hist.team_id.eq(rr.team_id)&hist.season.eq(rr.season)
 row['same_season_other_teams']=int((hist.season.eq(rr.season)&hist.team_id.ne(rr.team_id)).sum())
 row['later_observed_seasons']=int(hist.loc[hist.season.gt(rr.season),'season'].nunique())
 row['later_eligible_records']=int((hist.season.gt(rr.season)&hist.eligible).sum())
 assert row['later_eligible_records']==0
 row['later_minutes']=float(hist.loc[hist.season.gt(rr.season),'minutes'].sum())
 rows.append(row);histories.append(hist)
audit=pd.DataFrame(rows).sort_values(['peer_bin','minutes'])
audit.to_csv(OUT/f'{PREFIX}_player_audit.csv',index=False)
pd.DataFrame(details).to_csv(OUT/f'{PREFIX}_team_game_player_presence.csv',index=False)
pd.DataFrame(missing,columns=['athlete_id','team_id','season','game_id','reason']).to_csv(OUT/f'{PREFIX}_missing_team_games.csv',index=False)
pd.concat(histories).to_csv(OUT/f'{PREFIX}_observed_player_team_season_history.csv',index=False)
validity=[]
for x in audit.itertuples():
 q=focal[focal.athlete_id.eq(x.athlete_id)&focal.team_id.eq(x.team_id)&focal.season.eq(x.season)]
 dn=truecol(q.did_not_play);mi=q.minutes.isna()
 validity.append(dict(athlete_id=x.athlete_id,team_id=x.team_id,season=x.season,athlete_display_name=x.athlete_display_name,missing_minutes_with_dnp=int((mi&dn).sum()),missing_minutes_without_dnp=int((mi&~dn).sum()),nonpositive_minutes_positive_points=int((q.minutes.le(0)&q.points.gt(0)).sum()),dnp_with_positive_minutes=int((dn&q.minutes.gt(0)).sum())))
pd.DataFrame(validity).to_csv(OUT/f'{PREFIX}_minute_validity_flags.csv',index=False)
summary=[]
for cohort,sub in [('Full',audit),('Earlier',audit[audit.season.le(2023)])]:
 for binid in [7,8]:
  v=sub[sub.peer_bin.eq(binid)]
  for low in [False,True]:
   w=v[v.audit_under_200_minutes] if low else v
   summary.append(dict(cohort=cohort,peer_bin=binid,scope='Under 200 recorded minutes (audit flag only)' if low else 'All players',players=len(w),drafts=int(w.Y_draft.sum()),median_minutes=float(w.minutes.median()),median_positive_games=float(w.positive_minute_games.median()),median_minutes_per_positive_game=float(w.minutes_per_positive_game.median()),min_team_games=int(w.team_games.min()),max_team_games=int(w.team_games.max()),players_missing_any_schedule_game=int(w.schedule_completed_without_player_box.gt(0).sum()),players_with_any_point_sum_mismatch=int(w.games_points_sum_disagrees.gt(0).sum()),players_with_later_observed_season=int(w.later_observed_seasons.gt(0).sum())))
pd.DataFrame(summary).to_csv(OUT/f'{PREFIX}_summary.csv',index=False)
assert all(sha(Path(p))==h for p,h in protected.items())
assert all([Path(p).stat().st_size,Path(p).stat().st_mtime_ns]==v for p,v in source_stats.items())
(OUT/f'{PREFIX}_provenance.json').write_text(json.dumps(dict(date='2026-12-11',source_membership=str(MEM),source_sha256=sha(MEM),source_files_size_mtime=source_stats,audit_scope='All 50 final-season players at 2<=perf<2.5 in fixed EW8 bins 7 and 8',low_minutes_flag='Below 200 recorded minutes, descriptive triage only; not eligibility filter',all_saved_points_minutes_reproduced=True,no_later_eligible_record_for_any_focal_player=True,schedule_reference='Saved completed ESPN schedule rows; not an independently verified complete schedule',no_filters_or_outcomes_changed=True,preserved_sha256=protected,preservation_verified=True),indent=2)+'\n')
print(pd.DataFrame(summary).to_string(index=False))
cols=['athlete_display_name','season','peer_bin','minutes','points','player_games','positive_minute_games','explicit_dnp_rows','minutes_per_positive_game','max_minutes_game','team_games','team_games_without_player_row','schedule_completed_games','schedule_completed_without_player_box','games_points_sum_disagrees','team_games_total_minutes_below_190','same_season_other_teams','later_observed_seasons','later_minutes','player_first_date','player_last_date','positive_last_date']
print(audit[audit.audit_under_200_minutes][cols].round(2).to_string(index=False))
print('DUPLICATES',audit.duplicate_player_game_rows.sum(),'MISSING MINUTES',audit.missing_minute_rows.sum())

