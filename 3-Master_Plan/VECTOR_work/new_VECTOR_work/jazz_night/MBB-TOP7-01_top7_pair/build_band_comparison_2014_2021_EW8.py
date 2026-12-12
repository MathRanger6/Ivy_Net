"""Compare two own-PPM bands for 2014–2021, retaining the saved eight-bin boundaries."""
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
protected={p.name:sha(p) for p in OUT.iterdir() if p.suffix in ['.png','.svg','.csv','.gz','.json'] and not p.name.startswith('bands_1_2_vs_2_3_2014_2021_EW8')}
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
edges=np.linspace(edges[0],edges[-1],9)
assert not a.perf.isin([2,3]).any()

full_later=a.loc[a.season.between(2014,2021)].copy()
assert len(full_later)==15372 and full_later.Y_draft.sum()==380
# Truncating only the earlier years preserves final rows for all retained players.
allps=pd.read_pickle(CACHE.parent/'all.pkl')
assert sha(CACHE.parent/'all.pkl')==manifest['cache_sha256']['all']
later=allps.loc[allps.season.between(2014,2021)].copy()
last_season=later.groupby('athlete_id').season.transform('max')
candidates=later.loc[later.season.eq(last_season)].copy()
joined=full_later.merge(candidates,on=keys,validate='one_to_one',suffixes=('_last','_all'))
assert len(joined)==len(full_later)==later.athlete_id.nunique()
maxminutes=candidates.groupby('athlete_id').minutes.max()
assert (full_later.set_index('athlete_id').minutes==maxminutes.reindex(full_later.athlete_id).to_numpy()).all()
for col in ['perf','poolq_loo','Y_draft']:
    assert np.allclose(joined[col+'_last'],joined[col+'_all'],rtol=0,atol=1e-12)
annual=later.groupby('season').perf.agg(['mean','std'])
assert np.allclose(annual['mean'],0,atol=1e-12) and np.allclose(annual['std'],1,atol=1e-12)
a=full_later

tables={};members=[]
def wilson(k,n):
    if n==0:return np.nan,np.nan
    z=1.96;p=k/n;den=1+z*z/n
    mid=(p+z*z/(2*n))/den;half=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return mid-half,mid+half
for name,lo,hi,N,K in [('1–2 SD',1,2,2223,176),('2–3 SD',2,3,474,74)]:
    s=a.loc[a.perf.ge(lo)&a.perf.lt(hi)].copy()
    assert len(s)==s.athlete_id.nunique()==N and s.Y_draft.sum()==K
    assert s.poolq_loo.notna().all()
    s['peer_bin']=pd.cut(s.poolq_loo,edges,labels=False,include_lowest=True)+1
    assert s.peer_bin.notna().all()
    s['own_band']=name
    t=s.groupby('peer_bin').agg(n=('Y_draft','size'),drafts=('Y_draft','sum'),peer_mean=('poolq_loo','mean'),own_mean=('perf','mean'),own_min=('perf','min'),own_max=('perf','max'),own_median=('perf','median')).reindex(range(1,9)).reset_index().rename(columns={'peer_bin':'bin'})
    t[['n','drafts']]=t[['n','drafts']].fillna(0).astype(int)
    t['own_band']=name;t['edge_low']=edges[:-1];t['edge_high']=edges[1:]
    t['rate']=t.drafts/t.n.replace(0,np.nan)
    t[['ci_low','ci_high']]=[wilson(k,n) for k,n in zip(t.drafts,t.n)]
    assert t.n.sum()==N and t.drafts.sum()==K
    tables[name]=t
    members.append(s[keys+['minutes','ppm','perf','Y_draft','poolq_loo','own_band','peer_bin']])
    print(name);print(t[['bin','n','drafts','rate','ci_low','ci_high','own_mean']].to_string(index=False))
saved=pd.read_csv(OUT/'bands_1_2_vs_2_3_EW8_membership.csv.gz')
saved=saved.loc[saved.season.between(2014,2021)].copy()
new=pd.concat(members,ignore_index=True)
chk=new.merge(saved,on=keys,validate='one_to_one',suffixes=('_new','_old'))
assert len(chk)==len(new)==len(saved)==2697
for col in ['minutes','ppm','perf','Y_draft','poolq_loo']:
    assert np.allclose(chk[col+'_new'],chk[col+'_old'],rtol=0,atol=1e-12)
assert chk.own_band_new.equals(chk.own_band_old)
assert np.array_equal(chk.peer_bin_new,chk.peer_bin_old)
pd.concat(tables.values(),ignore_index=True).to_csv(OUT/'bands_1_2_vs_2_3_2014_2021_EW8_counts.csv',index=False)
pd.concat(members,ignore_index=True).to_csv(OUT/'bands_1_2_vs_2_3_2014_2021_EW8_membership.csv.gz',index=False)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig,axes=plt.subplots(1,2,figsize=(18,9))
fig.subplots_adjust(left=.065,right=.98,bottom=.36,top=.76,wspace=.23)
fig.suptitle('2014–2021: two performance bands across the same peer environments',x=.065,ha='left',y=.96,fontsize=21)
fig.text(.065,.91,'8 shared equal-width intervals • leave-one-out teammate performance • earlier plots preserved',fontsize=13)
for ax,(name,t),color in zip(axes,tables.items(),['#347da3','#c47b35']):
    x=np.arange(1,9);bars=ax.bar(x,t.rate,width=.72,color=color,zorder=2)
    for bar,n in zip(bars,t.n):
        if 0<n<30:bar.set_hatch('///');bar.set_edgecolor('#454545');bar.set_linewidth(.5)
    ax.errorbar(x,t.rate,yerr=np.vstack([t.rate-t.ci_low,t.ci_high-t.rate]),fmt='none',ecolor='#333333',elinewidth=1,capsize=2,zorder=3)
    for i,row in zip(x,t.itertuples()):
        if row.n:ax.text(i,row.ci_high+.012,f'{row.rate*100:.1f}',ha='center',fontsize=8)
        else:ax.text(i,.02,'Empty',ha='center',rotation=90,fontsize=8)
    ax.axhline(t.drafts.sum()/t.n.sum(),color='#666666',ls='--',lw=1)
    ax.set_ylim(0,.5);ax.set_yticks(np.arange(0,.501,.1));ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
    ax.set_xlim(.4,8.6);ax.set_xticks(x);ax.grid(axis='y',alpha=.2);ax.set_axisbelow(True)
    ax.set_ylabel('Observed ever-drafted proportion')
    ax.set_xlabel('Same LOO teammate performance intervals (low → high)',labelpad=8)
    ax.set_title(f'Own PPM: {name}',loc='left',fontsize=16,pad=30)
    ax.text(0,1.035,f'{t.n.sum():,} players; {t.drafts.sum()} drafted ({t.drafts.sum()/t.n.sum():.1%})',transform=ax.transAxes,fontsize=11)
    tab=ax.table(cellText=[[str(n) for n in t.n],[str(k) for k in t.drafts]],rowLabels=['Players','Drafted'],cellLoc='center',bbox=[0,-.32,1,.15])
    tab.auto_set_font_size(False);tab.set_fontsize(8)
    for cell in tab.get_celld().values():cell.set_edgecolor('#dddddd')
fig.text(.065,.085,'Labels: draft rates (%). Dashed lines: each band’s overall rate. Hatching: fewer than 30 players. Colors identify own-performance bands.',fontsize=10)
fig.text(.065,.061,'Whiskers: pointwise 95% Wilson intervals, no clustering adjustment. Fixed peer edges: −0.6140 to 0.6447; width 0.1573367.',fontsize=10)
fig.text(.065,.037,'Peer scores, winsorization limits, and eight bin boundaries are fixed to the 2009–2021 baseline. Own scores are not clipped.',fontsize=10)
fig.text(.065,.013,'2014–2021; all eligible colleges; final eligible observed season; >10 team games; ≥20 total player–team–season minutes.',fontsize=10)
for ext in ['png','svg']:fig.savefig(OUT/f'bands_1_2_vs_2_3_2014_2021_EW8.{ext}',dpi=200)
plt.close(fig)
assert all(sha(OUT/n)==h for n,h in protected.items())
meta={'date':'2026-12-10','source_sha256':{str(SOURCE):sha(SOURCE),str(CACHE):sha(CACHE)},'peer_edges':edges.tolist(),'peer_interval_convention':'Right closed, lowest endpoint included','own_intervals':'1 <= perf < 2 and 2 <= perf < 3; no scores exactly 2 or 3','counts':{'1–2 SD':{'players':2223,'drafted':176},'2–3 SD':{'players':474,'drafted':74}},'outside_peer_range':0,'missing_peer_scores':0,'peer_rosters_recomputed':False,'retained_players_scores_outcomes_and_bins_identical_to_EW8':True,'full_later_sample':{'players':15372,'drafted':380},'per_season_zscores_verified':True,'final_row_selection_verified':True,'only_change':'Restrict final eligible season to 2014–2021; baseline scores, winsorization and EW8 boundaries fixed','prior_files_unchanged':True,'protected_sha256':protected,'new_band_locked':False,'model_fit_or_shape_test':False,'manuscript_changed':False,'ymax':.5}
(OUT/'bands_1_2_vs_2_3_2014_2021_EW8_provenance.json').write_text(json.dumps(meta,indent=2)+'\n')
print('PASS: common bins cover both groups; retained players/scores/outcomes/bins identical to baseline EW8; all earlier files unchanged.')
