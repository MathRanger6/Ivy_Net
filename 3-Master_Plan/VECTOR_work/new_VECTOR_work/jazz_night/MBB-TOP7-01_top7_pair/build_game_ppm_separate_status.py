from pathlib import Path
import os,json,hashlib
OUT=Path(__file__).resolve().parent
os.environ.setdefault('MPLCONFIGDIR',str(OUT/'.matplotlib_cache'))
import pandas as pd,numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
OLD='game_minutes_vs_PPM_same_game_peer_v1_20261211'
NEW='game_minutes_vs_PPM_separate_draft_status_v1_20261211'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
protected={str(p):sha(p) for p in OUT.glob('*.png') if not p.name.startswith(NEW)}
source=OUT/f'{OLD}_coordinate_counts.csv.gz'
occ=pd.read_csv(source)
assert occ.x_minutes.gt(0).all() and np.allclose(occ.game_ppm,occ.y_points/occ.x_minutes)
raw=pd.read_csv(OUT/'game3d_opportunity_performance_peer_v1_20261211_game_membership.csv.gz',usecols=['athlete_id','final_season','plottable','x_minutes','y_points','peer_ppm','Y_draft'])
raw=raw[raw.plottable&raw.x_minutes.gt(0)].copy()
raw['game_ppm']=raw.y_points/raw.x_minutes
raw['peer_slice']=pd.cut(raw.peer_ppm,[0,.2,.4,.6,np.inf],right=False,labels=False)
records=[];totals=[]
for co,frame in [('All seasons',raw),('Final eligible season',raw[raw.final_season])]:
 for status,f in frame.groupby('Y_draft'):
  totals.append(dict(cohort=co,Y_draft=int(status),game_records=len(f),players=f.athlete_id.nunique(),under5_minute_records=int(f.x_minutes.lt(5).sum()),above_detail_limit=int(f.game_ppm.gt(2.5).sum())))
 for (status,k),f in frame.groupby(['Y_draft','peer_slice']):
  c=occ[occ.cohort.eq(co)&occ.Y_draft.eq(status)&occ.peer_slice.eq(k)]
  assert c.game_rows.sum()==len(f)
  records.append(dict(cohort=co,Y_draft=int(status),peer_slice=int(k),game_records=len(f),players=f.athlete_id.nunique(),under5_minute_records=int(f.x_minutes.lt(5).sum()),above_detail_limit=int(f.game_ppm.gt(2.5).sum()),median_minutes=float(f.x_minutes.median()),median_game_ppm=float(f.game_ppm.median())))
stats=pd.DataFrame(records);summ=pd.DataFrame(totals)
prior=pd.read_csv(OUT/f'{OLD}_panel_counts.csv')
for c in prior.itertuples():
 s=stats[stats.cohort.eq(c.cohort)&stats.peer_slice.eq(c.peer_slice)]
 assert s.game_records.sum()==c.game_records and s.above_detail_limit.sum()==c.above_detail_limit
 assert s.loc[s.Y_draft.eq(1),'game_records'].sum()==c.drafted_records
assert summ.groupby('cohort').players.sum().eq(28355).all()
stats.to_csv(OUT/f'{NEW}_panel_counts.csv',index=False)
summ.to_csv(OUT/f'{NEW}_cohort_status_counts.csv',index=False)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
colors=['#4b86b4','#d55e00'];peers=['0–<0.2','0.2–<0.4','0.4–<0.6','≥0.6']
for cohort,slug in [('All seasons','all_seasons'),('Final eligible season','final_season')]:
 for variant,ymax in [('full_range',7.2),('detail_0_2p5',2.5)]:
  fig,axes=plt.subplots(2,4,figsize=(21,12),sharex=True,sharey=True)
  fig.subplots_adjust(left=.075,right=.98,top=.81,bottom=.18,hspace=.40,wspace=.13)
  fig.suptitle('Minutes and game PPM, separated by recorded draft status',x=.075,ha='left',y=.975,fontsize=21)
  fig.text(.075,.934,f'{cohort} · 2009–2025 · same peer ranges, eligibility and recorded outcomes as the overlaid version',fontsize=13)
  fig.text(.075,.904,'No recorded draft by 2025 (top row)',color=colors[0],fontsize=12)
  fig.text(.40,.904,'Recorded drafted by 2025 (bottom row)',color=colors[1],fontsize=12)
  detail='Display detail: 0–2.5 PPM; higher records retained in full-range version. Panel counts include those above the display.' if variant!='full_range' else 'Full recorded PPM range; no clipping, winsorization or sampling. All eligible positive-minute records contribute.'
  fig.text(.075,.875,detail,fontsize=11)
  for status in [0,1]:
   for k in range(4):
    ax=axes[status,k];f=occ[occ.cohort.eq(cohort)&occ.Y_draft.eq(status)&occ.peer_slice.eq(k)]
    c=stats[stats.cohort.eq(cohort)&stats.Y_draft.eq(status)&stats.peer_slice.eq(k)].iloc[0]
    ax.scatter(f.x_minutes,f.game_ppm,s=3+5*np.log1p(f.game_rows),color=colors[status],alpha=.5,linewidths=0)
    title=f'Peer mean PPM {peers[k]}\n{int(c.game_records):,} records · {int(c.players):,} players'
    if variant!='full_range':title+=f'\n{int(c.above_detail_limit):,} records above display'
    ax.set_title(title,fontsize=11,pad=8)
    ax.set_xlim(0,70);ax.set_ylim(0,ymax);ax.grid(alpha=.15);ax.set_axisbelow(True)
    if k==0:ax.set_ylabel(('No recorded draft by 2025' if status==0 else 'Recorded drafted by 2025')+'\nGame points per minute (PPM)',fontsize=11)
    if status==1:ax.set_xlabel('Minutes in game')
    for rate in [.5,1,2]:ax.axhline(rate,c='#777777',ls=':',lw=.7,alpha=.35)
  notes=['Only the display grouping changes. Marker area uses the same log-scaled coordinate counts; both groups now have identical opacity (0.5).',
   'Counts are not normalized within draft groups. Different densities reflect unequal group sizes and repeated games; they are not selection probabilities.',
   'Peer mean: equal-weight same-game PPM of other eligible teammates with valid positive minutes, computed before splitting by draft status.',
   'All positive-minute appearances remain. Zero-minute records have undefined PPM and remain saved separately. Low minutes are not an exclusion.',
   'No recorded draft by 2025 does not establish lifetime nonselection. Realized peer production is not fitted roster pressure or pregame talent.']
  for j,t in enumerate(notes):fig.text(.075,.13-j*.022,t,fontsize=10)
  path=OUT/f'{NEW}_{slug}_{variant}.png';fig.savefig(path,dpi=170);plt.close(fig)
  im=Image.open(path);im.thumbnail((1500,1500));im.save(path.with_name(path.stem+'_check.png'))
assert all(sha(Path(p))==h for p,h in protected.items())
meta=dict(date='2026-12-11',source=str(source),source_sha256=sha(source),axes_minutes=[0,70],full_ppm=[0,7.2],detail_ppm=[0,2.5],peer_ranges=[0,.2,.4,.6,'infinity'],grouping='One figure per season view; separate rows for Y_draft 0 and 1.',marker_area='3 + 5*log1p(game count at coordinate)',opacity=.5,group_normalization=False,sampling=False,cohort_status_counts=totals,panel_counts=records,unchanged_previous_png_sha256=protected,manuscript_changed=False)
(OUT/f'{NEW}_provenance.json').write_text(json.dumps(meta,indent=2)+'\n')
print(summ.to_string(index=False));print(stats.to_string(index=False));print('PASS exact partition of previous counts and preservation of all previous PNGs.')
