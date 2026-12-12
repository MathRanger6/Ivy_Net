from pathlib import Path
import os
OUT=Path(__file__).resolve().parent
os.environ.setdefault('MPLCONFIGDIR',str(OUT/'.matplotlib_cache'))
import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
PREFIX='game3d_opportunity_performance_peer_v1_20261211'
sample=pd.read_csv(OUT/f'{PREFIX}_display_sample.csv.gz')
occupancy=pd.read_csv(OUT/f'{PREFIX}_point_occupancy.csv.gz')
slices=pd.read_csv(OUT/f'{PREFIX}_slice_counts.csv').to_dict('records')
edges=[0,.2,.4,.6,np.inf]
xmax,ymax,zmax=70.,70.,1.3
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
