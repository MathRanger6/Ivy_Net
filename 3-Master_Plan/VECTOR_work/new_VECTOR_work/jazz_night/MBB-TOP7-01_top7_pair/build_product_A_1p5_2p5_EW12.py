"""Product A: same cohort/scores/bins; extend recorded draft outcomes only."""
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
ROOT=next(p for p in OUT.parents if (p/'datasets/mbb').is_dir())
EXT=ROOT/'datasets/mbb/draft_extension_2022_2025'
CANON=OUT.parent/'04_canonical_naive/canonical_player_membership.csv.gz'
MEM=OUT/'band_1p5_2p5_2009_2021_EW12_membership.csv.gz'
OLD=OUT/'band_1p5_2p5_2009_2021_EW12_counts.csv'
SLIM=EXT/'cohort_2009_2021_new_positives_through_2025_slim.csv'
LOOKUP=EXT/'athlete_id_draft_lookup_proposed_through_2025.csv'
PREFIX='product_A_1p5_2p5_EW12'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
protected={str(p):sha(p) for p in OUT.iterdir() if p.suffix in ['.png','.svg','.csv','.gz','.json'] and not p.name.startswith(PREFIX)}
for p in [CANON,ROOT/'datasets/mbb/athlete_id_draft_lookup.csv',ROOT/'datasets/mbb/DO_NOT_ERASE/nbaplayersdraft.csv',SLIM,LOOKUP]:protected[str(p)]=sha(p)
c=pd.read_csv(CANON);s=pd.read_csv(MEM);old=pd.read_csv(OLD);extra=pd.read_csv(SLIM);lu=pd.read_csv(LOOKUP)
assert len(c)==c.athlete_id.nunique()==22795 and c.Y_draft.sum()==615
assert len(extra)==extra.athlete_id.nunique()==73
assert len(lu)==lu.athlete_id.nunique()==970
assert set(extra.athlete_id).issubset(c.athlete_id)
assert c.loc[c.athlete_id.isin(extra.athlete_id),'Y_draft'].eq(0).all()
assert extra.draft_year.between(2022,2025).all()
c['Y_through_2021']=c.Y_draft
c['Y_through_2025']=c.athlete_id.isin(lu.athlete_id).astype(int)
c['newly_recorded']=c.Y_through_2025-c.Y_through_2021
assert c.newly_recorded.isin([0,1]).all()
assert set(c.loc[c.newly_recorded.eq(1),'athlete_id'])==set(extra.athlete_id)
assert c.Y_through_2025.sum()==688
assert c.loc[c.newly_recorded.eq(1),'season'].eq(2021).all()
c[['athlete_id','season','team_id','Y_through_2021','Y_through_2025','newly_recorded']].to_csv(OUT/f'{PREFIX}_full_cohort_labels.csv.gz',index=False)
assert len(s)==s.athlete_id.nunique()==1752 and s.Y_draft.sum()==223
assert s.perf.ge(1.5).all() and s.perf.lt(2.5).all()
original=s.copy(deep=True)
s=s.merge(c[['athlete_id','Y_through_2021','Y_through_2025','newly_recorded']],on='athlete_id',validate='one_to_one',how='left')
assert s.Y_draft.equals(s.Y_through_2021)
pd.testing.assert_frame_equal(s[original.columns],original)
assert s.newly_recorded.sum()==6 and s.Y_through_2025.sum()==229
edges=np.array(json.loads((OUT/'band_1p5_2p5_2009_2021_EW12_provenance.json').read_text())['peer_edges'])
assigned=pd.cut(s.poolq_loo,edges,labels=False,include_lowest=True)+1
assert np.array_equal(assigned,s.peer_bin)
def wilson(k,n):
    z=1.96;p=k/n;den=1+z*z/n
    mid=(p+z*z/(2*n))/den;half=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return mid-half,mid+half
tables={}
for year in [2021,2025]:
    t=s.groupby('peer_bin').agg(n=('athlete_id','size'),drafts=(f'Y_through_{year}','sum'),added=('newly_recorded','sum'),own_mean=('perf','mean'),peer_mean=('poolq_loo','mean')).reindex(range(1,13)).reset_index().rename(columns={'peer_bin':'bin'})
    t['rate']=t.drafts/t.n;t[['ci_low','ci_high']]=[wilson(k,n) for k,n in zip(t.drafts,t.n)]
    t['edge_low']=edges[:-1];t['edge_high']=edges[1:];t['outcome_cutoff']=year
    tables[year]=t
for col in ['n','drafts','rate','ci_low','ci_high','edge_low','edge_high','own_mean','peer_mean']:
    assert np.allclose(tables[2021][col],old[col],atol=1e-12,rtol=0)
pd.concat(tables.values(),ignore_index=True).to_csv(OUT/f'{PREFIX}_counts.csv',index=False)
s.to_csv(OUT/f'{PREFIX}_membership.csv.gz',index=False)
changes=s.loc[s.newly_recorded.eq(1)].merge(extra[['athlete_id','player_name','draft_year','pick_overall','decision_reason']],on='athlete_id',validate='one_to_one')
changes.to_csv(OUT/f'{PREFIX}_six_new_selections.csv',index=False)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig,axes=plt.subplots(1,2,figsize=(18,9))
fig.subplots_adjust(left=.065,right=.98,bottom=.36,top=.76,wspace=.23)
fig.suptitle('Same 1,752 players: what changes with later draft follow-up?',x=.065,ha='left',y=.96,fontsize=21)
fig.text(.065,.91,'Product A • college seasons 2009–2021 • own PPM 1.5–2.5 SD • same 12 equal-width peer bins',fontsize=13)
for ax,year,color in zip(axes,[2021,2025],['#81919e','#347da3']):
    t=tables[year];x=np.arange(1,13)
    bars=ax.bar(x,t.rate,width=.72,color=color,zorder=2)
    for bar,n in zip(bars,t.n):
        if n<30:bar.set_hatch('///');bar.set_edgecolor('#454545');bar.set_linewidth(.5)
    ax.errorbar(x,t.rate,yerr=np.vstack([t.rate-t.ci_low,t.ci_high-t.rate]),fmt='none',ecolor='#333333',elinewidth=1,capsize=2,zorder=3)
    for i,row in zip(x,t.itertuples()):ax.text(i,row.ci_high+.012,f'{row.rate*100:.1f}',ha='center',fontsize=9)
    ax.axhline(t.drafts.sum()/t.n.sum(),color='#666666',ls='--',lw=1)
    ax.set_ylim(0,.5);ax.set_yticks(np.arange(0,.501,.1));ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
    ax.set_xlim(.4,12.6);ax.set_xticks(x);ax.grid(axis='y',alpha=.2);ax.set_axisbelow(True)
    ax.set_ylabel('Proportion with a recorded NBA draft selection')
    ax.set_xlabel('Same LOO teammate performance intervals (low → high)',labelpad=8)
    ax.set_title(f'Recorded selections through {year}',loc='left',fontsize=16,pad=30)
    ax.text(0,1.035,f'{t.drafts.sum()} / 1,752 ({t.drafts.sum()/1752:.1%})'+(' • 6 newly recorded outcomes' if year==2025 else ' • preserved baseline'),transform=ax.transAxes,fontsize=11)
    rows=[[str(n) for n in t.n],[str(k) for k in t.drafts]];labs=['Players','Drafted']
    if year==2025:rows.append([str(k) for k in t.added]);labs.append('Added')
    tab=ax.table(cellText=rows,rowLabels=labs,cellLoc='center',bbox=[0,-.35,1,.18])
    tab.auto_set_font_size(False);tab.set_fontsize(9)
    for cell in tab.get_celld().values():cell.set_edgecolor('#dddddd')
fig.text(.065,.085,'Only outcome observation changes. Same people, performance scores, peer scores, boundaries and 0–50% scale. No new college seasons.',fontsize=10)
fig.text(.065,.061,'Whiskers: pointwise 95% Wilson; no clustering adjustment. Hatching: fewer than 30 players. Dashed lines: each outcome cutoff’s band rate.',fontsize=10)
fig.text(.065,.037,'LOO = leave-one-out teammate mean. Original peer winsorization retained; own scores unchanged. Zero means no recorded selection by the cutoff.',fontsize=10)
fig.text(.065,.013,'Full frozen cohort: 22,795 players, 615 → 688 recorded selections. Band: 223 → 229. No outcome-dependent exclusions or canonical replacements.',fontsize=10)
for ext in ['png','svg']:fig.savefig(OUT/f'{PREFIX}.{ext}',dpi=200)
plt.close(fig)
assert all(sha(Path(p))==h for p,h in protected.items())
meta={'date':'2026-12-11','product':'A: later outcomes only on frozen college cohort','source_sha256':{str(p):sha(p) for p in [CANON,MEM,OLD,SLIM,LOOKUP]},'full_cohort':{'players':22795,'through_2021':615,'through_2025':688,'added':73},'band':{'players':1752,'through_2021':223,'through_2025':229,'added':6},'peer_edges':edges.tolist(),'frozen_people_scores_bins_verified':True,'prior_files_unchanged':True,'protected_sha256':protected,'baseline_reproduced':True,'independent_link_identity_audit':False,'lookup_basis':'SCOUT accepted links; accounting independently verified here','outcome_dependent_exclusions':False,'product_B_used':False,'manuscript_changed':False,'new_tests_or_models':False,'zero_means':'No recorded NBA draft selection through specified cutoff; not lifetime nonselection'}
(OUT/f'{PREFIX}_provenance.json').write_text(json.dumps(meta,indent=2)+'\n')
print(tables[2025][['bin','n','drafts','added','rate','ci_low','ci_high']].to_string(index=False))
print('PASS: Product A only; 73 changes in full cohort, 6 in band; baseline and source files preserved.')
