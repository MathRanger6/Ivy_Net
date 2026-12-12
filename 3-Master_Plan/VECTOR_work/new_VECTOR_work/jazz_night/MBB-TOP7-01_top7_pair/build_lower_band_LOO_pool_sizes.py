"""Recover actual LOO denominators before final-season restriction and plot their distributions."""
from pathlib import Path
from types import SimpleNamespace
import sys,os,json,hashlib
sys.dont_write_bytecode=True
OUT=Path(__file__).resolve().parent
ROOT=next(p for p in OUT.parents if (p/'datasets/mbb').is_dir())
os.environ.setdefault('MPLCONFIGDIR',str(OUT/'.matplotlib_cache'))
sys.path.insert(0,str(ROOT/'sports'))
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter,MaxNLocator
from sports_pipeline import panel_rebuild,panel_build,paths
from sports_pipeline.y_draft_mode import restrict_to_last_season_rows
PREFIX='preview_LOO_pool_sizes_0p5_2p5_9_25'
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return h.hexdigest()
protected={str(p):sha(p) for p in OUT.iterdir() if p.suffix in ['.png','.svg','.csv','.gz','.json'] and not p.name.startswith(PREFIX)}
branch=ROOT/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md'
protected[str(branch)]=sha(branch)
source=ROOT/'datasets/mbb/draft_extension_2022_2025/PASS_A_membership_q16_allt_min20_mg10_9_25_last_ps.csv.gz'
protected[str(source)]=sha(source)
saved=pd.read_csv(source)
paths.set_draft_lookup_csv('through-2025')
cfg=SimpleNamespace(panel_season_min=2009,panel_season_max=2025,min_minutes=20,
    min_team_season_games=10,drop_dash_placeholder_names=True,restrict_teams_by_draftees=False)
print('Rebuilding eligible team-season rosters from the original box-score CSV...',flush=True)
panel=panel_rebuild.build_from_box(cfg)
assert not panel.duplicated(['athlete_id','season','team_id']).any()
panel=panel_build.apply_perf_metric_for_analysis(panel,'ppm',poolq_winsor_quantiles=(.01,.99),zscore_perf_within_season=True)
assert np.isfinite(panel.perf).all()
panel['eligible_roster_size']=panel.groupby(['team_id','season']).athlete_id.transform('size')
panel['loo_pool_size']=panel.eligible_roster_size-1
last,audit=restrict_to_last_season_rows(panel_build.filter_panel(panel,cfg))
keys=['athlete_id','season','team_id']
a=saved.sort_values(keys).reset_index(drop=True)
b=last.sort_values(keys).reset_index(drop=True)
assert len(a)==len(b)==28355
for col in keys+['Y_draft']:
    assert np.array_equal(a[col],b[col]),col
max_errors={}
for col in ['minutes','points','ppm','perf','poolq_loo']:
    max_errors[col]=float(np.max(np.abs(a[col]-b[col])))
    assert np.allclose(a[col],b[col],rtol=1e-10,atol=1e-10),col
sizes=panel.groupby(['team_id','season']).agg(eligible_roster_size=('athlete_id','size'),distinct_players=('athlete_id','nunique')).reset_index()
assert sizes.eligible_roster_size.equals(sizes.distinct_players)
sizes['loo_pool_size']=sizes.eligible_roster_size-1
sizes.to_csv(OUT/f'{PREFIX}_all_team_season_sizes.csv',index=False)
members=saved.merge(sizes[['team_id','season','eligible_roster_size','loo_pool_size']],on=['team_id','season'],how='left',validate='many_to_one')
assert members.loo_pool_size.notna().all()
members=members.loc[members.perf.ge(.5)&members.perf.lt(2.5)].copy()
labels=['0.5–<1.0','1.0–<1.5','1.5–<2.0','2.0–<2.5']
members['own_band']=pd.cut(members.perf,[.5,1,1.5,2,2.5],right=False,labels=labels)
members['earlier_final_season']=members.season.le(2023)
assert len(members)==8614 and members.athlete_id.is_unique
members.to_csv(OUT/f'{PREFIX}_membership.csv.gz',index=False)
rows=[];stats=[]
lo=int(members.loo_pool_size.min());hi=int(members.loo_pool_size.max())
for cohort,sub in [('Full',members),('Earlier',members[members.earlier_final_season])]:
    for label in labels:
        t=sub.loc[sub.own_band.eq(label)]
        z=t.loo_pool_size
        vals=z.value_counts().reindex(range(lo,hi+1),fill_value=0).sort_index()
        for k,n in vals.items():rows.append(dict(cohort=cohort,own_band=label,loo_pool_size=int(k),players=int(n),share=float(n/len(t))))
        stats.append(dict(cohort=cohort,own_band=label,players=len(t),
            distinct_team_seasons=len(t[['team_id','season']].drop_duplicates()),mean=float(z.mean()),median=float(z.median()),
            q25=float(z.quantile(.25)),q75=float(z.quantile(.75)),min=int(z.min()),max=int(z.max())))
counts=pd.DataFrame(rows);summary=pd.DataFrame(stats)
counts.to_csv(OUT/f'{PREFIX}_distribution.csv',index=False)
summary.to_csv(OUT/f'{PREFIX}_summary.csv',index=False)
colors=['#666666','#009E73','#0072B2','#D55E00']
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False})
fig,axes=plt.subplots(4,2,figsize=(18,14),sharex=True,sharey=True)
fig.subplots_adjust(left=.09,right=.98,bottom=.14,top=.86,hspace=.39,wspace=.18)
fig.suptitle('How many teammates contribute to each player’s LOO measure?',x=.09,ha='left',y=.975,fontsize=24)
fig.text(.09,.943,'Four own-performance bands · Eligible teammate counts in the selected final player-season · PPM z',fontsize=13)
fig.text(.09,.905,'Full 2009–2025 college sample',fontsize=17)
fig.text(.57,.905,'Exclude 2024–2025 final-season players',fontsize=17)
ymax=np.ceil(counts.share.max()*100/5)*.05+.015
for j,band in enumerate(labels):
    for c,cohort in enumerate(['Full','Earlier']):
        ax=axes[j,c]
        t=counts[counts.cohort.eq(cohort)&counts.own_band.eq(band)]
        stat=summary[summary.cohort.eq(cohort)&summary.own_band.eq(band)].iloc[0]
        ax.bar(t.loo_pool_size,t.share,width=.85,color=colors[j],alpha=.85)
        ax.axvline(stat['median'],ls='--',color='#222222',lw=1.2)
        ax.set_ylim(0,ymax);ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
        ax.set_xlim(lo-.75,hi+.75);ax.grid(axis='y',alpha=.18);ax.set_axisbelow(True)
        ax.set_title(f'{band} SD · n={stat.players:,.0f} players',loc='left',fontsize=13,color=colors[j],pad=7)
        ax.text(.98,.95,f'Median {stat["median"]:g} teammates\nMiddle 50%: {stat.q25:g}–{stat.q75:g}\nRange: {stat["min"]:g}–{stat["max"]:g}',transform=ax.transAxes,ha='right',va='top',fontsize=10)
        if c==0:ax.set_ylabel('Share of players in band')
        if j==3:
            ax.set_xlabel('Number of eligible teammates, excluding the focal player')
            ax.xaxis.set_major_locator(MaxNLocator(integer=True,nbins=12))
notes=[
'Each player contributes one observation: the size of his selected final-season LOO pool. The same team-season can be represented by several players.',
'Pool size = all eligible players on that team in that season minus one. Teammates need not be in the focal player’s performance band or final career season.',
'Eligibility: team-season has >10 recorded games; player-team-season has ≥20 total minutes. These are observed eligible rosters, not official roster headcounts.',
'All retained players keep their original peer environments. Dashed lines mark medians. Each panel sums to 100%; exact frequencies are saved.'
]
for i,line in enumerate(notes):fig.text(.09,.092-i*.022,line,fontsize=10)
for ext in ['png','svg']:fig.savefig(OUT/f'{PREFIX}_distribution.{ext}',dpi=170)
plt.close(fig)
assert all(sha(Path(p))==v for p,v in protected.items())
meta=dict(date='2026-12-11',definition='Count of eligible same-team, same-season teammates, focal player excluded; before last-season and own-band restrictions',
          weighting='One observation per focal player, not one per unique team-season',source_membership=str(source),
          source_sha256=sha(source),box_source=str(paths.player_box_csv()),box_source_bytes=paths.player_box_csv().stat().st_size,
          settings=vars(cfg),qc=panel_rebuild.last_box_qc_report,final_season_audit=audit,
          exact_saved_membership_and_outcomes_verified=True,max_score_errors=max_errors,
          all_teammate_scores_finite=True,counts_equal_distinct_players=True,summary=stats,
          branch_record_unchanged=True,preserved_sha256=protected,preservation_verified=True)
(OUT/f'{PREFIX}_provenance.json').write_text(json.dumps(meta,indent=2,default=str)+'\n')
print(summary.to_string(index=False))
print('PASS: original scores and membership reproduced; sizes count all eligible teammates; existing artifacts and branch record unchanged.')

