from pathlib import Path
import os,json,hashlib,math
P=Path(__file__).resolve().parent
A=P/'PC3_followup_20261211';A.mkdir(exist_ok=True)
os.environ.setdefault('MPLCONFIGDIR',str(P/'.mplcache'))
import numpy as np,pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from matplotlib.patches import Rectangle
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
M=json.loads((P/'fit_frozen.json').read_text())
protected={str(f):sha(f) for f in [P/'fit_frozen.json',P/'player_scores_with_labels_revealed.csv.gz',Path(M['source']),*P.glob('*.png')]}
s=pd.read_csv(P/'player_scores_with_labels_revealed.csv.gz')
VIEWS=['Final eligible season','All seasons'];cols=['mean_game_ppm','mean_minutes','mean_peer_ppm']
summ=[];cuts={};members=[];cross=[]
for v in VIEWS:
 g=s[s.view.eq(v)].copy();model=M['models'][v]
 assert len(g)==28355 and g.athlete_id.is_unique
 z=(g[cols].to_numpy()-np.array(model['means']))/np.array(model['scales'])
 expected=(z-np.array(model['pca_center']))@np.array(model['components']).T
 assert np.allclose(expected,g[['PC1','PC2','PC3']],atol=1e-10)
 cutoff=float(g.PC3.quantile(.1));cuts[v]=cutoff
 g['lowest_PC3_tenth']=g.PC3.le(cutoff)
 g['high_rate_low_minutes']=g.mean_game_ppm.ge(.45)&g.mean_minutes.lt(10)
 members.append(g)
 for bucket,mask in [('All players',np.ones(len(g),dtype=bool)),('Lowest PC3 tenth',g.lowest_PC3_tenth),('High rate and low minutes',g.high_rate_low_minutes)]:
  t=g[mask]
  for y in [0,1]:
   u=t[t.Y_draft.eq(y)]
   r={'view':v,'subset':bucket,'Y_draft':y,'players':len(u),'last_season_2024_25':int(u.last_season.ge(2024).sum())}
   for c in ['PC3',*cols,'n_games']:
    for label,q in [('p10',.1),('median',.5),('p90',.9)]:r[c+'_'+label]=float(u[c].quantile(q)) if len(u) else None
   summ.append(r)
 for low in [False,True]:
  for high in [False,True]:
   t=g[g.lowest_PC3_tenth.eq(low)&g.high_rate_low_minutes.eq(high)]
   cross.append({'view':v,'lowest_PC3_tenth':low,'high_rate_low_minutes':high,'players':len(t),'recorded_draftees':int(t.Y_draft.sum())})
s=pd.concat(members,ignore_index=True)
s.to_csv(A/'PC3_player_membership.csv.gz',index=False)
pd.DataFrame(summ).to_csv(A/'PC3_profile_summaries.csv',index=False)
pd.DataFrame(cross).to_csv(A/'PC3_tail_vs_explicit_profile.csv',index=False)
colors={0:'#337cab',1:'#d56a16'}
names={0:'No recorded draft by 2025',1:'Recorded drafted by 2025'}
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
# Equal bin widths and percentages within each outcome group.
edges=np.arange(np.floor(s.PC3.min()*5)/5,np.ceil(s.PC3.max()*5)/5+.10001,.2)
fig,axs=plt.subplots(1,2,figsize=(14,6))
for ax,v in zip(axs,VIEWS):
 g=s[s.view.eq(v)]
 for y in [0,1]:
  t=g[g.Y_draft.eq(y)];h,_=np.histogram(t.PC3,bins=edges)
  assert sum(h)==len(t)
  ax.stairs(100*h/len(t),edges,color=colors[y],linewidth=2,label=f'{names[y]} (n={len(t):,})')
 ax.axvline(cuts[v],c='#555',ls='--',lw=1.2,label='Lowest-tenth cutoff (all players)')
 ax.set(title=v,xlabel='PC3: scoring rate–minutes contrast',ylabel='Percent of draft-status group per 0.2-wide bin',xlim=(edges[0],edges[-1]))
 ax.yaxis.set_major_formatter(PercentFormatter(100));ax.grid(alpha=.15);ax.legend(fontsize=8)
fig.suptitle('PC3 overlaps strongly between the two draft groups',fontsize=20,y=.98)
fig.subplots_adjust(left=.07,right=.98,top=.84,bottom=.25,wspace=.2)
fig.text(.07,.13,'Lower PC3 generally combines higher own scoring rate with fewer minutes, with a smaller peer contribution. It is not a low-minutes label.',fontsize=10)
fig.text(.07,.08,'Each outcome-group distribution sums to 100%. Fits and orientations are unchanged; these are distributions, not draft probabilities.',fontsize=10)
fig.savefig(A/'PC3_distributions_by_draft_status.png',dpi=160);plt.close(fig)
# Raw coordinates make the meaning of the PC3 tail inspectable; groups are separated.
fig,axs=plt.subplots(2,2,figsize=(14,11),sharex=True,sharey=True)
for row,v in enumerate(VIEWS):
 g=s[s.view.eq(v)]
 for col,y in enumerate([0,1]):
  ax=axs[row,col];t=g[g.Y_draft.eq(y)];tail=t[t.lowest_PC3_tenth]
  ax.scatter(t.mean_minutes,t.mean_game_ppm,s=5,c='#aab0b5',alpha=.25,rasterized=True,label='All players in this outcome group')
  ax.scatter(tail.mean_minutes,tail.mean_game_ppm,s=12,c=colors[y],alpha=.6,rasterized=True,label='Lowest tenth of PC3')
  ax.add_patch(Rectangle((0,.45),10,.95,facecolor='#d5e9ca',edgecolor='#4f7b39',ls='--',lw=1.1,alpha=.24,zorder=0))
  ax.axvline(10,c='#4f7b39',ls=':',lw=1);ax.axhline(.45,c='#4f7b39',ls=':',lw=1)
  ax.set_title(f'{v} · {names[y]}\n{len(t):,} players; {len(tail):,} in lowest PC3 tenth')
  ax.set(xlim=(0,42),ylim=(0,1.4),xlabel='Average minutes per eligible game',ylabel='Average game points per minute (PPM)')
  ax.grid(alpha=.12)
  ax.text(.03,.97,f'Green region: {int(t.high_rate_low_minutes.sum())} players',transform=ax.transAxes,va='top',fontsize=10,color='#365826')
axs[0,0].legend(loc='upper right',fontsize=8)
fig.suptitle('Who actually occupies the low end of PC3?',fontsize=21,y=.98)
fig.text(.07,.935,'Colored points = lowest tenth of PC3, defined using all 28,355 players in each view; gray = full outcome group',fontsize=11)
fig.subplots_adjust(left=.07,right=.98,top=.87,bottom=.15,wspace=.14,hspace=.29)
fig.text(.07,.08,'Green region is an explicit descriptive check: average game PPM ≥0.45 and average minutes <10. It is not a talent threshold or exclusion rule.',fontsize=10)
fig.text(.07,.045,'Every player remains. No recorded draft by 2025 does not establish lifetime nonselection; the PCA fit was not changed.',fontsize=10)
fig.savefig(A/'PC3_tail_in_original_performance_minutes.png',dpi=160);plt.close(fig)
assert all(sha(Path(p))==h for p,h in protected.items())
(A/'provenance.json').write_text(json.dumps({'date':'2026-12-11','question':'Inspect PC3 for high-performing low-minute players; show both draft groups without refitting.','PC3_cutoffs':cuts,'tail_rule':'Bottom tenth separately in each view, based on all players irrespective of outcome. Ties included.','explicit_profile':{'mean_game_ppm_min_inclusive':.45,'mean_minutes_max_exclusive':10,'purpose':'Exploratory descriptive check, not exclusion or validated talent threshold'},'standardization_and_PCA_unchanged':True,'protected_sha256':protected,'new_filters':False,'outcomes':'Recorded drafted through 2025; no recorded draft is not confirmed lifetime nonselection.','stage':'Descriptive follow-up after outcome reveal; not a new blind fit'},indent=2)+'\n')
print(pd.DataFrame(summ).query("subset == 'Lowest PC3 tenth'")[['view','Y_draft','players','mean_game_ppm_median','mean_minutes_median','mean_peer_ppm_median','n_games_median']].to_string(index=False))
print('PASS score reconstruction, IDs, histogram counts and preservation checks.')

