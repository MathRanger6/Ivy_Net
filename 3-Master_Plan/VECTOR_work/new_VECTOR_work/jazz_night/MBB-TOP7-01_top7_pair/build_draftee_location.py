"""Locate observed draftees in fixed own-score bands; no peer-effect fit."""
from pathlib import Path
import hashlib, json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

OUT = Path(__file__).resolve().parent
SOURCE = OUT.parent / '04_canonical_naive/canonical_player_membership.csv.gz'
protected = {str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in OUT.iterdir() if p.suffix in ['.png','.svg','.gz','.json','.csv'] and not p.name.startswith('draftee_location')}
d = pd.read_csv(SOURCE)
assert len(d) == d.athlete_id.nunique() == 22795
assert d.Y_draft.sum() == 615 and d.perf.notna().all()
assert d.Y_draft.isin([0,1]).all()
assert not d.perf.eq(3).any()  # Previous 2–3 inclusive convention yields identical membership.
edges = [-np.inf,0,.5,1,1.5,2,2.5,3,np.inf]
labels = ['Below 0','0–0.5','0.5–1','1–1.5','1.5–2','2–2.5','2.5–3','3+']
d['band'] = pd.cut(d.perf, edges, labels=labels, right=False)
t = d.groupby('band',observed=False).agg(players=('Y_draft','size'),drafted=('Y_draft','sum')).reset_index()
t['share_of_all_draftees'] = t.drafted/615
t['draft_rate'] = t.drafted/t.players
z=1.96; n=t.players; rate=t.draft_rate
mid=(rate+z*z/(2*n))/(1+z*z/n)
half=z*np.sqrt(rate*(1-rate)/n+z*z/(4*n*n))/(1+z*z/n)
t['ci_low']=mid-half; t['ci_high']=mid+half
assert t.players.sum()==22795 and t.drafted.sum()==615
assert t.loc[5:6,'players'].sum()==733 and t.loc[5:6,'drafted'].sum()==135
t.to_csv(OUT/'draftee_location_counts.csv',index=False)
quantiles = d.loc[d.Y_draft.eq(1),'perf'].quantile([.1,.25,.5,.75,.9]).to_dict()
cut=d.perf.quantile(.93)
assert d.loc[d.perf.ge(cut),'Y_draft'].sum()==246
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False})
fig,axs=plt.subplots(2,1,figsize=(12,10),sharex=True)
colors=['#81919e']*3+['#267eaa']*2+['#bf7b32']*2+['#785899']
x=np.arange(8)
for ax in axs:
    ax.grid(axis='y',alpha=.2); ax.set_axisbelow(True)
    ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
    ax.set_ylim(0,.4); ax.set_yticks(np.arange(0,.41,.1))
axs[0].bar(x,t.share_of_all_draftees,color=colors,width=.72)
for i,row in enumerate(t.itertuples()):
    axs[0].text(i,row.share_of_all_draftees+.012,f'{row.share_of_all_draftees:.1%}\n{row.drafted} drafted',ha='center',fontsize=10)
axs[0].set_title('Where the 615 draftees fall',loc='left',fontweight='bold',pad=12)
axs[0].set_ylabel('Share of all observed draftees')
axs[1].bar(x,t.draft_rate,color=colors,width=.72)
axs[1].errorbar(x,t.draft_rate,yerr=np.vstack([t.draft_rate-t.ci_low,t.ci_high-t.draft_rate]),fmt='none',color='#303030',capsize=4)
for i,row in enumerate(t.itertuples()):
    axs[1].text(i,row.ci_high+.012,f'{row.draft_rate:.1%}\n{row.drafted}/{row.players:,}',ha='center',fontsize=10)
axs[1].axhline(615/22795,color='#606060',ls='--',lw=1,label='Full-sample draft rate: 2.7%')
axs[1].legend(loc='upper left',frameon=False)
axs[1].set_title('How often players at each performance level were drafted',loc='left',fontweight='bold',pad=12)
axs[1].set_ylabel('Drafted / all players in the band')
axs[1].set_xticks(x,labels)
axs[1].set_xlabel('Own season PPM, standardized within season (SD units)',labelpad=12)
fig.suptitle('Where should we look for the band of excellence?',fontsize=20,y=.98)
fig.text(.5,.935,'Same 22,795 players • 615 ever drafted • final eligible observed season, 2009–2021',ha='center',fontsize=12)
fig.text(.5,.04,'Labels below: drafted / players. Whiskers: pointwise 95% Wilson intervals; no clustering adjustment.\nFixed 0.5-SD intervals from 0 to 3; end categories collect all remaining observations.\nBlue: 1–2 SD to investigate. Orange: existing 2–3 SD comparison. No fitted band or theta.',ha='center',fontsize=10,linespacing=1.5)
fig.subplots_adjust(top=.875,bottom=.17,left=.1,right=.98,hspace=.32)
fig.savefig(OUT/'draftee_location.png',dpi=180)
fig.savefig(OUT/'draftee_location.svg')
plt.close(fig)
assert all(hashlib.sha256(Path(p).read_bytes()).hexdigest()==h for p,h in protected.items())
meta={'date':'2026-12-10','source':str(SOURCE),'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),'players':22795,'drafted':615,'band_edges':['-inf',0,.5,1,1.5,2,2.5,3,'inf'],'interval_convention':'left closed, right open; no scores exactly 3','own_score_clipping':False,'drafted_own_score_quantiles':quantiles,'top7_players':1596,'top7_drafted':246,'peer_measures_changed':False,'new_band_locked':False,'model_fitted':False,'prior_artifacts_unchanged':True,'protected_files':protected}
(OUT/'draftee_location_provenance.json').write_text(json.dumps(meta,indent=2)+'\n')
print(t.to_string(index=False))
print('Draftee quantiles:',quantiles)
