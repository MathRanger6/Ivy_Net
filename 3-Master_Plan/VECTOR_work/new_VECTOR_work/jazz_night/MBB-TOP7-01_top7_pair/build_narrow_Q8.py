"""Add a Q8 sensitivity display without altering the saved fixed-bin result."""
from pathlib import Path
import json,hashlib
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
OUT=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
protected=[OUT/f'narrow_z2_3_{name}' for name in ['HERO.png','HERO.svg','HERO_counts.csv','player_membership.csv.gz','provenance.json']]
before={p.name:sha(p) for p in protected}
s=pd.read_csv(OUT/'narrow_z2_3_player_membership.csv.gz')
old=pd.read_csv(OUT/'narrow_z2_3_HERO_counts.csv')
assert len(s)==s.athlete_id.nunique()==733 and s.Y_draft.sum()==135
assert s.perf.between(2,3).all() and s.poolq_loo.notna().all()
s['peer_Q8'],edges=pd.qcut(s.poolq_loo,8,labels=False,retbins=True)
s['peer_Q8']+=1
t=s.groupby('peer_Q8').agg(n=('Y_draft','size'),drafts=('Y_draft','sum'),peer_mean=('poolq_loo','mean'),peer_min=('poolq_loo','min'),peer_max=('poolq_loo','max'),own_mean=('perf','mean')).reset_index()
t['edge_low']=edges[:-1];t['edge_high']=edges[1:]
def wilson(k,n):
    z=1.96;p=k/n;den=1+z*z/n
    m=(p+z*z/(2*n))/den;h=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return m-h,m+h
t['rate']=t.drafts/t.n
t[['ci_low','ci_high']]=[wilson(k,n) for k,n in zip(t.drafts,t.n)]
assert len(t)==8 and t.n.sum()==733 and t.drafts.sum()==135
# qcut uses score boundaries; equal peer values are never split across bins.
assert s.groupby('poolq_loo').peer_Q8.nunique().max()==1
assert t.n.min()==91 and t.n.max()==92
cross=pd.crosstab(s.hero_bin,s.peer_Q8)
cross.to_csv(OUT/'narrow_z2_3_fixed_to_Q8_counts.csv')
t.to_csv(OUT/'narrow_z2_3_Q8_counts.csv',index=False)
s.to_csv(OUT/'narrow_z2_3_Q8_membership.csv.gz',index=False)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False})
def plot(ax,df,title,subtitle,quantile=False):
    x=np.arange(1,len(df)+1)
    colors=['#347da3']*len(df) if quantile else ['#347da3']*4+['#c47b35']*7
    bars=ax.bar(x,df.rate,width=.72,color=colors,zorder=2)
    for bar,n in zip(bars,df.n):
        if n<30:bar.set_hatch('///');bar.set_edgecolor('#454545');bar.set_linewidth(.6)
    ax.errorbar(x,df.rate,yerr=np.vstack([df.rate-df.ci_low,df.ci_high-df.rate]),fmt='none',ecolor='#303030',elinewidth=1.2,capsize=3,zorder=3)
    for i,row in zip(x,df.itertuples()):ax.text(i,row.ci_high+.012,f'{row.rate:.1%}',ha='center',fontsize=9,fontweight='bold')
    ax.axhline(135/733,color='#666666',ls='--',lw=1.1)
    ax.set_ylim(0,.5);ax.set_yticks(np.arange(0,.501,.1));ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
    ax.set_xticks(x);ax.set_xlim(.4,len(df)+.6);ax.grid(axis='y',alpha=.2);ax.set_axisbelow(True)
    ax.set_ylabel('Observed ever-drafted proportion')
    ax.set_xlabel('Leave-one-out teammate performance bin (low → high)',labelpad=12)
    ax.set_title(title,loc='left',fontsize=16,pad=31)
    ax.text(0,1.035,subtitle,transform=ax.transAxes,fontsize=10)
    tab=ax.table(cellText=[[str(n) for n in df.n],[str(k) for k in df.drafts]],rowLabels=['Players','Drafted'],cellLoc='center',bbox=[0,-.32,1,.15])
    tab.auto_set_font_size(False);tab.set_fontsize(9)
    for cell in tab.get_celld().values():cell.set_edgecolor('#dddddd')
    note='Score widths vary; tied peer values stay together.' if quantile else 'Orange: finer upper intervals. Hatching: fewer than 30 players.'
    ax.text(0,-.41,note,transform=ax.transAxes,fontsize=9,color='#555555')
def foot(fig,x):
    fig.text(x,.115,'Dashed line: 18.4% overall. Error bars: pointwise 95% Wilson intervals, without teammate-cluster adjustment.',fontsize=10)
    fig.text(x,.08,'Full-roster LOO scores and historical 1st–99th percentile peer winsorization unchanged; own PPM scores are not clipped.',fontsize=10)
    fig.text(x,.045,'Eligibility: >10 recorded team games; ≥20 total player–team–season minutes. Only peer binning changes; descriptive comparison.',fontsize=10)
fig,axes=plt.subplots(1,2,figsize=(18,9))
fig.subplots_adjust(left=.065,right=.98,bottom=.38,top=.76,wspace=.24)
fig.suptitle('Same 733 players: how peer binning changes the picture',x=.065,ha='left',y=.96,fontsize=21)
fig.text(.065,.91,'Own PPM z = 2–3 • 135 ever drafted (18.4%) • 2009–2021 • all eligible colleges • final eligible observed season',fontsize=12)
plot(axes[0],old,'Existing fixed peer intervals','Original 4 + 7 boundaries; counts and rates unchanged')
plot(axes[1],t,'Eight peer quantile bins','91–92 players per bin; boundaries computed within the same band',True)
foot(fig,.065)
for ext in ['png','svg']:fig.savefig(OUT/f'narrow_z2_3_fixed_vs_Q8.{ext}',dpi=220)
plt.close(fig)
fig,ax=plt.subplots(figsize=(14,9));fig.subplots_adjust(left=.09,right=.975,bottom=.38,top=.76)
fig.suptitle('Narrower own-performance band: eight peer quantile bins',x=.09,ha='left',y=.96,fontsize=20)
fig.text(.09,.91,'Own PPM z = 2–3 • 733 players • 135 ever drafted • 2009–2021 • final eligible observed season',fontsize=12)
plot(ax,t,'Leave-one-out peer environments','91–92 players per bin; all eligible colleges',True);foot(fig,.09)
for ext in ['png','svg']:fig.savefig(OUT/f'narrow_z2_3_Q8.{ext}',dpi=220)
plt.close(fig)
assert all(sha(p)==before[p.name] for p in protected)
record={'date':'2026-12-10','only_analytic_change':'Peer binning: previous fixed 4+7 intervals versus 8 within-band quantile intervals','players':733,'drafted':135,'q8_edges':edges.tolist(),'binning':'pandas.qcut on saved poolq_loo; right-closed intervals, lowest endpoint included; ties not split','n_per_bin':t.n.tolist(),'drafts_per_bin':t.drafts.tolist(),'uncertainty':'Pointwise Wilson 95%, z=1.96, no clustering adjustment','y_limits':[0,.5],'original_files_unchanged_sha256':before,'original_preservation_verified':True,'manuscript_changed':False,'shape_test_performed':False}
(OUT/'narrow_z2_3_Q8_provenance.json').write_text(json.dumps(record,indent=2)+'\n')
print(t.to_string(index=False));print('Last Q8 bin composition by original bin:');print(s[s.peer_Q8.eq(8)].groupby('hero_bin').Y_draft.agg(['size','sum']).to_string())
print('PASS: original files unchanged; same 733 identities and outcomes; 8 bins of 91–92; ties preserved.')
