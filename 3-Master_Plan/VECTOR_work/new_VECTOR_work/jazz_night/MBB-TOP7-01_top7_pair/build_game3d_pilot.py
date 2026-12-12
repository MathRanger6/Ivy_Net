"""Game-level opportunity/production/peer-performance pilot; no source changes."""
from pathlib import Path
import os,json,hashlib
OUT=Path(__file__).resolve().parent
os.environ.setdefault('MPLCONFIGDIR',str(OUT/'.matplotlib_cache'))
import pandas as pd,numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
ROOT=next(p for p in OUT.parents if (p/'datasets/mbb').is_dir())
PREFIX='game3d_opportunity_performance_peer_v1_20261211'
SOURCE=ROOT/'datasets/mbb/mbb_df_player_box.csv'
MEM=ROOT/'datasets/mbb/draft_extension_2022_2025/PASS_A_membership_q16_allt_min20_mg10_9_25_last_ps.csv.gz'
BRANCH=ROOT/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
protected={str(p):sha(p) for p in OUT.iterdir() if p.suffix in ['.png','.svg','.csv','.gz','.json'] and not p.name.startswith(PREFIX)}
protected[str(MEM)]=sha(MEM);protected[str(BRANCH)]=sha(BRANCH)
source_stat=[SOURCE.stat().st_size,SOURCE.stat().st_mtime_ns]
d=pd.read_csv(SOURCE,usecols=['game_id','season','game_date','athlete_id','athlete_display_name','team_id','team_short_display_name','minutes','points','did_not_play'],low_memory=False)
nraw=len(d)
for c in ['game_id','season','athlete_id','team_id','minutes','points']:d[c]=pd.to_numeric(d[c],errors='coerce')
d=d.dropna(subset=['game_id','season','athlete_id','team_id'])
d=d[d.season.between(2009,2025)&d.athlete_display_name.astype(str).str.strip().ne('-')].copy()
for c in ['game_id','season','athlete_id','team_id']:d[c]=d[c].astype(int)
tc=d.groupby(['team_id','season']).game_id.nunique()
keys=tc[tc.gt(10)].reset_index()[['team_id','season']]
d=d.merge(keys,on=['team_id','season'],validate='many_to_one')
agg=d.groupby(['athlete_id','season','team_id'],as_index=False).agg(season_minutes=('minutes','sum'),season_points=('points','sum'))
agg=agg[agg.season_minutes.ge(20)].copy()
assert len(agg)==72490
m=pd.read_csv(MEM);assert len(m)==28355 and m.Y_draft.sum()==795 and m.athlete_id.is_unique
# Match the established final-season choice without altering it.
last=agg.sort_values(['athlete_id','season','season_minutes'],ascending=[True,False,False]).drop_duplicates('athlete_id')
verify=last.merge(m,on=['athlete_id','season','team_id'],validate='one_to_one')
assert len(verify)==28355 and np.allclose(verify.season_minutes,verify.minutes) and np.allclose(verify.season_points,verify.points)
d=d.merge(agg,on=['athlete_id','season','team_id'],validate='many_to_one')
assert not d.duplicated(['athlete_id','team_id','game_id']).any()
d=d.merge(m[['athlete_id','Y_draft']],on='athlete_id',validate='many_to_one')
finalkeys=pd.MultiIndex.from_frame(m[['athlete_id','season','team_id']])
d['final_season']=pd.MultiIndex.from_frame(d[['athlete_id','season','team_id']]).isin(finalkeys)
d['explicit_dnp']=d.did_not_play.astype(str).str.lower().isin(['true','1','1.0'])
d['x_minutes']=d.minutes
d['y_points']=d.points
# Explicit nonparticipation gets an origin marker; retain original missing fields in exports.
dn=d.explicit_dnp&d.minutes.fillna(0).eq(0)&d.points.fillna(0).eq(0)
d.loc[dn,['x_minutes','y_points']]=0.
valid=d.minutes.gt(0)&d.points.ge(0)&np.isfinite(d.minutes)&np.isfinite(d.points)
d['_rate']=np.where(valid,d.points/d.minutes,np.nan)
d['_rate_sum']=d['_rate'].fillna(0.)
d['_valid']=valid.astype(int)
group=d.groupby(['season','team_id','game_id'],sort=False)
d['peer_n']=group['_valid'].transform('sum')-d['_valid']
d['peer_ppm']=(group['_rate_sum'].transform('sum')-d['_rate_sum'])/d.peer_n.replace(0,np.nan)
d['bad_zero_min_points']=d.minutes.fillna(0).eq(0)&d.points.gt(0)
d['dnp_conflict']=d.explicit_dnp&(d.minutes.gt(0)|d.points.gt(0))
d['team_game_bad_zero_min_points']=group['bad_zero_min_points'].transform('max')
d['plottable']=np.isfinite(d.x_minutes)&np.isfinite(d.y_points)&np.isfinite(d.peer_ppm)&d.peer_n.ge(1)&d.x_minutes.ge(0)&d.y_points.ge(0)
d=d.drop(columns=['_rate_sum','_valid'])
d.rename(columns={'_rate':'game_ppm'},inplace=True)
d.to_csv(OUT/f'{PREFIX}_game_membership.csv.gz',index=False)
good=d[d.plottable].copy()
# Numerical identity check for focal exclusion, including explicit DNP rows.
for row in good.sample(min(30,len(good)),random_state=11).itertuples():
 peers=d[d.season.eq(row.season)&d.team_id.eq(row.team_id)&d.game_id.eq(row.game_id)&d.athlete_id.ne(row.athlete_id)]
 rates=peers.game_ppm.dropna()
 assert len(rates)==row.peer_n and np.isclose(rates.mean(),row.peer_ppm)
edges=[0,.2,.4,.6,np.inf]
good['peer_slice']=pd.cut(good.peer_ppm,edges,right=False,labels=False,include_lowest=True)
assert good.peer_slice.notna().all()
stats=[];slices=[];samples=[]
for co,frame in [('All seasons',good),('Final eligible season',good[good.final_season])]:
 allframe=d if co=='All seasons' else d[d.final_season]
 stats.append(dict(cohort=co,source_rows=len(allframe),plotted_game_rows=len(frame),not_plottable=len(allframe)-len(frame),players=frame.athlete_id.nunique(),drafted_players=frame.loc[frame.Y_draft.eq(1),'athlete_id'].nunique(),drafted_game_rows=int(frame.Y_draft.sum()),dnp_origin_rows=int((frame.explicit_dnp&frame.x_minutes.eq(0)&frame.y_points.eq(0)).sum()),positive_minutes_under5=int((frame.x_minutes.gt(0)&frame.x_minutes.lt(5)).sum()),zero_minutes_positive_points=int(frame.bad_zero_min_points.sum()),peer_game_quality_flag_rows=int(frame.team_game_bad_zero_min_points.sum()),median_peer_ppm=float(frame.peer_ppm.median())))
 for k,cell in frame.groupby('peer_slice'):
  slices.append(dict(cohort=co,peer_slice=int(k),lower=edges[int(k)],upper=edges[int(k)+1],game_rows=len(cell),players=cell.athlete_id.nunique(),drafted_players=cell.loc[cell.Y_draft.eq(1),'athlete_id'].nunique(),drafted_game_rows=int(cell.Y_draft.sum()),median_minutes=float(cell.x_minutes.median()),median_points=float(cell.y_points.median()),positive_minutes_under5=int((cell.x_minutes.gt(0)&cell.x_minutes.lt(5)).sum())))
 # One equal-probability game-row sample per view, never oversample draftees.
 sample=frame.sample(min(30000,len(frame)),random_state=20261211).copy();sample['view']=co;samples.append(sample)
pd.DataFrame(stats).to_csv(OUT/f'{PREFIX}_cohort_counts.csv',index=False)
pd.DataFrame(slices).to_csv(OUT/f'{PREFIX}_slice_counts.csv',index=False)
sample=pd.concat(samples,ignore_index=True)
sample.to_csv(OUT/f'{PREFIX}_display_sample.csv.gz',index=False)
d[d.bad_zero_min_points|d.dnp_conflict|~d.plottable].to_csv(OUT/f'{PREFIX}_quality_flags.csv.gz',index=False)
# Full-data minute/point occupancy counts, for companion panels; no sampling.
occ=[]
for co,frame in [('All seasons',good),('Final eligible season',good[good.final_season])]:
 t=frame.groupby(['peer_slice','Y_draft','x_minutes','y_points']).size().reset_index(name='game_rows');t['cohort']=co;occ.append(t)
occupancy=pd.concat(occ,ignore_index=True);occupancy.to_csv(OUT/f'{PREFIX}_point_occupancy.csv.gz',index=False)
xmax=float(np.ceil(good.x_minutes.max()/10)*10);ymax=float(np.ceil(good.y_points.max()/10)*10);zmax=float(np.ceil(good.peer_ppm.max()*10)/10)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
colors=['#4b86b4','#d55e00']
fig=plt.figure(figsize=(19,10))
fig.suptitle('Opportunity, scoring production and same-game teammate performance',fontsize=20,y=.96)
for i,co in enumerate(['All seasons','Final eligible season']):
 ax=fig.add_subplot(1,2,i+1,projection='3d')
 t=sample[sample.view.eq(co)]
 for y in [0,1]:
  v=t[t.Y_draft.eq(y)];ax.scatter(v.x_minutes,v.y_points,v.peer_ppm,s=3 if y==0 else 7,c=colors[y],alpha=.12 if y==0 else .65,depthshade=False,label='No recorded draft by 2025' if y==0 else 'Recorded drafted by 2025')
 ax.set_xlim(0,xmax);ax.set_ylim(0,ymax);ax.set_zlim(0,zmax);ax.view_init(elev=23,azim=-58)
 ax.set_xlabel('Minutes in game',labelpad=8);ax.set_ylabel('Points in game',labelpad=8);ax.set_zlabel('Other teammates’ mean game PPM',labelpad=10)
 ax.set_title(co+'\n30,000 uniformly sampled game records',fontsize=13,pad=10)
 if i==0:fig.legend(*ax.get_legend_handles_labels(),loc='upper center',bbox_to_anchor=(.5,.915),ncol=2,frameon=False,fontsize=11)
fig.subplots_adjust(left=.02,right=.94,bottom=.18,top=.84,wspace=.06)
notes=['Each dot is a player-game; draft color is a player-level outcome. Earlier games repeat the same player’s label. No selection surface is fitted.',
'Third axis: equal-weight mean points/minute of other eligible teammates with positive, valid minutes in that game. Not a fitted roster-pressure score.',
'2009–2025; existing team-games >10 and season-minutes ≥20 eligibility retained. No added per-game minutes floor; explicit DNP plotted at (0,0).',
'Display samples only; full-data counts and companion panels are saved. “No recorded draft” is not verified lifetime nonselection.',
'Raw observations and known minute-quality flags are retained; same-game peer rates exclude undefined individual PPM. No new winsorization.']
for j,t in enumerate(notes):fig.text(.04,.125-j*.022,t,fontsize=10)
fig.savefig(OUT/f'{PREFIX}_3D.png',dpi=170);plt.close(fig)
fig,axes=plt.subplots(2,4,figsize=(21,12),sharex=True,sharey=True)
fig.subplots_adjust(left=.065,right=.98,top=.82,bottom=.18,hspace=.3,wspace=.12)
fig.suptitle('Minutes and points across same-game teammate-performance ranges',x=.065,ha='left',y=.97,fontsize=21)
fig.text(.065,.925,'All records contribute. Marker area = log-scaled count at that minutes/points coordinate; colors overlap, so visible area is not a draft rate.',fontsize=12)
legend=[Line2D([0],[0],marker='o',ls='',color=colors[0],label='No recorded draft by 2025'),Line2D([0],[0],marker='o',ls='',color=colors[1],label='Recorded drafted by 2025')]
fig.legend(handles=legend,loc='upper left',bbox_to_anchor=(.06,.90),ncol=2,frameon=False)
for row,co in enumerate(['All seasons','Final eligible season']):
 for k in range(4):
  ax=axes[row,k];t=occupancy[occupancy.cohort.eq(co)&occupancy.peer_slice.eq(k)]
  for y in [0,1]:
   v=t[t.Y_draft.eq(y)];ax.scatter(v.x_minutes,v.y_points,s=3+5*np.log1p(v.game_rows),c=colors[y],alpha=.22 if y==0 else .6,linewidths=0)
  lab=f'{edges[k]:.1f}–<{edges[k+1]:.1f}' if k<3 else '≥0.6'
  ss=next(v for v in slices if v['cohort']==co and v['peer_slice']==k)
  ax.set_title('Peer mean PPM '+lab+f"\n{ss['game_rows']:,} records · {ss['players']:,} players",fontsize=11,pad=9)
  ax.set_xlim(0,xmax);ax.set_ylim(0,ymax);ax.grid(alpha=.14);ax.set_axisbelow(True)
  if k==0:ax.set_ylabel(co+'\nPoints in game',fontsize=11)
  if row==1:ax.set_xlabel('Minutes in game')
  for ppm in [.5,1,2]:
   xx=np.array([0,min(xmax,ymax/ppm)]);ax.plot(xx,ppm*xx,c='#777777',ls=':',lw=.7,alpha=.45)
for j,t in enumerate(['Dotted slopes show PPM = 0.5, 1 and 2. Ranges partition peer performance, not focal talent or estimated thresholds.',
'Full game-row accounting: repeated players may appear in several panels. No record was sampled away from these companion panels.',
'Eligible team-seasons and stored final-season choice remain unchanged. Explicit nonparticipation is shown at the origin; undefined or missing coordinates are counted separately.',
'Same-game peer performance is realized production, not pregame ability, lineup overlap or a causal measure of competition.',
'Peer means are computed before restricting the focal display to final season. Known zero-minute scoring anomalies remain flagged in saved records.']):
 fig.text(.065,.13-j*.022,t,fontsize=10)
fig.savefig(OUT/f'{PREFIX}_companion_panels.png',dpi=170);plt.close(fig)
# Compact embedded data for the interactive artifact.
payload={}
for co,frame in sample.groupby('view',sort=False):
 payload[co]=[[round(x.x_minutes,3),round(x.y_points,3),round(x.peer_ppm,5),int(x.Y_draft),int(x.athlete_id),int(x.game_id),int(x.season),str(x.athlete_display_name),str(x.team_short_display_name),int(x.bad_zero_min_points),int(x.explicit_dnp),int(x.team_game_bad_zero_min_points)] for x in frame.itertuples()]
(OUT/f'{PREFIX}_interactive_data.json').write_text(json.dumps(dict(rows=payload,counts=stats,limits=[xmax,ymax,zmax],slices=slices),separators=(',',':')))
assert all(sha(Path(p))==h for p,h in protected.items())
assert source_stat==[SOURCE.stat().st_size,SOURCE.stat().st_mtime_ns]
meta=dict(date='2026-12-11',source=str(SOURCE),source_size_mtime=source_stat,final_membership=str(MEM),final_membership_sha256=sha(MEM),definition='Same-game equal-weight mean individual teammate PPM among eligible team-season players with positive minutes and finite nonnegative points; focal excluded. Realized performance, not formal B4 roster pressure.',season_min=2009,season_max=2025,eligible_player_team_seasons=len(agg),final_players=len(m),pressure_slices=[0,.2,.4,.6,'infinity'],no_added_game_minutes_floor=True,no_added_own_performance_band=True,no_new_winsorization=True,explicit_dnp_origin='Only explicit DNP with missing/zero minutes and missing/zero points plotted at 0,0; originals retained.',invalid_rates='Individual undefined PPM excluded from peer mean; focal point with numeric coordinates retained and flagged, not corrected.',sampling='Uniform random 30000 game rows per view, seed 20261211; not player-balanced, not outcome-balanced; full CSV and occupancy saved.',counts=stats,all_existing_artifacts_preserved=True,preserved_sha256=protected,manuscript_changed=False)
(OUT/f'{PREFIX}_provenance.json').write_text(json.dumps(meta,indent=2)+'\n')
print(pd.DataFrame(stats).to_string(index=False));print(pd.DataFrame(slices).to_string(index=False));print('limits',xmax,ymax,zmax);print('PASS preserved sources and previous figures; final season matched; LOO verified.')

