from pathlib import Path
import os,json,hashlib
OUT=Path(__file__).resolve().parent
os.environ.setdefault('MPLCONFIGDIR',str(OUT/'.matplotlib_cache'))
import pandas as pd,numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
OLD='game3d_opportunity_performance_peer_v1_20261211'
NEW='game_minutes_vs_PPM_same_game_peer_v1_20261211'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
protected={str(p):sha(p) for p in OUT.glob('*.png') if not p.name.startswith(NEW)}
source=OUT/f'{OLD}_point_occupancy.csv.gz'
occ=pd.read_csv(source)
positive=occ[occ.x_minutes.gt(0)].copy()
positive['game_ppm']=positive.y_points/positive.x_minutes
assert np.isfinite(positive.game_ppm).all()
positive.to_csv(OUT/f'{NEW}_coordinate_counts.csv.gz',index=False)
cols=['athlete_id','final_season','plottable','x_minutes','y_points','peer_ppm','Y_draft']
raw=pd.read_csv(OUT/f'{OLD}_game_membership.csv.gz',usecols=cols)
raw=raw[raw.plottable].copy()
raw['game_ppm']=raw.y_points/raw.x_minutes.where(raw.x_minutes.gt(0))
raw['peer_slice']=pd.cut(raw.peer_ppm,[0,.2,.4,.6,np.inf],right=False,labels=False)
counts=[];totals=[]
for cohort,frame in [('All seasons',raw),('Final eligible season',raw[raw.final_season])]:
 good=frame[frame.x_minutes.gt(0)]
 assert len(good)==positive.loc[positive.cohort.eq(cohort),'game_rows'].sum()
 totals.append(dict(cohort=cohort,positive_minute_records=len(good),players=good.athlete_id.nunique(),drafted_players=good.loc[good.Y_draft.eq(1),'athlete_id'].nunique(),drafted_records=int(good.Y_draft.sum()),zero_minute_records_not_plotted=int(frame.x_minutes.eq(0).sum()),above_detail_limit=int(good.game_ppm.gt(2.5).sum()),under5_minute_records=int(good.x_minutes.lt(5).sum())))
 for k,f in good.groupby('peer_slice'):
  counts.append(dict(cohort=cohort,peer_slice=int(k),game_records=len(f),players=f.athlete_id.nunique(),drafted_records=int(f.Y_draft.sum()),above_detail_limit=int(f.game_ppm.gt(2.5).sum()),max_ppm=float(f.game_ppm.max())))
pd.DataFrame(counts).to_csv(OUT/f'{NEW}_panel_counts.csv',index=False)
pd.DataFrame(totals).to_csv(OUT/f'{NEW}_cohort_counts.csv',index=False)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
colors=['#4b86b4','#d55e00'];labels=['0–<0.2','0.2–<0.4','0.4–<0.6','≥0.6']
for variant,ymax in [('full_range',7.2),('detail_0_2p5',2.5)]:
 fig,axes=plt.subplots(2,4,figsize=(21,12),sharex=True,sharey=True)
 fig.subplots_adjust(left=.065,right=.98,top=.82,bottom=.18,hspace=.3,wspace=.12)
 fig.suptitle('Minutes and scoring rate across same-game teammate-performance ranges',x=.065,ha='left',y=.97,fontsize=21)
 sub='Full recorded PPM range; every positive-minute record contributes.' if variant=='full_range' else 'Display detail: 0–2.5 PPM. Higher values remain in the full-range version and saved records; counts above the view are shown.'
 fig.text(.065,.928,sub,fontsize=12)
 legend=[Line2D([0],[0],marker='o',ls='',color=colors[0],label='No recorded draft by 2025'),Line2D([0],[0],marker='o',ls='',color=colors[1],label='Recorded drafted by 2025')]
 fig.legend(handles=legend,loc='upper left',bbox_to_anchor=(.06,.905),ncol=2,frameon=False)
 for row,cohort in enumerate(['All seasons','Final eligible season']):
  for k in range(4):
   ax=axes[row,k];f=positive[positive.cohort.eq(cohort)&positive.peer_slice.eq(k)]
   for y in [0,1]:
    v=f[f.Y_draft.eq(y)]
    ax.scatter(v.x_minutes,v.game_ppm,s=3+5*np.log1p(v.game_rows),c=colors[y],alpha=.22 if y==0 else .6,linewidths=0)
   c=next(x for x in counts if x['cohort']==cohort and x['peer_slice']==k)
   title=f'Peer mean PPM {labels[k]}\n{c["game_records"]:,} records · {c["players"]:,} players'
   if variant!='full_range':title+=f'\n{c["above_detail_limit"]:,} records above display'
   ax.set_title(title,fontsize=11,pad=9);ax.set_xlim(0,70);ax.set_ylim(0,ymax);ax.grid(alpha=.15);ax.set_axisbelow(True)
   if k==0:ax.set_ylabel(cohort+'\nGame points per minute (PPM)',fontsize=11)
   if row==1:ax.set_xlabel('Minutes in game')
   for rate in [.5,1.,2.]:ax.axhline(rate,c='#777777',ls=':',lw=.7,alpha=.35)
 notes=['Same eligible 2009–2025 source records and final team-season choices as the minutes/points figures. No new per-game minutes floor.',
 'Each record uses game points ÷ game minutes. Zero-minute records have undefined PPM and are counted separately, not assigned zero performance.',
 'Peer axis: equal-weight mean of other eligible teammates’ valid game PPM; realized performance, not a fitted roster-pressure score or pregame ability.',
 'Marker area = log-scaled coordinate count. Colors overlap; visible colored area is not draft probability. Repeated games carry each player’s recorded outcome.',
 'No smoothing or winsorization. Positive-minute source observations remain uncorrected; quality flags from the prior audit still apply.']
 for j,t in enumerate(notes):fig.text(.065,.13-j*.022,t,fontsize=10)
 fig.savefig(OUT/f'{NEW}_{variant}.png',dpi=170);plt.close(fig)
assert all(sha(Path(p))==h for p,h in protected.items())
(OUT/f'{NEW}_provenance.json').write_text(json.dumps(dict(date='2026-12-11',source=str(source),source_sha256=sha(source),peer_definition_unchanged=True,no_new_minutes_floor=True,game_ppm='game points / positive game minutes',zero_minute_handling='Excluded only from ratio display; retained and counted in underlying records.',sampling='None; all positive-minute plottable rows aggregated at identical coordinates.',full_range=[0,7.2],detail_display_only=[0,2.5],cohort_counts=totals,panel_counts=counts,previous_png_sha256=protected,manuscript_changed=False),indent=2)+'\n')
print(pd.DataFrame(totals).to_string(index=False));print(pd.DataFrame(counts).to_string(index=False));print('PASS previous PNGs unchanged; source counts match full game data.')
