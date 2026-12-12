from pathlib import Path
import os,json,hashlib,math
O=Path(__file__).resolve().parent;D=O/'player_centroids_v1_20261211';A=D/'own_band_045_050_peer_rates_EW8_20261211';A.mkdir(exist_ok=True)
os.environ.setdefault('MPLCONFIGDIR',str(O/'.matplotlib_cache'))
import numpy as np,pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
S=D/'player_centroids.csv.gz';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
protected={str(p):sha(p) for p in [S,D/'player-centroids.html',*[p for p in D.rglob('*.png') if A not in p.parents]]}
c=pd.read_csv(S);b=c[c.mean_game_ppm.ge(.45)&c.mean_game_ppm.lt(.50)].copy()
edges=np.linspace(.18,.61,9)
# Left-closed bins, final bin includes its upper edge. Determined from pooled peer coverage before inspecting rates.
b['peer_bin']=np.minimum(np.searchsorted(edges,b.mean_peer_ppm,side='right')-1,7)
assert b.mean_peer_ppm.ge(edges[0]).all() and b.mean_peer_ppm.le(edges[-1]).all()
assert b.peer_bin.between(0,7).all()
b.to_csv(A/'band_player_membership.csv.gz',index=False)
def wilson(k,n):
 if not n:return (np.nan,np.nan)
 z=1.959963984540054;p=k/n;den=1+z*z/n
 center=(p+z*z/(2*n))/den
 half=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
 return (0.0 if k==0 else max(0,center-half)),(1.0 if k==n else min(1,center+half))
rows=[];totals=[]
for view,f in b.groupby('view',sort=False):
 expected=(1298,137) if view=='All seasons' else (1929,164)
 assert (len(f),int(f.Y_draft.sum()))==expected
 totals.append(dict(view=view,players=len(f),recorded_draftees=int(f.Y_draft.sum()),draft_rate=float(f.Y_draft.mean()),recent_final_2024_25=int(f.last_season.ge(2024).sum()),own_min=float(f.mean_game_ppm.min()),own_max=float(f.mean_game_ppm.max())))
 for i in range(8):
  t=f[f.peer_bin.eq(i)];n=len(t);k=int(t.Y_draft.sum());lo,hi=wilson(k,n)
  rec=dict(view=view,peer_bin=i+1,peer_left=float(edges[i]),peer_right=float(edges[i+1]),players=n,recorded_draftees=k,draft_rate=k/n if n else np.nan,ci95_low=lo,ci95_high=hi,recent_final_2024_25=int(t.last_season.ge(2024).sum()),games_min=int(t.n_games.min()) if n else None,games_median=float(t.n_games.median()) if n else None)
  for key,col in [('own_ppm','mean_game_ppm'),('minutes','mean_minutes'),('peer_ppm','mean_peer_ppm')]:
   for label,q in [('min',0),('p10',.1),('p25',.25),('median',.5),('p75',.75),('p90',.9),('max',1)]:
    rec[key+'_'+label]=float(t[col].quantile(q)) if n else np.nan
   rec[key+'_mean']=float(t[col].mean()) if n else np.nan
  rows.append(rec)
s=pd.DataFrame(rows);s.to_csv(A/'bin_rates_counts_and_comparability.csv',index=False)
pd.DataFrame(totals).to_csv(A/'cohort_totals.csv',index=False)
# Independent verification against statsmodels if installed; endpoints checked regardless.
for n in [1,6,30,750]:
 for k in [0,n//2,n]:
  lo,hi=wilson(k,n);assert 0<=lo<=k/n<=hi<=1
try:
 from statsmodels.stats.proportion import proportion_confint
 for r in rows:
  if r['players']:
   check=proportion_confint(r['recorded_draftees'],r['players'],alpha=.05,method='wilson')
   assert np.allclose(check,[r['ci95_low'],r['ci95_high']])
 wilson_check='Matched statsmodels Wilson implementation'
except ImportError: wilson_check='Formula and boundary checks; statsmodels unavailable'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
colors=['#2874a6','#b75724']
def plot_rates(detail=False):
 fig,axs=plt.subplots(1,2,figsize=(16,7),sharex=True,sharey=True)
 fig.suptitle('Recorded draft rates at similar own scoring performance',fontsize=21,y=.97)
 fig.text(.07,.915,'Own mean game PPM: 0.45–<0.50 · one observation per player · 8 common equal-width peer bins',fontsize=12)
 maxbin=4 if detail else 8
 for ax,(view,f),color in zip(axs,b.groupby('view',sort=False),colors):
  ss=s[s.view.eq(view)&s.peer_bin.le(maxbin)].copy()
  x=(ss.peer_left+ss.peer_right)/2;y=ss.draft_rate
  ax.errorbar(x,y,yerr=[y-ss.ci95_low,ss.ci95_high-y],fmt='o',ms=6,color=color,elinewidth=1.5,capsize=5)
  for xx,(_,r) in zip(x,ss.iterrows()):
   ax.text(xx,r.ci95_high+(.012 if detail else .022),f"{int(r.recorded_draftees)}/{int(r.players)}",ha='center',fontsize=10,fontweight='bold')
  ax.axhline(f.Y_draft.mean(),c=color,ls='--',alpha=.6,lw=1)
  for e in edges[:maxbin+1]:ax.axvline(e,c='#c5cbd1',ls=':',lw=.8,alpha=.7)
  ax.set_title(f'{view}\n{len(f):,} players · {int(f.Y_draft.sum())} recorded draftees · overall {f.Y_draft.mean():.1%}',fontsize=12)
  ax.set_xlim(edges[0]-.007,edges[maxbin]+.007);ax.set_ylim(0,.42 if detail else 1.0)
  ax.set_xticks(edges[:maxbin+1]);ax.set_xticklabels([f'{e:.3f}' for e in edges[:maxbin+1]],rotation=35,ha='right')
  ax.yaxis.set_major_formatter(PercentFormatter(1));ax.grid(axis='y',alpha=.17);ax.set_axisbelow(True)
  ax.set_xlabel('Player’s mean same-game LOO peer PPM')
 axs[0].set_ylabel('Share with a recorded draft by 2025')
 fig.subplots_adjust(left=.07,right=.98,top=.82,bottom=.32,wspace=.10)
 notes=['Labels = recorded draftees / players. Error bars = pointwise 95% Wilson intervals; dashed line = overall draft share within the band.',
        'Intervals use a binomial approximation and are not adjusted for shared teams or games. Sparse tails are not evidence of a stable downturn.',
        'Same own-performance band does not imply equal minutes or ability. Recent draft follow-up remains incomplete for some players.']
 if detail:
  notes.insert(0,'Detail view of bins 1–4 only (same estimates, no rebinning): 1,278/1,298 all-season and 1,890/1,929 final-season players. Full-range plot retains every bin.')
 else:
  notes.insert(0,'All eight bins and every band member are retained. Points are at bin centers, not individual peer values; no fitted curve is imposed.')
 for j,txt in enumerate(notes):fig.text(.07,.16-j*.031,txt,fontsize=9.5)
 fig.savefig(A/('draft_rates_EW8_populated_range.png' if detail else 'draft_rates_EW8_full_range.png'),dpi=160);plt.close(fig)
plot_rates(False);plot_rates(True)
# Comparability panels: retain all bins including the extremely sparse high peer bins.
fig,axs=plt.subplots(2,2,figsize=(16,10),sharex=True,sharey='row')
fig.suptitle('Are the players comparable across peer bins?',fontsize=22,y=.97)
fig.text(.07,.922,'Own-performance band 0.45–<0.50 · dots = medians; thick bars = middle 50%; thin bars = 10th–90th percentiles',fontsize=11)
for col,(view,f),color in zip(range(2),b.groupby('view',sort=False),colors):
 ss=s[s.view.eq(view)];x=(ss.peer_left+ss.peer_right)/2
 for row,key in enumerate(['own_ppm','minutes']):
  ax=axs[row,col]
  for xx,(_,r) in zip(x,ss.iterrows()):
   ax.plot([xx,xx],[r[key+'_p10'],r[key+'_p90']],c=color,lw=1)
   ax.plot([xx,xx],[r[key+'_p25'],r[key+'_p75']],c=color,lw=6,solid_capstyle='butt',alpha=.55)
   ax.scatter(xx,r[key+'_median'],c=color,s=35,zorder=3)
   ax.text(xx,.501 if key=='own_ppm' else 41.5,f'n={int(r.players)}',ha='center',va='bottom',fontsize=9)
  if row==0:ax.set_title(view,fontsize=13);ax.set_ylim(.445,.508);ax.axhline(.45,c='#888',ls=':',lw=.8);ax.axhline(.5,c='#888',ls=':',lw=.8)
  else:ax.set_ylim(0,45);ax.set_xlabel('Player’s mean same-game LOO peer PPM')
  ax.set_xticks(edges);ax.set_xticklabels([f'{e:.3f}' for e in edges],rotation=35,ha='right')
  ax.set_xlim(.173,.617);ax.grid(alpha=.15);ax.set_axisbelow(True)
axs[0,0].set_ylabel('Mean game PPM within the selected band')
axs[1,0].set_ylabel('Mean minutes per game')
fig.subplots_adjust(left=.07,right=.98,top=.86,bottom=.16,hspace=.27,wspace=.1)
fig.text(.07,.085,'These are descriptive spreads of player values, not confidence intervals. A collapsed range in a tiny bin does not establish precision.',fontsize=10)
fig.text(.07,.05,'Low-minute players remain. Upper-tail bins contain as few as one player; compare their sample sizes before interpreting differences.',fontsize=10)
fig.savefig(A/'own_PPM_and_minutes_across_EW8_bins.png',dpi=160);plt.close(fig)
assert all(sha(Path(p))==h for p,h in protected.items())
(A/'provenance.json').write_text(json.dumps(dict(date='2026-12-11',source=str(S),source_sha256=sha(S),own_band={'lower':.45,'upper_exclusive':.5},peer_bins=edges.tolist(),bin_rule='Left-closed, right-open; final bin includes upper edge. Full pooled observed support rounded outward to hundredths, then divided into 8 equal widths. Headcounts inspected before outcomes.',interval='Pointwise 95% Wilson score interval, z=1.959963984540054; no clustering/multiple-comparison correction.',interval_check=wilson_check,weights='One equally weighted player in each view; final vs all band membership differs.',detail='Bins 1–4 only with same estimates; no observations removed from full analysis.',totals=totals,protected_sha256=protected,manuscript_changed=False,interactive_explorer_changed=False),indent=2)+'\n')
print(s[['view','peer_bin','players','recorded_draftees','draft_rate','ci95_low','ci95_high','own_ppm_mean','own_ppm_median','minutes_mean','minutes_median','recent_final_2024_25','games_median']].to_string(index=False))
print('PASS band totals, bin accounting, Wilson bounds, preserved prior plots/data/explorer.')

