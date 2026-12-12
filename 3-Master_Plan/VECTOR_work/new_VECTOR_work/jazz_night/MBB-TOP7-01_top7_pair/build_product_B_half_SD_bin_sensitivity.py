"""Preserved half-SD overlay with requested EW12/EW10/EW8 binning."""
from pathlib import Path
import os,json,hashlib,argparse
parser=argparse.ArgumentParser()
parser.add_argument('--bins',type=int,choices=[12,10,8],required=True)
N_BINS=parser.parse_args().bins
OUT=Path(__file__).resolve().parent
os.environ.setdefault('MPLCONFIGDIR',str(OUT/'.matplotlib_cache'))
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
ROOT=next(p for p in OUT.parents if (p/'datasets/mbb').is_dir())
SOURCE=ROOT/'datasets/mbb/draft_extension_2022_2025/PASS_A_membership_q16_allt_min20_mg10_9_25_last_ps.csv.gz'
PRIOR=OUT/'product_B_z2_3_9_25_provenance.json'
PREFIX=f'product_B_half_SD_1p5_3p5_9_25_EW{N_BINS}'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
protected={str(p):sha(p) for p in OUT.iterdir() if p.suffix in ['.png','.svg','.csv','.gz','.json'] and not p.name.startswith(PREFIX)}
protected[str(SOURCE)]=sha(SOURCE)
d=pd.read_csv(SOURCE)
assert len(d)==d.athlete_id.nunique()==28355 and d.Y_draft.sum()==795
assert d.draft_followup_censored.equals((d.season.ge(2024)&d.Y_draft.eq(0)).astype(int))
s=d.loc[d.perf.ge(1.5)&d.perf.le(3.5)].copy()
bounds=[1.5,2,2.5,3,3.5]
labels=['1.5–<2.0','2.0–<2.5','2.5–<3.0','3.0–3.5']
s['own_band']=pd.cut(s.perf,bounds,right=False,labels=labels).astype('object')
s.loc[s.perf.eq(3.5),'own_band']=labels[-1]
assert s.own_band.notna().all() and s.athlete_id.is_unique
reference_edges=np.array(json.loads(PRIOR.read_text())['edges']['B_EW16'])
edges=np.linspace(reference_edges[0],reference_edges[-1],N_BINS+1)
reference=pd.read_csv(OUT/'product_B_half_SD_1p5_3p5_9_25_EW16_membership.csv.gz')
for col in ['athlete_id','team_id','season','perf','poolq_loo','Y_draft','own_band']:
    assert np.array_equal(s[col].to_numpy(),reference[col].to_numpy()),col
s['peer_bin']=pd.cut(s.poolq_loo,edges,labels=False,include_lowest=True)+1
assert s.peer_bin.notna().all()
s['earlier_final_season']=s.season.le(2023)
s.to_csv(OUT/f'{PREFIX}_membership.csv.gz',index=False)
def wilson(k,n):
    if not n:return np.nan,np.nan
    p=k/n;z=1.96;den=1+z*z/n;m=(p+z*z/(2*n))/den;h=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return m-h,m+h
tables=[];summaries=[]
for cohort,sub in [('Full',s),('Earlier',s.loc[s.earlier_final_season])]:
    for band in labels:
        b=sub.loc[sub.own_band.eq(band)]
        t=b.groupby('peer_bin').agg(n=('athlete_id','size'),drafts=('Y_draft','sum'),recent_zero=('draft_followup_censored','sum'),own_mean=('perf','mean'),peer_mean=('poolq_loo','mean')).reindex(range(1,N_BINS+1)).reset_index().rename(columns={'peer_bin':'bin'})
        t[['n','drafts','recent_zero']]=t[['n','drafts','recent_zero']].fillna(0).astype(int)
        t['rate']=t.drafts/t.n.replace(0,np.nan)
        t[['ci_low','ci_high']]=[wilson(k,n) for k,n in zip(t.drafts,t.n)]
        t['cohort']=cohort;t['own_band']=band;t['edge_low']=edges[:-1];t['edge_high']=edges[1:]
        assert t.n.sum()==len(b) and t.drafts.sum()==b.Y_draft.sum()
        summaries.append({'cohort':cohort,'own_band':band,'players':len(b),'drafts':int(b.Y_draft.sum()),'rate':float(b.Y_draft.mean()),'recent_zero':int(b.draft_followup_censored.sum()),'empty_bins':int(t.n.eq(0).sum()),'bins_under_10':int((t.n.gt(0)&t.n.lt(10)).sum())})
        tables.append(t)
counts=pd.concat(tables,ignore_index=True);summary=pd.DataFrame(summaries)
counts.to_csv(OUT/f'{PREFIX}_counts.csv',index=False);summary.to_csv(OUT/f'{PREFIX}_summary.csv',index=False)
# The two middle bands must reproduce the preceding 2–3 SD analysis exactly.
old=pd.read_csv(OUT/'product_B_z2_3_9_25_counts.csv')
for cohort,oldlabel in ([('Full','B'),('Earlier','B_earlier')] if N_BINS in [8,10] else []):
    joint=counts[counts.cohort.eq(cohort)&counts.own_band.isin(labels[1:3])].groupby('bin')[['n','drafts','recent_zero']].sum()
    target=old[old['mode'].eq(f'EW{N_BINS}')&old.cohort.eq(oldlabel)].set_index('bin')
    assert np.array_equal(joint.to_numpy(),target[['n','drafts','recent_zero']].to_numpy())
colors=['#0072B2','#D55E00','#009E73','#AA4499']
markers=['o','s','^','D'];offsets=[-.18,-.06,.06,.18]
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False})
fig,axes=plt.subplots(1,2,figsize=(22,12))
fig.subplots_adjust(left=.085,right=.98,bottom=.36,top=.77,wspace=.24)
fig.suptitle('Comparable own-performance bands across teammate environments',x=.085,ha='left',y=.97,fontsize=24)
fig.text(.085,.93,f'Four disjoint 0.5-SD PPM bands. Same {N_BINS} equal-width peer bins. Recorded NBA selections through 2025.',fontsize=14)
handles=[]
ymax=1.0  # Common 0–100% scale with preserved EW16 overlay.
for ax,cohort,title in zip(axes,['Full','Earlier'],['Full 2009–2025 college sample','Exclude 2024–2025 final-season players']):
    for j,band in enumerate(labels):
        t=counts[counts.cohort.eq(cohort)&counts.own_band.eq(band)].reset_index(drop=True)
        x=t.bin.to_numpy()+offsets[j]
        h,=ax.plot(x,t.rate,color=colors[j],lw=1.65,alpha=.85,label=band+' SD')
        if cohort=='Full':handles.append(h)
        ax.errorbar(x,t.rate,yerr=np.vstack([t.rate-t.ci_low,t.ci_high-t.rate]),fmt='none',ecolor=colors[j],elinewidth=1,alpha=.28,capsize=2,zorder=2)
        for thin in [False,True]:
            use=t.n.gt(0)&(t.n.lt(10) if thin else t.n.ge(10))
            ax.scatter(x[use],t.loc[use,'rate'],marker=markers[j],s=40,facecolor='white' if thin else colors[j],edgecolor=colors[j],linewidth=1.1,zorder=4)
    ax.set_ylim(0,ymax);ax.set_yticks(np.arange(0,ymax+.001,.1));ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
    ax.set_xlim(.4,N_BINS+.6);ax.set_xticks(range(1,N_BINS+1));ax.grid(axis='y',alpha=.2);ax.set_axisbelow(True)
    ax.set_ylabel('Proportion drafted through 2025');ax.set_xlabel('Leave-one-out teammate performance bin (low → high)',labelpad=8)
    ax.set_title(title,loc='left',fontsize=17,pad=16)
    view=summary[summary.cohort.eq(cohort)]
    ax.text(0,1.1,'; '.join(f'{r.own_band}: {r.drafts}/{r.players}' for r in view.itertuples()),transform=ax.transAxes,fontsize=10)
    cellrows=[]
    for band in labels:
        t=counts[counts.cohort.eq(cohort)&counts.own_band.eq(band)]
        cellrows.append([f'{r.drafts}/{r.n}' if r.n else '—' for r in t.itertuples()])
    table=ax.table(cellText=cellrows,rowLabels=labels,colLabels=[str(i) for i in range(1,N_BINS+1)],cellLoc='center',bbox=[0,-.47,1,.27])
    table.auto_set_font_size(False);table.set_fontsize(8.5)
    for (row,col),cell in table.get_celld().items():
        cell.set_edgecolor('#dddddd')
        if row>0:cell.get_text().set_color(colors[row-1])
    ax.text(0,-.51,'Table: drafted / players in each bin. Dash: no players.',transform=ax.transAxes,fontsize=10)
fig.legend(handles,[x+' SD' for x in labels],loc='upper left',bbox_to_anchor=(.08,.902),ncol=4,frameon=False,fontsize=13)
notes=[
'Lines connect observed proportions for visual guidance; they are not fitted curves. Hollow markers: fewer than 10 players. Small horizontal offsets separate intervals.',
'Colored whiskers: pointwise 95% Wilson intervals, without teammate-cluster or follow-up correction. Empty bins remain gaps.',
'Right panel excludes all recent-final-season players regardless of draft outcome. Retained players keep their scores and bin membership.',
'Zero means no recorded selection through 2025, not lifetime nonselection. Earlier final seasons do not guarantee complete follow-up.',
'Own bands do not overlap; an exact boundary goes into the higher band (3.5 included in the final band). Saved peer winsorization is unchanged.'
]
for i,line in enumerate(notes):fig.text(.085,.11-i*.022,line,fontsize=10)
for ext in ['png','svg']:fig.savefig(OUT/f'{PREFIX}_overlay.{ext}',dpi=175)
plt.close(fig)
assert all(sha(Path(p))==h for p,h in protected.items())
meta={'date':'2026-12-11','own_band_edges':bounds,'boundary_rule':'lower inclusive, upper exclusive, final 3.5 included','peer_edges':edges.tolist(),'settings_inherited_from':str(PRIOR),'outcome_cutoff':2025,'college_window':[2009,2025],'sensitivity':'Exclude all final observed seasons 2024/2025 regardless of outcome; no score/bin recomputation','middle_bands_reproduce_previous_2_3_counts':N_BINS in [8,10],'n_peer_bins':N_BINS,'same_players_scores_outcomes_as_EW16_verified':True,'summary':summaries,'sources_sha256':{str(p):sha(p) for p in [SOURCE,PRIOR]},'preserved_sha256':protected,'preservation_verified':True,'ymax':ymax,'figure':'Overlaid connected proportions, pointwise Wilson intervals, hollow markers for n<10, small display-only horizontal offsets','manuscript_changed':False}
(OUT/f'{PREFIX}_provenance.json').write_text(json.dumps(meta,indent=2)+'\n')
print(summary.to_string(index=False))
print('TAIL BINS');print(counts[counts.bin.ge(N_BINS-3)][['cohort','own_band','bin','n','drafts','rate']].to_string(index=False))
print('PASS: disjoint bands; common bins; middle bands reproduce prior result; all previous artifacts preserved.')


