"""Descriptive comparability check; preserves sources, plots and branch record."""
from pathlib import Path
import os,json,hashlib
OUT=Path(__file__).resolve().parent
os.environ.setdefault('MPLCONFIGDIR',str(OUT/'.matplotlib_cache'))
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
ROOT=next(p for p in OUT.parents if (p/'datasets/mbb').is_dir())
SOURCE=ROOT/'datasets/mbb/draft_extension_2022_2025/PASS_A_membership_q16_allt_min20_mg10_9_25_last_ps.csv.gz'
BRANCH=ROOT/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md'
PREFIX='comparability_own1_3_EW8_9_25'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
protected={str(p):sha(p) for p in OUT.iterdir() if p.suffix in ['.png','.svg','.csv','.gz','.json'] and not p.name.startswith(PREFIX)}
protected[str(SOURCE)]=sha(SOURCE);protected[str(BRANCH)]=sha(BRANCH)
src=pd.read_csv(SOURCE)
assert len(src)==src.athlete_id.nunique()==28355 and src.Y_draft.sum()==795
edges=np.array(json.loads((OUT/'preview_lower_half_SD_0p5_2p5_9_25_EW8_provenance.json').read_text())['peer_edges'])
bounds=[1,1.5,2,2.5,3]
labels=['1.0–<1.5','1.5–<2.0','2.0–<2.5','2.5–<3.0']
s=src[src.perf.ge(1)&src.perf.lt(3)].copy()
assert s.athlete_id.is_unique and np.isfinite(s[['perf','minutes','poolq_loo']]).all().all() and s.minutes.ge(20).all()
s['own_band']=pd.cut(s.perf,bounds,right=False,labels=labels).astype('object')
s['peer_bin']=pd.cut(s.poolq_loo,edges,labels=False,include_lowest=True)+1
assert s.peer_bin.notna().all()
s['earlier_final_season']=s.season.le(2023)
s.to_csv(OUT/f'{PREFIX}_membership.csv.gz',index=False)
rows=[];summaries=[]
for cohort,sub in [('Full',s),('Earlier',s[s.earlier_final_season])]:
 for band in labels:
  b=sub[sub.own_band.eq(band)]
  summaries.append(dict(cohort=cohort,own_band=band,players=len(b),drafts=int(b.Y_draft.sum())))
  for i in range(1,9):
   cell=b[b.peer_bin.eq(i)]
   assert len(cell)>0
   row=dict(cohort=cohort,own_band=band,bin=i,n=len(cell),drafts=int(cell.Y_draft.sum()),edge_low=float(edges[i-1]),edge_high=float(edges[i]))
   for var in ['perf','minutes']:
    x=cell[var]
    for k,v in {'min':x.min(),'p05':x.quantile(.05),'q25':x.quantile(.25),'median':x.median(),'q75':x.quantile(.75),'p95':x.quantile(.95),'max':x.max(),'mean':x.mean(),'sd':x.std()}.items():row[f'{var}_{k}']=float(v)
   rows.append(row)
stats=pd.DataFrame(rows);summary=pd.DataFrame(summaries)
stats.to_csv(OUT/f'{PREFIX}_cell_distributions.csv',index=False)
summary.to_csv(OUT/f'{PREFIX}_band_summary.csv',index=False)
# Verify all cells against previous EW8 plots; no new population or bin definitions.
low=pd.read_csv(OUT/'preview_lower_half_SD_0p5_2p5_9_25_EW8_counts.csv')
upper=pd.read_csv(OUT/'product_B_half_SD_1p5_3p5_9_25_EW8_counts.csv')
ref=pd.concat([low[low.own_band.isin(labels[:3])],upper[upper.own_band.eq(labels[3])]])
check=stats.merge(ref[['cohort','own_band','bin','n','drafts']],on=['cohort','own_band','bin'],suffixes=('','_previous'),validate='one_to_one')
assert len(check)==64 and (check.n==check.n_previous).all() and (check.drafts==check.drafts_previous).all()
diagnostics=[]
for (c,b),t in stats.groupby(['cohort','own_band'],sort=False):
 t=t.sort_values('bin')
 diagnostics.append(dict(cohort=c,own_band=b,own_mean_min=t.perf_mean.min(),own_mean_max=t.perf_mean.max(),own_median_min=t.perf_median.min(),own_median_max=t.perf_median.max(),minutes_median_min=t.minutes_median.min(),minutes_median_max=t.minutes_median.max(),bin7_n=int(t.iloc[-2].n),bin8_n=int(t.iloc[-1].n),bin7_own_mean=t.iloc[-2].perf_mean,bin8_own_mean=t.iloc[-1].perf_mean,bin7_own_median=t.iloc[-2].perf_median,bin8_own_median=t.iloc[-1].perf_median,bin7_minutes_median=t.iloc[-2].minutes_median,bin8_minutes_median=t.iloc[-1].minutes_median))
diag=pd.DataFrame(diagnostics);diag.to_csv(OUT/f'{PREFIX}_diagnostic_summary.csv',index=False)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False})
rng=np.random.default_rng(20261211)
for var,title,ylabel in [('perf','Are own scoring rates comparable across peer environments?','Own PPM z (within season)'),('minutes','Do comparable scoring rates reflect similar playing time?','Recorded season minutes')]:
 fig,axes=plt.subplots(4,2,figsize=(17,14))
 fig.subplots_adjust(left=.085,right=.975,top=.81,bottom=.15,hspace=.57,wspace=.17)
 fig.suptitle(title,x=.085,ha='left',y=.982,fontsize=22)
 fig.text(.085,.947,'Own-performance bands: 1.0–1.5, 1.5–2.0, 2.0–2.5 and 2.5–3.0 SD • Same 8 equal-width peer bins',fontsize=12)
 fig.text(.085,.920,'Box: middle 50%   |   Line: median   |   Diamond: mean   |   Whiskers: 5th–95th percentiles   |   Dots: values beyond whiskers',fontsize=10)
 for col,(cohort,ctitle) in enumerate([('Full','Full 2009–2025 college sample'),('Earlier','Exclude 2024–2025 final-season players')]):
  fig.text(.085 if col==0 else .565,.881,ctitle,fontsize=15,weight='bold')
  for row,band in enumerate(labels):
   ax=axes[row,col]
   t=stats[stats.cohort.eq(cohort)&stats.own_band.eq(band)].sort_values('bin')
   b=s[s.own_band.eq(band)&(True if cohort=='Full' else s.earlier_final_season)]
   boxes=[]
   for rr in t.itertuples():
    boxes.append(dict(med=getattr(rr,var+'_median'),q1=getattr(rr,var+'_q25'),q3=getattr(rr,var+'_q75'),whislo=getattr(rr,var+'_p05'),whishi=getattr(rr,var+'_p95'),mean=getattr(rr,var+'_mean'),fliers=[]))
   ax.bxp(boxes,positions=range(1,9),widths=.5,showfliers=False,showmeans=True,patch_artist=True,boxprops=dict(facecolor='#d4e6f2',edgecolor='#25638b'),medianprops=dict(color='#113d58',lw=1.8),meanprops=dict(marker='D',markerfacecolor='white',markeredgecolor='#111111',markersize=4),whiskerprops=dict(color='#25638b'),capprops=dict(color='#25638b'))
   for rr in t.itertuples():
    vals=b.loc[b.peer_bin.eq(rr.bin),var]
    tail=vals[(vals<getattr(rr,var+'_p05'))|(vals>getattr(rr,var+'_p95'))].to_numpy()
    ax.scatter(rr.bin+rng.uniform(-.1,.1,len(tail)),tail,s=7,alpha=.35,color='#25638b',zorder=2)
    ax.text(rr.bin,1.015,f'n={rr.n}',transform=ax.get_xaxis_transform(),ha='center',fontsize=9,color='#444444')
   ax.set_title(f'{band} SD • {len(b):,} players',loc='left',fontsize=12,pad=28)
   if var=='perf':
    ax.set_ylim(bounds[row]-.025,bounds[row+1]+.025);ax.yaxis.set_major_locator(MultipleLocator(.1))
   else:
    ax.set_ylim(0,np.ceil(s.minutes.max()/100)*100);ax.yaxis.set_major_locator(MultipleLocator(400))
   ax.set_xlim(.4,8.6);ax.set_xticks(range(1,9));ax.grid(axis='y',alpha=.18);ax.set_axisbelow(True)
   if col==0:ax.set_ylabel(ylabel)
   if row==3:ax.set_xlabel('LOO teammate-performance bin (low → high)')
 notes=[
 'Distribution summaries, not confidence intervals. One selected final eligible player–team–season per player; all individual tail values remain visible.',
 'Teammates retain their original full eligible team-season definitions. No matching, reweighting, new minutes filter or score transformation.',
 'More than 10 recorded team games; at least 20 player-team-season minutes. Minutes measure recorded exposure and can also reflect season coverage.',
 'Right panel removes recent final seasons regardless of outcome; it does not guarantee complete draft follow-up. Draft outcomes recorded through 2025.',
 'Own-PPM axes span each half-SD band; matching rows share the same scale.' if var=='perf' else 'Minutes axes share the same scale across all bands and both cohorts. No clipping or winsorization of minutes.'
 ]
 for i,line in enumerate(notes):fig.text(.085,.105-.019*i,line,fontsize=10)
 for ext in ['png','svg']:fig.savefig(OUT/f'{PREFIX}_{var}_distributions.{ext}',dpi=170)
 plt.close(fig)
assert all(sha(Path(p))==h for p,h in protected.items())
meta=dict(date='2026-12-11',purpose='Check residual own-score and season-minutes composition across peer bins before interpreting band-specific draft curves',source=str(SOURCE),source_sha256=sha(SOURCE),own_band_edges=bounds,own_boundary_rule='lower inclusive, upper exclusive',peer_edges=edges.tolist(),peer_boundary_rule='right closed, lowest endpoint included; exact preceding EW8 edges',college_window=[2009,2025],draft_outcomes_through=2025,cohorts=['Full','Exclude all final seasons 2024–2025 regardless of outcome'],distribution_summary='Empirical 5th,25th,50th,75th,95th percentiles; mean; individual points beyond 5th–95th, horizontal jitter only',quantiles='pandas default linear interpolation',minutes_definition='Recorded total minutes on selected final eligible team-season, not minutes per game or career minutes',no_new_filters_or_adjustment=True,all_64_cells_match_previous_EW8_counts=True,branch_unchanged_during_plotting=True,preservation_verified=True,preserved_sha256=protected)
(OUT/f'{PREFIX}_provenance.json').write_text(json.dumps(meta,indent=2)+'\n')
print(summary.to_string(index=False));print(diag.round(3).to_string(index=False));print('Minutes range',s.minutes.min(),s.minutes.max())
print('PASS: all 64 cells match previous counts; sources and previous artifacts unchanged')

