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
NEW='game_minutes_PPM_frequency3D_panel_scales_v1_20261211'
COUNT_LIMITS=[[2000,35000,5000,250],[25,200,50,5]]
PERCENT_LIMITS=[[2,3,2.5,3],[1,.6,.7,2.5]]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
protected={str(p):sha(p) for p in OUT.glob('*.png') if not p.name.startswith(NEW)}
source=OUT/'game_minutes_PPM_frequency3D_v1_20261211_exact_coordinate_counts_percentages.csv.gz'
d=pd.read_csv(source)
stats=pd.read_csv(OUT/'game_minutes_vs_PPM_separate_draft_status_v1_20261211_panel_counts.csv')
countmax=35000.;pctmax=3.
for (status,k),t in d.groupby(['Y_draft','peer_slice']):
 assert t.game_rows.max()<=COUNT_LIMITS[status][k] and t.percent.max()<=PERCENT_LIMITS[status][k]
for status in [0,1]:
 t=d[d.Y_draft.eq(status)]
 assert t.game_rows.max()<=([35000,200][status]) and t.percent.max()<=([3,2.5][status])
assert np.allclose(d.groupby(['cohort','Y_draft','peer_slice']).percent.sum(),100)
colors=['#4b86b4','#d55e00'];labels=['0–<0.2','0.2–<0.4','0.4–<0.6','≥0.6']
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10})
for co,slug in [('All seasons','all_seasons'),('Final eligible season','final_season')]:
 for mode,field,zmax in [('counts','game_rows',countmax),('percentages','percent',pctmax)]:
  for variant,ymax in [('full_range',7.2),('detail_0_2p5',2.5)]:
   fig=plt.figure(figsize=(25,14))
   fig.suptitle('How often each minutes / game-PPM combination occurs',x=.055,ha='left',fontsize=23,y=.975)
   fig.text(.055,.94,f'{co} · 2009–2025 · '+('height = number of game records' if mode=='counts' else 'height = percent of game records within that draft-status / peer-range panel'),fontsize=14)
   fig.text(.055,.912,'Blue top row: no recorded draft by 2025. Orange bottom row: recorded draftees. Peer ranges and eligibility unchanged.',fontsize=12)
   fig.text(.055,.887,'DIFFERENT PANEL SCALES: read each height axis. Compare shapes and locations; apparent heights are not comparable.',fontsize=13,fontweight='bold')
   fig.subplots_adjust(left=.015,right=.975,top=.84,bottom=.17,wspace=.08,hspace=.16)
   for status in [0,1]:
    for k in range(4):
     zmax=(COUNT_LIMITS if mode=='counts' else PERCENT_LIMITS)[status][k]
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
     ax.set_zticks(({2000:[0,500,1000,1500,2000],35000:[0,10000,20000,30000,35000],5000:[0,1000,2000,3000,4000,5000],250:[0,50,100,150,200,250],25:[0,5,10,15,20,25],200:[0,50,100,150,200],50:[0,10,20,30,40,50],5:[0,1,2,3,4,5]}[int(zmax)]) if mode=='counts' else np.linspace(0,zmax,5))
     ax.zaxis.set_major_formatter(FuncFormatter(lambda x,pos:f'{x/1000:g}k' if x>=1000 else f'{x:g}'))
     c=stats[stats.cohort.eq(co)&stats.Y_draft.eq(status)&stats.peer_slice.eq(k)].iloc[0]
     title=f'Peer mean PPM {labels[k]}\n{int(c.game_records):,} records · {int(c.players):,} players'
     title+=f'\nHeight 0–{zmax:,.0f} records' if mode=='counts' else f'\nHeight 0–{zmax:g}%'
     ax.set_title(title,fontsize=10,pad=9)
   notes=[('Detail display: 0–2.5 PPM; higher coordinates remain in full-range versions. Percentages keep the full panel denominator.' if variant!='full_range' else 'Full PPM range: 0–7.2. All eligible positive-minute records contribute; no clipping or winsorization.'),
    'One vertical stem per exact observed minutes/PPM combination; its top is the frequency. Height is frequency, not peer performance or draft probability.',
    'Peer mean PPM remains the column definition. Game records repeat players; these are not counts of distinct people or independent selection events.',
    'Each panel has its own height limit, held fixed for that same status / peer range across both season views. No towers are clipped.',
    'Low-minute positive appearances remain. Zero-minute rows have undefined PPM and stay saved separately. Original scatter plots and heatmaps are preserved.']
   for j,txt in enumerate(notes):fig.text(.055,.123-j*.022,txt,fontsize=11)
   path=OUT/f'{NEW}_{slug}_{mode}_{variant}.png';fig.savefig(path,dpi=150);plt.close(fig)
   im=Image.open(path);im.thumbnail((1600,1600));im.save(path.with_name(path.stem+'_check.png'))

assert all(sha(Path(p))==h for p,h in protected.items())
(OUT/f'{NEW}_provenance.json').write_text(json.dumps(dict(date='2026-12-11',source=str(source),source_sha256=sha(source),count_limits_by_status_and_peer=COUNT_LIMITS,percentage_limits_by_status_and_peer=PERCENT_LIMITS,ceiling_applies_across_both_season_views=True,heights_not_comparable_between_panels=True,coordinates_and_frequencies_unchanged=True,no_height_clipping=True,previous_png_sha256=protected,manuscript_changed=False),indent=2)+'\n')
print('PASS: all coordinates/heights inside individual panel limits; percentages unchanged; all previous PNGs preserved.')
