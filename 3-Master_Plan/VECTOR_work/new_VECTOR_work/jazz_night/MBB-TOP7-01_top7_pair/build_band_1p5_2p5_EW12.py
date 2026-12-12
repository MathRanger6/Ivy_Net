"""Examine own PPM 1.5–2.5 SD, 2009–2021, in 12 equal-width peer bins."""
from pathlib import Path
import hashlib,json,os
OUT=Path(__file__).resolve().parent
os.environ.setdefault('MPLCONFIGDIR',str(OUT/'.matplotlib_cache'))
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
W=OUT.parent.parent
SOURCE=W/'jazz_night/04_canonical_naive/canonical_player_membership.csv.gz'
CACHE=W/'manuscript_figures/section_4_5/roster_pressure_comparison/cache/last.pkl'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
protected={p.name:sha(p) for p in OUT.iterdir() if p.suffix in ['.png','.svg','.csv','.gz','.json'] and not p.name.startswith('band_1p5_2p5_2009_2021_EW12')}
c=pd.read_csv(SOURCE);a=pd.read_pickle(CACHE)
manifest=json.loads((CACHE.parent/'source_manifest.json').read_text())
assert sha(CACHE)==manifest['cache_sha256']['last']
assert len(c)==c.athlete_id.nunique()==len(a)==a.athlete_id.nunique()==22795
assert c.Y_draft.sum()==615
keys=['athlete_id','team_id','season']
check=c.merge(a,on=keys,validate='one_to_one',suffixes=('_c','_a'))
assert len(check)==22795
for col in ['perf','ppm','minutes','Y_draft']:
    assert np.allclose(check[col+'_c'],check[col+'_a'],rtol=0,atol=1e-12)
edges=np.array(json.loads((OUT/'narrow_z2_3_Q16_EW16_provenance.json').read_text())['edges']['EW16'])
edges=np.linspace(edges[0],edges[-1],13)
assert not a.perf.isin([1.5,2.5]).any()
tables={};members=[]
def wilson(k,n):
    if n==0:return np.nan,np.nan
    z=1.96;p=k/n;den=1+z*z/n
    mid=(p+z*z/(2*n))/den;half=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return mid-half,mid+half
for name,lo,hi,N,K in [('1.5–2.5 SD',1.5,2.5,1752,223)]:
    s=a.loc[a.perf.ge(lo)&a.perf.lt(hi)].copy()
    assert len(s)==s.athlete_id.nunique()==N and s.Y_draft.sum()==K
    assert s.poolq_loo.notna().all()
    s['peer_bin']=pd.cut(s.poolq_loo,edges,labels=False,include_lowest=True)+1
    assert s.peer_bin.notna().all()
    s['own_band']=name
    t=s.groupby('peer_bin').agg(n=('Y_draft','size'),drafts=('Y_draft','sum'),peer_mean=('poolq_loo','mean'),own_mean=('perf','mean'),own_min=('perf','min'),own_max=('perf','max'),own_median=('perf','median')).reindex(range(1,13)).reset_index().rename(columns={'peer_bin':'bin'})
    t[['n','drafts']]=t[['n','drafts']].fillna(0).astype(int)
    t['own_band']=name;t['edge_low']=edges[:-1];t['edge_high']=edges[1:]
    t['rate']=t.drafts/t.n.replace(0,np.nan)
    t[['ci_low','ci_high']]=[wilson(k,n) for k,n in zip(t.drafts,t.n)]
    assert t.n.sum()==N and t.drafts.sum()==K
    tables[name]=t
    members.append(s[keys+['minutes','ppm','perf','Y_draft','poolq_loo','own_band','peer_bin']])
    print(name);print(t[['bin','n','drafts','rate','ci_low','ci_high','own_mean']].to_string(index=False))
saved=pd.read_csv(OUT/'bands_1_2_vs_2_3_EW16_membership.csv.gz')
saved=saved.loc[saved.perf.ge(1.5)&saved.perf.lt(2.5)].copy()
new=pd.concat(members,ignore_index=True)
chk=new.merge(saved,on=keys,validate='one_to_one',suffixes=('_new','_old'))
assert len(chk)==len(new)==len(saved)==1752
for col in ['minutes','ppm','perf','Y_draft','poolq_loo']:
    assert np.allclose(chk[col+'_new'],chk[col+'_old'],rtol=0,atol=1e-12)
assert chk.own_band_new.eq("1.5–2.5 SD").all()
pd.concat(tables.values(),ignore_index=True).to_csv(OUT/'band_1p5_2p5_2009_2021_EW12_counts.csv',index=False)
pd.concat(members,ignore_index=True).to_csv(OUT/'band_1p5_2p5_2009_2021_EW12_membership.csv.gz',index=False)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig,ax=plt.subplots(figsize=(12,9))
axes=[ax]
fig.subplots_adjust(left=.10,right=.97,bottom=.36,top=.76,wspace=.23)
fig.suptitle('Own PPM 1.5–2.5 SD across peer environments',x=.10,ha='left',y=.96,fontsize=20)
fig.text(.10,.91,'2009–2021 • 12 equal-width peer intervals • 1,752 players; 223 drafted (12.7%)',fontsize=12)
for ax,(name,t),color in zip(axes,tables.items(),['#347da3']):
    x=np.arange(1,13);bars=ax.bar(x,t.rate,width=.72,color=color,zorder=2)
    for bar,n in zip(bars,t.n):
        if 0<n<30:bar.set_hatch('///');bar.set_edgecolor('#454545');bar.set_linewidth(.5)
    ax.errorbar(x,t.rate,yerr=np.vstack([t.rate-t.ci_low,t.ci_high-t.rate]),fmt='none',ecolor='#333333',elinewidth=1,capsize=2,zorder=3)
    for i,row in zip(x,t.itertuples()):
        if row.n:ax.text(i,row.ci_high+.012,f'{row.rate*100:.1f}',ha='center',fontsize=8)
        else:ax.text(i,.02,'Empty',ha='center',rotation=90,fontsize=8)
    ax.axhline(t.drafts.sum()/t.n.sum(),color='#666666',ls='--',lw=1)
    ax.set_ylim(0,.5);ax.set_yticks(np.arange(0,.501,.1));ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
    ax.set_xlim(.4,12.6);ax.set_xticks(x);ax.grid(axis='y',alpha=.2);ax.set_axisbelow(True)
    ax.set_ylabel('Observed ever-drafted proportion')
    ax.set_xlabel('Same LOO teammate performance intervals (low → high)',labelpad=8)
    ax.set_title(f'Own PPM: {name}',loc='left',fontsize=16,pad=30)
    ax.text(0,1.035,f'{t.n.sum():,} players; {t.drafts.sum()} drafted ({t.drafts.sum()/t.n.sum():.1%})',transform=ax.transAxes,fontsize=11)
    tab=ax.table(cellText=[[str(n) for n in t.n],[str(k) for k in t.drafts]],rowLabels=['Players','Drafted'],cellLoc='center',bbox=[0,-.32,1,.15])
    tab.auto_set_font_size(False);tab.set_fontsize(8)
    for cell in tab.get_celld().values():cell.set_edgecolor('#dddddd')
fig.text(.10,.085,'Labels: draft rates (%). Dashed line: band rate (12.7%). Hatching: fewer than 30 players.',fontsize=9)
fig.text(.10,.061,'Whiskers: pointwise 95% Wilson, no clustering adjustment. Peer range: −0.6140 to 0.6447; width 0.1048912.',fontsize=9)
fig.text(.10,.037,'Saved full-roster LOO scores and historical peer winsorization retained. Own scores are not clipped.',fontsize=9)
fig.text(.10,.013,'All eligible colleges; final eligible season; >10 team games; ≥20 total player–team–season minutes.',fontsize=9)
for ext in ['png','svg']:fig.savefig(OUT/f'band_1p5_2p5_2009_2021_EW12.{ext}',dpi=200)
plt.close(fig)
assert all(sha(OUT/n)==h for n,h in protected.items())
meta={'date':'2026-12-10','source_sha256':{str(SOURCE):sha(SOURCE),str(CACHE):sha(CACHE)},'peer_edges':edges.tolist(),'peer_interval_convention':'Right closed, lowest endpoint included','own_intervals':'1.5 <= perf < 2.5; no scores exactly 1.5 or 2.5','counts':{'1.5–2.5 SD':{'players':1752,'drafted':223}},'outside_peer_range':0,'missing_peer_scores':0,'peer_rosters_recomputed':False,'subset_scores_and_outcomes_match_saved_membership':True,'pre_result_prediction':'Generally rising with smaller/less abrupt upper-tail decline than 2–3 SD, or a roughly flat upper end; conjecture, not a fitted prediction','only_change':'Own band 1.5–2.5 SD and EW12 requested; 2009–2021 and peer endpoints retained','prior_files_unchanged':True,'protected_sha256':protected,'new_band_locked':False,'model_fit_or_shape_test':False,'manuscript_changed':False,'ymax':.5}
(OUT/'band_1p5_2p5_2009_2021_EW12_provenance.json').write_text(json.dumps(meta,indent=2)+'\n')
print('PASS: common bins cover both groups; retained scores/outcomes verified against earlier membership; all earlier files unchanged.')
