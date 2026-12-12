from pathlib import Path
import os,json,hashlib
OUT=Path(__file__).resolve().parent
os.environ.setdefault('MPLCONFIGDIR',str(OUT/'.matplotlib_cache'))
import pandas as pd,numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Line3DCollection
from matplotlib.ticker import FuncFormatter
from PIL import Image
OLD='game_minutes_vs_PPM_separate_draft_status_v1_20261211'
NEW='game_minutes_PPM_frequency3D_v1_20261211'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
protected={str(p):sha(p) for p in OUT.glob('*.png') if not p.name.startswith(NEW)}
source=OUT/'game_minutes_vs_PPM_same_game_peer_v1_20261211_coordinate_counts.csv.gz'
d=pd.read_csv(source)
assert not d.duplicated(['cohort','Y_draft','peer_slice','x_minutes','game_ppm']).any()
d['panel_n']=d.groupby(['cohort','Y_draft','peer_slice']).game_rows.transform('sum')
d['percent']=100*d.game_rows/d.panel_n
assert np.allclose(d.groupby(['cohort','Y_draft','peer_slice']).percent.sum(),100)
stats=pd.read_csv(OUT/f'{OLD}_panel_counts.csv')
for c in stats.itertuples():
 t=d[d.cohort.eq(c.cohort)&d.Y_draft.eq(c.Y_draft)&d.peer_slice.eq(c.peer_slice)]
 assert t.game_rows.sum()==c.game_records
 assert t.loc[t.game_ppm.gt(2.5),'game_rows'].sum()==c.above_detail_limit
d.to_csv(OUT/f'{NEW}_exact_coordinate_counts_percentages.csv.gz',index=False)
countmax=float(np.ceil(d.game_rows.max()/5000)*5000);pctmax=float(np.ceil(d.percent.max()))
colors=['#4b86b4','#d55e00'];labels=['0–<0.2','0.2–<0.4','0.4–<0.6','≥0.6']
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10})
for co,slug in [('All seasons','all_seasons'),('Final eligible season','final_season')]:
 for mode,field,zmax in [('counts','game_rows',countmax),('percentages','percent',pctmax)]:
  for variant,ymax in [('full_range',7.2),('detail_0_2p5',2.5)]:
   fig=plt.figure(figsize=(25,14))
   fig.suptitle('How often each minutes / game-PPM combination occurs',x=.055,ha='left',fontsize=23,y=.975)
   fig.text(.055,.94,f'{co} · 2009–2025 · '+('height = number of game records' if mode=='counts' else 'height = percent of game records within that draft-status / peer-range panel'),fontsize=14)
   fig.text(.055,.912,'Blue top row: no recorded draft by 2025. Orange bottom row: recorded draftees. Peer ranges and eligibility unchanged.',fontsize=12)
   fig.text(.055,.887,'Exact recorded coordinates; no new bins or smoothing. Common height scale across all panels and both season views.',fontsize=12)
   fig.subplots_adjust(left=.015,right=.975,top=.84,bottom=.17,wspace=.08,hspace=.16)
   for status in [0,1]:
    for k in range(4):
     ax=fig.add_subplot(2,4,status*4+k+1,projection='3d')
     t=d[d.cohort.eq(co)&d.Y_draft.eq(status)&d.peer_slice.eq(k)]
     v=t[t.game_ppm.le(ymax)]
     segments=np.stack([np.column_stack([v.x_minutes,v.game_ppm,np.zeros(len(v))]),np.column_stack([v.x_minutes,v.game_ppm,v[field]])],axis=1)
     ax.add_collection3d(Line3DCollection(segments,colors=colors[status],linewidths=.65,alpha=.65))
     ax.scatter(v.x_minutes,v.game_ppm,v[field],s=2,c=colors[status],alpha=.7,depthshade=False)
     ax.set_xlim(0,70);ax.set_ylim(0,ymax);ax.set_zlim(0,zmax);ax.view_init(elev=27,azim=-57)
     ax.set_box_aspect((1.25,1,1))
     ax.set_xlabel('Minutes in game',labelpad=5,fontsize=10);ax.set_ylabel('Game PPM',labelpad=5,fontsize=10)
     ax.set_zlabel('Game records' if mode=='counts' else '% of panel records',labelpad=5,fontsize=9)
     ax.set_xticks([0,20,40,60]);ax.set_yticks([0,1,2] if ymax==2.5 else [0,2,4,6]);ax.tick_params(labelsize=8)
     if mode=='counts':ax.zaxis.set_major_formatter(FuncFormatter(lambda x,pos:f'{x/1000:g}k' if x else '0'));ax.set_zticks([0,10000,20000,30000])
     else:ax.set_zticks([0,1,2,3])
     c=stats[stats.cohort.eq(co)&stats.Y_draft.eq(status)&stats.peer_slice.eq(k)].iloc[0]
     title=f'Peer mean PPM {labels[k]}\n{int(c.game_records):,} records · {int(c.players):,} players'
     ax.set_title(title,fontsize=11,pad=9)
   notes=[('Detail display: 0–2.5 PPM; higher coordinates remain in full-range versions. Percentages keep the full panel denominator.' if variant!='full_range' else 'Full PPM range: 0–7.2. All eligible positive-minute records contribute; no clipping or winsorization.'),
    'One vertical stem per exact observed minutes/PPM combination; its top is the frequency. Height is frequency, not peer performance or draft probability.',
    'Peer mean PPM remains the column definition. Game records repeat players; these are not counts of distinct people or independent selection events.',
    'The count scale preserves unequal sample sizes; the percentage scale compares distribution shapes. Perspective can hide short stems behind tall ones.',
    'Low-minute positive appearances remain. Zero-minute rows have undefined PPM and stay saved separately. Original scatter plots and heatmaps are preserved.']
   for j,txt in enumerate(notes):fig.text(.055,.123-j*.022,txt,fontsize=11)
   path=OUT/f'{NEW}_{slug}_{mode}_{variant}.png';fig.savefig(path,dpi=150);plt.close(fig)
   im=Image.open(path);im.thumbnail((1600,1600));im.save(path.with_name(path.stem+'_check.png'))
payload=[]
for x in d.itertuples():payload.append([0 if x.cohort=='All seasons' else 1,int(x.Y_draft),int(x.peer_slice),float(x.x_minutes),float(x.game_ppm),int(x.game_rows),float(x.percent),int(x.panel_n)])
(OUT/f'{NEW}_interactive_data.json').write_text(json.dumps(dict(rows=payload,panel_counts=stats.to_dict('records'),countmax=countmax,pctmax=pctmax),separators=(',',':')))
assert all(sha(Path(p))==h for p,h in protected.items())
meta=dict(date='2026-12-11',source=str(source),source_sha256=sha(source),exact_coordinates=True,new_bins=False,smoothing=False,percentage_denominator='All positive-minute plottable game records in the same cohort, draft-status group and peer range; full panel sums to 100%.',detail_does_not_renormalize=True,common_count_height=[0,countmax],common_percentage_height=[0,pctmax],minutes=[0,70],full_ppm=[0,7.2],detail_ppm=[0,2.5],peer_ranges=[0,.2,.4,.6,'infinity'],all_old_images_preserved=protected,manuscript_changed=False)
(OUT/f'{NEW}_provenance.json').write_text(json.dumps(meta,indent=2)+'\n')
print('PASS exact count partitions, percentage sums and old-image preservation. Heights',countmax,pctmax,'; coordinates',len(d))
print(d.nlargest(3,'game_rows').to_string(index=False))
