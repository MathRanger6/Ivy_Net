from pathlib import Path
import os,json,hashlib
OUT=Path(__file__).resolve().parent
D=OUT/'player_centroids_v1_20261211'
os.environ.setdefault('MPLCONFIGDIR',str(OUT/'.matplotlib_cache'))
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
source=D/'player_centroids.csv.gz'
original_hash=hashlib.sha256(source.read_bytes()).hexdigest()
c=pd.read_csv(source)
fig,axes=plt.subplots(1,2,figsize=(15,7),sharex=True,sharey=True)
fig.suptitle('Player centroids: peer performance and own scoring rate, with draft groups overlaid',fontsize=19,y=.97)
fig.text(.075,.91,'One dot per player · same centroid definitions, players and axis limits as the separate views',fontsize=11)
for ax,view in zip(axes,['All seasons','Final eligible season']):
    f=c[c.view.eq(view)]; a=f[f.Y_draft.eq(0)]; b=f[f.Y_draft.eq(1)]
    assert len(a)==27560 and len(b)==795
    ax.scatter(a.mean_peer_ppm,a.mean_game_ppm,s=9,c='#4b86b4',alpha=.35,linewidths=0)
    ax.scatter(b.mean_peer_ppm,b.mean_game_ppm,s=12,facecolors='none',edgecolors='#d55e00',alpha=.85,linewidths=.6)
    ax.set(xlim=(0,.7),ylim=(0,1.4),xlabel='Mean same-game peer PPM',title=view)
    ax.grid(alpha=.17);ax.set_axisbelow(True)
axes[0].set_ylabel('Mean game points per minute (PPM)')
fig.legend(handles=[Line2D([0],[0],marker='o',ls='',color='#4b86b4',label='No recorded draft by 2025 · 27,560 players'),
                    Line2D([0],[0],marker='o',ls='',markerfacecolor='none',color='#d55e00',label='Recorded drafted by 2025 · 795 players')],loc='upper center',bbox_to_anchor=(.5,.88),ncol=2,frameon=False)
fig.subplots_adjust(left=.075,right=.975,top=.78,bottom=.21,wspace=.09)
fig.text(.075,.13,'Blue filled dots and orange open circles distinguish overlapping groups; orange is drawn last for visibility.',fontsize=10)
fig.text(.075,.095,'All players remain. Opacity and marker style aid viewing; colored area is not a normalized density or a draft probability.',fontsize=10)
fig.text(.075,.06,'Peer PPM is the mean of same-game leave-one-out teammate rates. Minutes and own performance are not held fixed.',fontsize=10)
fig.savefig(D/'centroids_overlay_peer_own_ppm_all_and_final.png',dpi=160);plt.close(fig)
assert hashlib.sha256(source.read_bytes()).hexdigest()==original_hash

print("Saved peer-versus-own performance overlay for both views; source unchanged.")
