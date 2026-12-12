from pathlib import Path
import os,json,hashlib
P=Path(__file__).resolve().parent
os.environ.setdefault('MPLCONFIGDIR',str(P/'.mplcache'))
import numpy as np,pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
M=json.loads((P/'fit_frozen.json').read_text())
assert M['labels_read'] is False
for f,h in M['fit_files_sha256'].items():assert sha(P/f)==h
S=Path(M['source']);assert sha(S)==M['source_sha256']
s=pd.read_csv(P/'unlabelled_player_scores.csv.gz')
labels=pd.read_csv(S,usecols=['view','athlete_id','Y_draft','last_season','n_games','mean_game_ppm','mean_minutes','mean_peer_ppm'])
s=s.merge(labels,on=['view','athlete_id'],how='left',validate='one_to_one')
assert len(s)==56710 and s.Y_draft.notna().all()
s.to_csv(P/'player_scores_with_labels_revealed.csv.gz',index=False)
VIEWS=['Final eligible season','All seasons']
summary=[]
for v in VIEWS:
 g=s[s.view.eq(v)];assert len(g)==28355 and g.Y_draft.sum()==795
 for y,t in g.groupby('Y_draft'):
  r={'view':v,'Y_draft':int(y),'players':len(t),'last_season_2024_25':int(t.last_season.ge(2024).sum())}
  for k in ['PC1','PC2','PC3','mean_game_ppm','mean_minutes','mean_peer_ppm']:
   r[k+'_mean']=float(t[k].mean());r[k+'_median']=float(t[k].median())
  summary.append(r)
pd.DataFrame(summary).to_csv(P/'post_reveal_group_summary.csv',index=False)
# Full-range bins fixed from unlabelled bounds, equal within each view.
# Percent denominator is every player in the displayed outcome group.
hist={};vmax=0
for v in VIEWS:
 g=s[s.view.eq(v)];bounds=M['models'][v]['bounds']
 xe=np.linspace(*bounds['PC1'],51);ye=np.linspace(*bounds['PC2'],51)
 for y in [0,1]:
  t=g[g.Y_draft.eq(y)]
  h,_,_=np.histogram2d(t.PC1,t.PC2,bins=[xe,ye])
  assert h.sum()==len(t)
  pct=100*h/len(t);vmax=max(vmax,pct.max())
  hist[(v,y)]=(pct,xe,ye,len(t))
plt.rcParams.update({'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False})
fig,axs=plt.subplots(2,3,figsize=(16,10))
for row,v in enumerate(VIEWS):
 g=s[s.view.eq(v)];b=M['models'][v]['bounds']
 ax=axs[row,0];ax.scatter(g.PC1,g.PC2,s=3,c='#496575',alpha=.13)
 ax.set_title(v+'\nAll players · labels hidden')
 for col,y in enumerate([0,1],start=1):
  pct,xe,ye,n=hist[(v,y)]
  im=axs[row,col].pcolormesh(xe,ye,np.ma.masked_where(pct.T==0,pct.T),cmap='viridis',norm=Normalize(0,vmax),shading='flat',rasterized=True)
  axs[row,col].set_title(('No recorded draft by 2025' if y==0 else 'Recorded drafted by 2025')+f'\nn={n:,} · within-group percentages')
 for ax in axs[row]:
  ax.set(xlim=b['PC1'],ylim=b['PC2'],xlabel='PC1',ylabel='PC2');ax.grid(alpha=.10)
fig.suptitle('Reveal draft status after fixing the PCA map',fontsize=21,y=.98)
fig.text(.06,.935,'Same players and fixed coordinates · no outcome used in fitting · full range retained · percentages make unequal group sizes comparable',fontsize=11)
fig.subplots_adjust(left=.06,right=.9,top=.85,bottom=.16,wspace=.23,hspace=.38)
cax=fig.add_axes([.93,.22,.014,.58]);fig.colorbar(im,cax=cax,label='Percent of outcome group in each cell')
fig.text(.06,.09,'Color scale is shared across all four percentage maps. These are distributions within outcome groups, not probabilities of being drafted.',fontsize=10)
fig.text(.06,.055,'Independent fit per season view. Each group sums to 100%. No recorded draft is not verified lifetime nonselection; PCA does not assign clusters.',fontsize=10)
fig.savefig(P/'PCA_draft_status_reveal_normalized.png',dpi=160);plt.close(fig)
# Compact full-range overlay preserves same coordinates; separate normalized maps are the main comparison.
fig,axs=plt.subplots(1,2,figsize=(13,6.5))
for ax,v in zip(axs,VIEWS):
 g=s[s.view.eq(v)];no=g[g.Y_draft.eq(0)];yes=g[g.Y_draft.eq(1)]
 ax.scatter(no.PC1,no.PC2,c='#4889bb',s=4,alpha=.14,label='No recorded draft (27,560)')
 ax.scatter(yes.PC1,yes.PC2,facecolors='none',edgecolors='#dd6b16',s=14,linewidths=.7,alpha=.65,label='Recorded drafted (795)')
 ax.set(xlim=M['models'][v]['bounds']['PC1'],ylim=M['models'][v]['bounds']['PC2'],xlabel='PC1',ylabel='PC2',title=v);ax.grid(alpha=.15)
axs[0].legend(loc='upper right',fontsize=8)
fig.suptitle('Draft outcomes overlaid on the fixed player-profile map',fontsize=18,y=.98)
fig.subplots_adjust(left=.07,right=.97,top=.86,bottom=.24,wspace=.2)
fig.text(.07,.13,'Orange rings identify recorded draftees; blue points identify players without a recorded draft by 2025. Every player is shown.',fontsize=10)
fig.text(.07,.08,'Unequal group sizes affect visual density. Use the separate percentage maps to compare distribution shapes; no classification was fitted.',fontsize=10)
fig.savefig(P/'PCA_draft_status_overlay.png',dpi=160);plt.close(fig)
for f,h in M['fit_files_sha256'].items():assert sha(P/f)==h
(P/'reveal_receipt.json').write_text(json.dumps({'date':'2026-12-11','fit_frozen_sha256':sha(P/'fit_frozen.json'),'labels_loaded_only_after_frozen_fit':True,'fit_artifacts_unchanged':True,'source_unchanged':sha(S)==M['source_sha256'],'group_sizes':summary,'density_grid':'50x50 cells over full unlabelled bounds, per view','shared_max_percent':float(vmax),'clustering_or_prediction_performed':False},indent=2)+'\n')
print(pd.DataFrame(summary)[['view','Y_draft','players','PC1_mean','PC2_mean','PC3_mean','mean_game_ppm_mean','mean_minutes_mean','mean_peer_ppm_mean']].to_string(index=False))

