from pathlib import Path
import os,json,hashlib
P=Path(__file__).resolve().parent;A=P/'high_rate_low_minutes_peers_20261211';A.mkdir(exist_ok=True)
os.environ.setdefault('MPLCONFIGDIR',str(P/'.mplcache'))
import numpy as np,pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
S=P/'PC3_followup_20261211/PC3_player_membership.csv.gz'
protected={str(p):sha(p) for p in [S,P/'fit_frozen.json',*P.glob('*.png'),*(P/'PC3_followup_20261211').glob('*.png')]}
s=pd.read_csv(S);g=s[s.view.eq('Final eligible season')].copy()
assert len(g)==28355 and g.athlete_id.is_unique
target=g.mean_game_ppm.ge(.45)&g.mean_minutes.lt(10)
assert target.sum()==436 and g.loc[target,'Y_draft'].sum()==0
groups={
'High scoring, <10 minutes (target)':g[target],
'High scoring, ≥10 minutes':g[g.mean_game_ppm.ge(.45)&g.mean_minutes.ge(10)],
'Lower scoring, <10 minutes':g[g.mean_game_ppm.lt(.45)&g.mean_minutes.lt(10)],
'All final-season players':g}
quartiles=g.mean_peer_ppm.quantile([.5,.75,.9]).to_dict()
summary=[];ecdf=[]
for name,t in groups.items():
 row={'group':name,'players':len(t),'recorded_draftees':int(t.Y_draft.sum()),'recent_last_season_2024_25':int(t.last_season.ge(2024).sum())}
 for col in ['mean_peer_ppm','mean_game_ppm','mean_minutes','n_games']:
  row[col+'_mean']=float(t[col].mean())
  for lab,q in [('p10',.1),('p25',.25),('median',.5),('p75',.75),('p90',.9)]:
   row[col+'_'+lab]=float(t[col].quantile(q))
 for q,cut in quartiles.items():
  row[f'peer_above_population_p{int(q*100)}_count']=int(t.mean_peer_ppm.gt(cut).sum())
  row[f'peer_above_population_p{int(q*100)}_share']=float(t.mean_peer_ppm.gt(cut).mean())
 summary.append(row)
 vals=np.sort(t.mean_peer_ppm.to_numpy())
 for i,val in enumerate(vals):ecdf.append({'group':name,'peer_ppm':val,'cumulative_share':(i+1)/len(vals)})
pd.DataFrame(summary).to_csv(A/'comparison_group_summaries.csv',index=False)
pd.DataFrame(ecdf).to_csv(A/'peer_ECDF.csv.gz',index=False)
edges=[.45,.5,.55,.6,.7,np.inf];labs=['0.45–<0.50','0.50–<0.55','0.55–<0.60','0.60–<0.70','≥0.70']
h=g[g.mean_game_ppm.ge(.45)].copy();h['own_band']=pd.cut(h.mean_game_ppm,edges,right=False,labels=labs);h['low_minutes']=h.mean_minutes.lt(10)
bands=[]
for band in labs:
 for low in [True,False]:
  t=h[h.own_band.eq(band)&h.low_minutes.eq(low)]
  bands.append({'own_band':band,'low_minutes':low,'players':len(t),'recorded_draftees':int(t.Y_draft.sum()),'peer_median':float(t.mean_peer_ppm.median()),'peer_p25':float(t.mean_peer_ppm.quantile(.25)),'peer_p75':float(t.mean_peer_ppm.quantile(.75)),'own_median':float(t.mean_game_ppm.median()),'minutes_median':float(t.mean_minutes.median()),'games_median':float(t.n_games.median())})
b=pd.DataFrame(bands);b.to_csv(A/'within_own_PPM_band_comparison.csv',index=False)
g['target_high_rate_low_minutes']=target
g['comparison_high_rate_higher_minutes']=g.mean_game_ppm.ge(.45)&g.mean_minutes.ge(10)
g.to_csv(A/'final_season_membership.csv.gz',index=False)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
colors=['#843c9e','#17887c','#d58a23','#6d7780']
fig,axs=plt.subplots(1,2,figsize=(16,7))
for (name,t),color in zip(groups.items(),colors):
 vals=np.sort(t.mean_peer_ppm.to_numpy());pct=100*np.arange(1,len(vals)+1)/len(vals)
 axs[0].step(vals,pct,where='post',color=color,lw=2 if name!='All final-season players' else 1.2,ls='--' if name=='All final-season players' else '-',label=f'{name} · n={len(t):,}')
axs[0].set(xlabel='Average same-game LOO teammate PPM',ylabel='Percentage of group at or below this peer PPM',title='Peer-environment distributions',xlim=(.09,.69),ylim=(0,100))
axs[0].yaxis.set_major_formatter(PercentFormatter(100));axs[0].legend(fontsize=8,loc='lower right');axs[0].grid(alpha=.15)
for low,color,offset,label in [(True,colors[0],-.12,'High scoring, <10 minutes'),(False,colors[1],.12,'High scoring, ≥10 minutes')]:
 t=b[b.low_minutes.eq(low)]
 x=np.arange(5)+offset;y=t.peer_median.to_numpy()
 axs[1].errorbar(x,y,yerr=[y-t.peer_p25.to_numpy(),t.peer_p75.to_numpy()-y],fmt='o',capsize=5,ms=6,color=color,label=label)
 for xx,(_,r) in zip(x,t.iterrows()):
  axs[1].text(xx,r.peer_p75+.004,f'n={int(r.players)}',ha='center',fontsize=8,color=color)
axs[1].set(xticks=np.arange(5),xticklabels=labs,xlabel='Own mean game PPM band',ylabel='Average same-game LOO teammate PPM',title='Compare within narrower own-scoring bands',ylim=(.24,.445))
axs[1].tick_params(axis='x',rotation=15);axs[1].legend(fontsize=9,loc='lower left');axs[1].grid(alpha=.15)
fig.suptitle('Do the 436 high-scoring, low-minute players face stronger peer production?',fontsize=20,y=.98)
fig.text(.065,.925,'Final eligible season · target: own mean game PPM ≥0.45 and mean minutes <10 · one equally weighted observation per player',fontsize=11)
fig.subplots_adjust(left=.065,right=.98,top=.84,bottom=.24,wspace=.22)
fig.text(.065,.14,'Left: curves farther right indicate higher observed peer PPM. The all-player reference includes the target group.',fontsize=10)
fig.text(.065,.10,'Right: dots = medians; bars = middle 50% of players, not confidence intervals. Scoring-band widths differ and are shown explicitly.',fontsize=10)
fig.text(.065,.06,'Realized same-game teammate scoring is not pregame talent or a causal measure of crowding. All low-minute players remain.',fontsize=10)
fig.savefig(A/'peer_environments_distribution_and_scoring_bands.png',dpi=160);plt.close(fig)
assert all(sha(Path(p))==v for p,v in protected.items())
(A/'provenance.json').write_text(json.dumps({'date':'2026-12-11','source':str(S),'source_sha256':sha(S),'view':'Final eligible season','target':'mean_game_ppm >= 0.45 and mean_minutes < 10','n_target':436,'comparison_groups':list(groups),'own_band_edges':['0.45','0.50','0.55','0.60','0.70','infinity'],'population_peer_percentiles':quartiles,'weighting':'Equal player weight; centroids average eligible positive-minute games equally.','group_selection':'Descriptive thresholds; not based on outcomes or fitted to maximize peer differences. Narrow bands are supplementary, not exact matching.','uncertainty':'No inferential tests or confidence intervals; plotted bars are interquartile ranges. Shared team/game dependence not adjusted.','PCA_refit':False,'new_exclusions':False,'protected_sha256':protected},indent=2)+'\n')
print(pd.DataFrame(summary)[['group','players','mean_peer_ppm_median','mean_game_ppm_median','mean_minutes_median','n_games_median','peer_above_population_p75_share','peer_above_population_p90_share']].to_string(index=False))
print(b.to_string(index=False))

