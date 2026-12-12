from pathlib import Path
import os,json,hashlib
O=Path(__file__).resolve().parent;D=O/'player_centroids_v1_20261211';A=D/'LOO_construction_audit_20261211'
os.environ.setdefault('MPLCONFIGDIR',str(O/'.matplotlib_cache'))
import pandas as pd,numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
c=pd.read_csv(A/'player_membership_and_components.csv.gz');r=pd.read_csv(A/'centroid_covariance_decomposition.csv')
colors=['#4b86b4','#d55e00'];plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10})
fig,axes=plt.subplots(2,2,figsize=(15,12),sharex=True,sharey=True)
fig.suptitle('Does the negative slope depend on excluding the focal player?',fontsize=21,y=.975)
fig.text(.075,.935,'Same 28,355 player centroids per view · 795 recorded draftees · only the peer-coordinate definition changes',fontsize=11)
for row,view in enumerate(['All seasons','Final eligible season']):
 for col,(xname,label) in enumerate([('loo','Leave-one-out teammate mean'),('shared','Team-game mean including focal player')]):
  ax=axes[row,col]
  slopes=[]
  for status,color in enumerate(colors):
   t=c[c.view.eq(view)&c.Y_draft.eq(status)];f=r[r.view.eq(view)&r.Y_draft.eq(status)].iloc[0]
   if status==0:ax.scatter(t[xname],t.own,s=7,c=color,alpha=.28,linewidths=0)
   else:ax.scatter(t[xname],t.own,s=10,facecolors='none',edgecolors=color,alpha=.8,linewidths=.5)
   xx=np.array([t[xname].min(),t[xname].max()]); b=f[xname+'_slope'];a=f[xname+'_intercept'];yy=a+b*xx;slopes.append(b)
   ax.plot(xx,yy,color='white',lw=3.4,zorder=5);ax.plot(xx,yy,color=color,ls=':',lw=2.4,zorder=6)
  ax.set(xlim=(0,.7),ylim=(0,1.4),xlabel=label+' (PPM)',title=view+' | '+('Original LOO' if col==0 else 'Inclusive diagnostic'))
  ax.text(.025,.97,f'OLS slope: blue {slopes[0]:+.3f} | orange {slopes[1]:+.3f}',transform=ax.transAxes,va='top',fontsize=10,bbox=dict(facecolor='white',edgecolor='none',alpha=.9))
  ax.grid(alpha=.15);ax.set_axisbelow(True)
  if col==0:ax.set_ylabel('Mean own game PPM')
fig.legend(handles=[Line2D([0],[0],marker='o',ls=':',color=colors[0],label='No recorded draft by 2025'),
                    Line2D([0],[0],marker='o',markerfacecolor='none',ls=':',color=colors[1],label='Recorded drafted by 2025')],loc='upper center',bbox_to_anchor=(.5,.913),ncol=2,frameon=False)
fig.subplots_adjust(left=.075,right=.98,top=.85,bottom=.125,hspace=.32,wspace=.1)
for j,txt in enumerate(['Each player has equal weight. All low-minute positive games and original final-season choices remain.',
 'The inclusive mean contains the focal player’s own performance: it is a diagnostic, not an unbiased replacement peer measure.',
 'Sign reversal establishes sensitivity to construction. It does not identify a percentage of causal peer influence or statistical bias.']):
 fig.text(.075,.083-j*.023,txt,fontsize=10)
fig.savefig(A/'LOO_vs_inclusive_all_and_final.png',dpi=160);plt.close(fig)
fig,axes=plt.subplots(1,2,figsize=(14,6),sharey=True)
for ax,view in zip(axes,['All seasons','Final eligible season']):
 t=r[r.view.eq(view)].sort_values('Y_draft');pos=np.arange(2)
 ax.bar(pos-.17,t.shared_contribution_to_loo_slope,width=.32,color='#3a8b75',label='Shared-mean association / LOO variance')
 ax.bar(pos+.17,t.correction_contribution_to_loo_slope,width=.32,color='#9370b0',label='LOO adjustment association / LOO variance')
 ax.scatter(pos,t.loo_slope,color='#202830',marker='D',s=45,zorder=5,label='Sum = observed LOO slope')
 for x,(_,v) in zip(pos,t.iterrows()):
  ax.text(x-.17,v.shared_contribution_to_loo_slope+.04,f'{v.shared_contribution_to_loo_slope:+.3f}',ha='center',fontsize=10)
  ax.text(x+.17,v.correction_contribution_to_loo_slope-.09,f'{v.correction_contribution_to_loo_slope:+.3f}',ha='center',fontsize=10)
  ax.text(x-.1,v.loo_slope+.06,f'{v.loo_slope:+.3f}',ha='right',fontsize=10)
 ax.axhline(0,color='#777',lw=.8);ax.set_xticks(pos,['No recorded draft','Recorded drafted']);ax.set_title(view);ax.set_ylim(-1.5,1.15);ax.grid(axis='y',alpha=.15);ax.set_axisbelow(True)
axes[0].set_ylabel('Additive contributions to the observed LOO slope')
fig.suptitle('Exact decomposition of the player-centroid LOO slope',fontsize=20,y=.98)
fig.legend(*axes[0].get_legend_handles_labels(),loc='upper center',bbox_to_anchor=(.5,.91),ncol=1,frameon=False,fontsize=10)
fig.subplots_adjust(top=.70,bottom=.21,left=.085,right=.98,wspace=.12)
fig.text(.085,.11,'Within each group: Cov(own, LOO) = Cov(own, inclusive mean) + Cov(own, LOO adjustment).',fontsize=10)
fig.text(.085,.065,'Both terms are divided by the same LOO variance. This is an algebraic identity, not a causal attribution or a percent-bias estimate.',fontsize=10)
fig.savefig(A/'LOO_slope_exact_decomposition.png',dpi=160);plt.close(fig)
protected=json.loads((A/'preservation_manifest.json').read_text())
assert all(hashlib.sha256(Path(p).read_bytes()).hexdigest()==h for p,h in protected.items())
print('Saved diagnostic figures; prior data, figures and explorer verified unchanged.')

