"""MBB-TOP7-01: descriptive companion, fixed sources and declared Q8 bins."""
from pathlib import Path
import hashlib, json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

OUT = Path(__file__).resolve().parent
ROOT = next(p for p in OUT.parents if (p / 'sports').is_dir())
W = ROOT / '3-Master_Plan/VECTOR_work/new_VECTOR_work'
CACHE = W / 'manuscript_figures/section_4_5/roster_pressure_comparison/cache'
CANON = W / 'jazz_night/04_canonical_naive/canonical_player_membership.csv.gz'
HERO = ROOT / '3-Master_Plan/re_entry/HEROs_and_PASSes/sports_sandbox/_DISPOSABLE_elite_pond_loo_twin/ELITE_pond_loo_pw4p7_allt_min20_mg10_top7_ppm_9_21_last_ps.json'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def wilson(k, n):
    z = 1.96
    p = k / n
    mid = (p + z*z/(2*n)) / (1+z*z/n)
    half = z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
    return mid-half, mid+half

manifest = json.loads((CACHE/'source_manifest.json').read_text())
assert sha(CACHE/'last.pkl') == manifest['cache_sha256']['last']
a = pd.read_pickle(CACHE/'last.pkl')
c = pd.read_csv(CANON)
assert len(a) == a.athlete_id.nunique() == len(c) == 22795
keys = ['athlete_id', 'team_id', 'season']
check = a.merge(c, on=keys, validate='one_to_one', suffixes=('_cache','_canonical'))
assert len(check) == 22795
for col in ['perf','ppm','minutes','Y_draft']:
    assert np.allclose(check[col+'_cache'], check[col+'_canonical'], rtol=0, atol=1e-12)
j = json.loads(HERO.read_text())
cut = a.perf.quantile(.93)
assert abs(cut-j['ai_perf_cut']) < 1e-12
s = a.loc[a.perf.ge(cut)].copy()
assert len(s) == s.athlete_id.nunique() == 1596 and s.Y_draft.sum() == 246
assert s.poolq_loo.notna().all()
s['hero_bin'] = pd.cut(s.poolq_loo, j['bin_edges'], labels=False, include_lowest=True)+1
assert s.hero_bin.notna().all()
h = s.groupby('hero_bin').agg(n=('Y_draft','size'),drafts=('Y_draft','sum'),peer_mean=('poolq_loo','mean')).reset_index()
historical = pd.DataFrame(j['bins'])
assert np.array_equal(h.n, historical.n) and np.array_equal(h.drafts,historical.drafts)
assert np.allclose(h.peer_mean,historical.poolq_loo_mean,rtol=0,atol=1e-12)
s['naive_bin'], qedges = pd.qcut(s.perf,8,labels=False,retbins=True)
s['naive_bin'] += 1
t = s.groupby('naive_bin').agg(n=('Y_draft','size'),drafts=('Y_draft','sum'),perf_min=('perf','min'),perf_max=('perf','max'),perf_mean=('perf','mean')).reset_index()
for frame in [t,h]:
    frame['rate'] = frame.drafts/frame.n
    frame[['ci_low','ci_high']] = [wilson(k,n) for k,n in zip(frame.drafts,frame.n)]
    assert frame.n.sum() == 1596 and frame.drafts.sum() == 246
assert np.allclose(h.ci_low,historical.ci_lo) and np.allclose(h.ci_high,historical.ci_hi)
assert t.n.min()==199 and t.n.max()==200
t.to_csv(OUT/'naive_Q8_counts.csv',index=False)
h.to_csv(OUT/'HERO_verified_counts.csv',index=False)
s[keys+['minutes','ppm','perf','Y_draft','poolq_loo','naive_bin','hero_bin']].to_csv(OUT/'paired_player_membership.csv.gz',index=False)

plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False})
def panel(ax, data, kind):
    x=np.arange(1,len(data)+1)
    colors=['#347da3']*len(data) if kind=='naive' else ['#347da3']*4+['#c47b35']*7
    ax.bar(x,data.rate,width=.72,color=colors,zorder=2)
    ax.errorbar(x,data.rate,yerr=np.vstack([data.rate-data.ci_low,data.ci_high-data.rate]),fmt='none',ecolor='#303030',elinewidth=1.2,capsize=3,zorder=3)
    for i,row in zip(x,data.itertuples()):
        ax.text(i,row.ci_high+.009,f'{row.rate:.1%}',ha='center',fontsize=9,fontweight='bold')
    ax.axhline(246/1596,color='#666666',ls='--',lw=1,zorder=1)
    ax.set_ylim(0,.40); ax.set_yticks(np.arange(0,.401,.10)); ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
    ax.set_xticks(x);ax.set_xlim(.4,len(data)+.6);ax.grid(axis='y',alpha=.2);ax.set_axisbelow(True)
    ax.set_ylabel('Observed ever-drafted proportion')
    ax.set_title('Own performance (naïve)' if kind=='naive' else 'Peer environment (HERO)',fontsize=16,pad=32,loc='left')
    ax.text(0,1.035,'8 quantile bins: 199–200 players each' if kind=='naive' else 'Saved 4 + 7 peer intervals; original counts reproduced',transform=ax.transAxes,fontsize=10)
    ax.set_xlabel('Own standardized PPM bin (low → high)' if kind=='naive' else 'Leave-one-out teammate performance bin (low → high)',labelpad=10)
    table=ax.table(cellText=[[str(int(n)) for n in data.n],[str(int(k)) for k in data.drafts]],rowLabels=['Players','Drafted'],cellLoc='center',bbox=[0,-.33,1,.15])
    table.auto_set_font_size(False);table.set_fontsize(9)
    for cell in table.get_celld().values():cell.set_edgecolor('#dddddd')
    ax.text(0,-.42,'Bin widths vary in score units.' if kind=='naive' else 'Orange marks finer peer bins, not another ability band.',transform=ax.transAxes,fontsize=9,color='#555555')

def decorate(fig):
    fig.suptitle('Inside the top 7%: own performance and peer environment',x=.07,ha='left',y=.96,fontsize=21)
    fig.text(.07,.905,'Same 1,596 players • 246 ever drafted (15.4%) • 2009–2021 • final eligible observed season',fontsize=12)
    fig.text(.07,.105,'Dashed line: group draft rate. Error bars: pointwise 95% Wilson intervals; no adjustment for teammate clustering.',fontsize=10)
    fig.text(.07,.075,'Eligibility: >10 recorded team games; ≥20 total player–team–season minutes. Own PPM scores are not clipped.',fontsize=10)
    fig.text(.07,.045,'Peer axis retains historical 1st–99th percentile winsorization. Top 7% is a broad window, not fixed individual performance.',fontsize=10)

fig,axes=plt.subplots(1,2,figsize=(18,9))
fig.subplots_adjust(left=.07,right=.98,bottom=.39,top=.77,wspace=.24)
panel(axes[0],t,'naive');panel(axes[1],h,'hero');decorate(fig)
for ext in ['png','svg']:fig.savefig(OUT/f'top7_naive_Q8_and_HERO.{ext}',dpi=220)
plt.close(fig)
fig,ax=plt.subplots(figsize=(12,8))
fig.subplots_adjust(left=.11,right=.97,bottom=.37,top=.74)
panel(ax,t,'naive')
fig.suptitle('Own performance within the top 7%',fontsize=20,x=.11,ha='left',y=.96)
fig.text(.11,.90,'1,596 players • 246 ever drafted • 2009–2021 • final eligible observed season',fontsize=11)
fig.text(.11,.10,'Dashed line: 15.4% overall. Bars: 95% Wilson intervals (pointwise, not cluster-adjusted).',fontsize=10)
fig.text(.11,.065,'>10 recorded team games; ≥20 total season minutes; own standardized PPM is not clipped.',fontsize=10)
for ext in ['png','svg']:fig.savefig(OUT/f'top7_naive_Q8.{ext}',dpi=220)
plt.close(fig)
provenance={'created':'2026-12-10','branch':'MBB-TOP7-01','n':1596,'drafts':246,'cutoff':float(cut),'own_score_quantile_edges':qedges.tolist(),'own_score_clipping':False,'hero_edges':j['bin_edges'],'validation':'Canonical player identities/scores/outcomes match frozen cache; all 11 historical HERO counts, draft totals and peer means reproduced.','binning':'Q8 chosen before examining rates; historical HERO bins unchanged.','uncertainty':'Pointwise Wilson 95%; no clustering adjustment or formal shape test.','files':{str(p.relative_to(ROOT)):sha(p) for p in [CANON,CACHE/'last.pkl',HERO]},'manuscript_changed':False,'model_fitted':False}
(OUT/'provenance.json').write_text(json.dumps(provenance,indent=2)+'\n')
print(t.to_string(index=False))
print('PASS: same 1,596 players, 246 drafts; all 11 saved HERO bins reproduced.')
