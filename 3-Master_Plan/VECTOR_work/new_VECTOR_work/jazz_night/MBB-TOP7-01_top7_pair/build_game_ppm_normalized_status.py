from pathlib import Path
import os,json,hashlib
OUT=Path(__file__).resolve().parent
os.environ.setdefault('MPLCONFIGDIR',str(OUT/'.matplotlib_cache'))
import numpy as np,pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
OLD='game_minutes_vs_PPM_separate_draft_status_v1_20261211'
NEW='game_minutes_vs_PPM_normalized_draft_status_v1_20261211'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
protected={str(p):sha(p) for p in OUT.glob('*.png') if not p.name.startswith(NEW)}
source=OUT/'game_minutes_vs_PPM_same_game_peer_v1_20261211_coordinate_counts.csv.gz'
d=pd.read_csv(source)
stats=pd.read_csv(OUT/f'{OLD}_panel_counts.csv')
xe=np.arange(0.,70.001,5.);ye=np.round(np.arange(0.,7.20001,.1),10)
# Right-closed cells keep exact 2.5 PPM observations inside the 0–2.5 detail display.
d['minute_bin']=np.maximum(0,np.searchsorted(xe,d.x_minutes,side='left')-1)
d['ppm_bin']=np.maximum(0,np.searchsorted(ye,d.game_ppm,side='left')-1)
assert d.x_minutes.gt(0).all() and d.minute_bin.between(0,len(xe)-2).all() and d.ppm_bin.between(0,len(ye)-2).all()
b=d.groupby(['cohort','Y_draft','peer_slice','minute_bin','ppm_bin']).game_rows.sum().reset_index()
b['panel_records']=b.groupby(['cohort','Y_draft','peer_slice']).game_rows.transform('sum')
b['status_records']=b.groupby(['cohort','Y_draft']).game_rows.transform('sum')
b['within_peer_percent']=100*b.game_rows/b.panel_records
b['within_status_percent']=100*b.game_rows/b.status_records
b['minutes_lower']=xe[b.minute_bin.to_numpy()];b['minutes_upper']=xe[b.minute_bin.to_numpy()+1]
b['ppm_lower']=ye[b.ppm_bin.to_numpy()];b['ppm_upper']=ye[b.ppm_bin.to_numpy()+1]
assert np.allclose(b.groupby(['cohort','Y_draft','peer_slice']).within_peer_percent.sum(),100)
assert np.allclose(b.groupby(['cohort','Y_draft']).within_status_percent.sum(),100)
summ=[]
for key,f in b.groupby(['cohort','Y_draft','peer_slice']):
 co,status,k=key
 s=stats[stats.cohort.eq(co)&stats.Y_draft.eq(status)&stats.peer_slice.eq(k)].iloc[0]
 assert f.game_rows.sum()==s.game_records
 summ.append(dict(cohort=co,Y_draft=int(status),peer_slice=int(k),game_records=int(s.game_records),players=int(s.players),peer_range_share_percent=float(f.within_status_percent.sum()),above_detail_records=int(s.above_detail_limit),above_detail_within_peer_percent=100*int(s.above_detail_limit)/int(s.game_records),above_detail_within_status_percent=100*int(s.above_detail_limit)/int(f.status_records.iloc[0])))
s=pd.DataFrame(summ)
b.to_csv(OUT/f'{NEW}_cell_percentages.csv.gz',index=False)
s.to_csv(OUT/f'{NEW}_peer_range_shares.csv',index=False)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
peerlabels=['0–<0.2','0.2–<0.4','0.4–<0.6','≥0.6']
scales={v:float(np.ceil(b[v].max())) for v in ['within_peer_percent','within_status_percent']}
for co,slug in [('All seasons','all_seasons'),('Final eligible season','final_season')]:
 for mode,field in [('within_peer','within_peer_percent'),('within_status','within_status_percent')]:
  for variant,ymax in [('full_range',7.2),('detail_0_2p5',2.5)]:
   fig,axes=plt.subplots(2,4,figsize=(21,12.5),sharex=True,sharey=True)
   fig.subplots_adjust(left=.075,right=.93,top=.80,bottom=.20,hspace=.46,wspace=.14)
   fig.suptitle('Minutes and game PPM: normalized distributions by draft status',x=.075,ha='left',y=.975,fontsize=20)
   fig.text(.075,.937,f'{co} · 2009–2025 · identical minutes, PPM and peer-range definitions',fontsize=13)
   definition='Each full-range panel sums to 100%: compare the minutes/PPM distribution within the same peer range.' if mode=='within_peer' else 'Each full-range draft-status row sums to 100% across its four peer ranges: compare the joint distribution.'
   fig.text(.075,.907,definition,fontsize=12)
   fig.text(.075,.878,'Equal cells: 5 minutes × 0.1 PPM. One common linear color scale across both season views; darker = larger percentage.',fontsize=11)
   fig.text(.075,.852,('Detail display 0–2.5 PPM; percentages retain the full-range denominator (no renormalization).' if variant!='full_range' else 'Full-range display 0–7.2 PPM; all eligible positive-minute records included.'),fontsize=11)
   for status in [0,1]:
    for k in range(4):
     ax=axes[status,k];f=b[b.cohort.eq(co)&b.Y_draft.eq(status)&b.peer_slice.eq(k)]
     matrix=np.zeros((len(ye)-1,len(xe)-1));matrix[f.ppm_bin.to_numpy(),f.minute_bin.to_numpy()]=f[field]
     mesh=ax.pcolormesh(xe,ye,matrix,cmap='Blues',vmin=0,vmax=scales[field],shading='flat',rasterized=True)
     c=s[s.cohort.eq(co)&s.Y_draft.eq(status)&s.peer_slice.eq(k)].iloc[0]
     title=f'Peer mean PPM {peerlabels[k]}\n{int(c.game_records):,} records · {int(c.players):,} players\n{c.peer_range_share_percent:.2f}% of this status group’s games'
     ax.set_title(title,fontsize=10.5,pad=9)
     ax.set_xlim(0,70);ax.set_ylim(0,ymax)
     if k==0:ax.set_ylabel(('No recorded draft by 2025' if status==0 else 'Recorded drafted by 2025')+'\nGame points per minute (PPM)',fontsize=11)
     if status==1:ax.set_xlabel('Minutes in game')
   ca=fig.add_axes([.947,.24,.012,.51]);cb=fig.colorbar(mesh,cax=ca)
   cb.set_label('% of this panel’s game records per cell' if mode=='within_peer' else '% of this draft-status group’s game records per cell',fontsize=10)
   omitted=s[s.cohort.eq(co)]
   detail=[]
   for status in [0,1]:
    vals=omitted[omitted.Y_draft.eq(status)].sort_values('peer_slice')
    col='above_detail_within_peer_percent' if mode=='within_peer' else 'above_detail_within_status_percent'
    detail.append(('Top' if status==0 else 'Bottom')+' row: '+', '.join(f'{v:.3f}%' for v in vals[col]))
   notes=[('Above 2.5 PPM, left to right — '+'; '.join(detail)) if variant!='full_range' else 'Panel titles report the proportion of each draft-status group’s games in that peer range; these shares sum to 100% across each row.',
    'Game-record percentages, not player-balanced distributions or selection probabilities. A player can contribute many games and appear in several columns.',
    'Same-game LOO peer scores were computed before splitting by draft status; eligible teammates are not restricted to the displayed outcome group.',
    'No additional minutes filter, smoothing or winsorization. Zero-minute records have undefined PPM and remain saved separately.',
    'No recorded draft by 2025 does not establish lifetime nonselection. Previous scatter plots and all positive-minute records are preserved.']
   for j,t in enumerate(notes):fig.text(.075,.145-j*.023,t,fontsize=9.6)
   path=OUT/f'{NEW}_{slug}_{mode}_{variant}.png';fig.savefig(path,dpi=170);plt.close(fig)
   im=Image.open(path);im.thumbnail((1500,1500));im.save(path.with_name(path.stem+'_check.png'))
assert all(sha(Path(p))==h for p,h in protected.items())
meta=dict(date='2026-12-11',source=str(source),source_sha256=sha(source),new_prefix=NEW,minutes_edges=xe.tolist(),ppm_edges=ye.tolist(),cell_convention='Right closed, first includes zero; positive minutes only. Exact 2.5 PPM stays in detail.',within_peer_denominator='Game records in same cohort, draft status and peer range; full panel sums to 100%.',within_status_denominator='Game records in same cohort and draft status; four full panels in row sum to 100%.',display_detail_denominator_unchanged=True,linear_color_maxima=scales,player_weighting=False,counts_unchanged=True,previous_png_sha256=protected,manuscript_changed=False)
(OUT/f'{NEW}_provenance.json').write_text(json.dumps(meta,indent=2)+'\n')
print(s.to_string(index=False));print('PASS both normalizations sum to 100%; old counts and images unchanged; color maxima',scales)
