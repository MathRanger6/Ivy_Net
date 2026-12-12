"""Narrow only focal own performance; keep the top-7% HERO peer bins fixed."""
from pathlib import Path
import hashlib, json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

OUT=Path(__file__).resolve().parent
parent=OUT/'paired_player_membership.csv.gz'
settings=OUT/'provenance.json'
p=pd.read_csv(parent)
meta=json.loads(settings.read_text())
assert len(p)==1596 and p.athlete_id.nunique()==1596 and p.Y_draft.sum()==246
s=p.loc[p.perf.between(2,3)].copy()
assert len(s)==s.athlete_id.nunique()==733 and s.Y_draft.sum()==135
edges=np.array(meta['hero_edges'])
bins=pd.cut(s.poolq_loo,edges,labels=False,include_lowest=True)+1
assert bins.notna().all() and np.array_equal(bins,s.hero_bin)
assert s.poolq_loo.notna().all() and s.season.between(2009,2021).all()
t=s.groupby('hero_bin').agg(n=('Y_draft','size'),drafts=('Y_draft','sum'),peer_mean=('poolq_loo','mean'),own_mean=('perf','mean')).reindex(range(1,12)).reset_index()
t[['n','drafts']]=t[['n','drafts']].fillna(0).astype(int)
t['edge_low']=edges[:-1];t['edge_high']=edges[1:]
def wilson(k,n):
    if n==0:return np.nan,np.nan
    z=1.96;p=k/n;den=1+z*z/n
    mid=(p+z*z/(2*n))/den;half=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return mid-half,mid+half
t['rate']=t.drafts/t.n.replace(0,np.nan)
t[['ci_low','ci_high']]=[wilson(k,n) for k,n in zip(t.drafts,t.n)]
assert t.n.sum()==733 and t.drafts.sum()==135
t.to_csv(OUT/'narrow_z2_3_HERO_counts.csv',index=False)
s.to_csv(OUT/'narrow_z2_3_player_membership.csv.gz',index=False)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'axes.spines.top':False,'axes.spines.right':False})
fig,ax=plt.subplots(figsize=(14,9))
fig.subplots_adjust(left=.09,right=.975,bottom=.36,top=.76)
x=t.hero_bin.to_numpy();colors=['#347da3']*4+['#c47b35']*7
bars=ax.bar(x,t.rate,width=.72,color=colors,zorder=2)
for bar,n in zip(bars,t.n):
    if 0<n<30:bar.set_hatch('///');bar.set_edgecolor('#454545');bar.set_linewidth(.6)
ax.errorbar(x,t.rate,yerr=np.vstack([t.rate-t.ci_low,t.ci_high-t.rate]),fmt='none',ecolor='#303030',elinewidth=1.2,capsize=4,zorder=3)
ymax=max(.4,float(np.ceil((t.ci_high.max()+.04)*10)/10))
for row in t.itertuples():
    if row.n:ax.text(row.hero_bin,row.ci_high+.01,f'{row.rate:.1%}',ha='center',fontsize=10,fontweight='bold')
    else:ax.text(row.hero_bin,.015,'No players',rotation=90,ha='center',fontsize=9)
ax.axhline(135/733,color='#666666',ls='--',lw=1.2)
ax.set_ylim(0,ymax);ax.set_yticks(np.arange(0,ymax+.001,.1));ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
ax.set_xticks(x);ax.set_xlim(.4,11.6);ax.grid(axis='y',alpha=.2);ax.set_axisbelow(True)
ax.set_ylabel('Observed ever-drafted proportion')
ax.set_xlabel('Leave-one-out teammate performance bin (low → high)',labelpad=12)
tab=ax.table(cellText=[[str(n) for n in t.n],[str(k) for k in t.drafts]],rowLabels=['Players','Drafted'],cellLoc='center',bbox=[0,-.32,1,.15])
tab.auto_set_font_size(False);tab.set_fontsize(10)
for cell in tab.get_celld().values():cell.set_edgecolor('#dddddd')
fig.suptitle('Narrower own-performance band: different peer environments',x=.09,ha='left',y=.96,fontsize=20)
fig.text(.09,.91,'Own PPM z = 2–3 • 733 players • 135 ever drafted (18.4%)',fontsize=14)
fig.text(.09,.87,'2009–2021 • all eligible colleges • one final eligible observed season per player',fontsize=12)
ax.set_title('Same 4 + 7 peer-bin boundaries as the top-7% HERO comparison',fontsize=12,loc='left',pad=14)
fig.text(.09,.175,'Dashed line: band draft rate. Error bars: pointwise 95% Wilson intervals, without teammate-cluster adjustment.',fontsize=10)
fig.text(.09,.14,'Orange: finer peer intervals. Hatching: fewer than 30 players. Bin numbers denote intervals, not equal score distances.',fontsize=10)
fig.text(.09,.105,'Full-roster leave-one-out means retained; historical peer winsorization at the 1st–99th percentiles is unchanged.',fontsize=10)
fig.text(.09,.07,'Eligibility: >10 recorded team games; ≥20 total player–team–season minutes. Own scores are not clipped or rescaled.',fontsize=10)
fig.text(.09,.035,'Descriptive comparison within a performance range; this is not exact matching or an estimated band-of-excellence boundary.',fontsize=10)
for ext in ['png','svg']:fig.savefig(OUT/f'narrow_z2_3_HERO.{ext}',dpi=220)
plt.close(fig)
record={'created':'2026-12-10','branch':'MBB-TOP7-01','own_band':[2,3],'inclusive':True,'players':733,'drafted':135,'peer_edges':edges.tolist(),'peer_bin_membership_unchanged':True,'source_top7_players':1596,'only_analytic_change':'Restrict own performance to 2 <= perf <= 3','source_hashes':{f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in [parent,settings]},'uncertainty':'Pointwise 95% Wilson z=1.96; no clustering adjustment','ymax':ymax,'new_shape_tests':False,'manuscript_changed':False}
(OUT/'narrow_z2_3_provenance.json').write_text(json.dumps(record,indent=2)+'\n')
print(t.to_string(index=False));print('VALIDATED: 733 unique players; 135 drafted; saved peer bins unchanged. Y maximum:',ymax)
