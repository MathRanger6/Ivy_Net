"""Presentation-only three-band views from preserved equal-width tables."""
from pathlib import Path
import os, json, hashlib, argparse
parser=argparse.ArgumentParser()
parser.add_argument('--bins',type=int,nargs='+',choices=[8,10,12,16],default=[8,16])
requested_bins=parser.parse_args().bins
OUT=Path(__file__).resolve().parent
os.environ.setdefault('MPLCONFIGDIR',str(OUT/'.matplotlib_cache'))
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
PREFIX='product_B_three_half_SD_1p5_3_9_25'
target_prefixes=tuple(f'{PREFIX}_EW{n}_' for n in requested_bins)
protected={str(p):sha(p) for p in OUT.iterdir() if p.suffix in ['.png','.svg','.csv','.gz','.json'] and not p.name.startswith(target_prefixes)}
labels=['1.5–<2.0','2.0–<2.5','2.5–<3.0']
colors=['#0072B2','#D55E00','#009E73']
markers=['o','s','^']; offsets=[-.12,0,.12]
ymax=.6
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False})
for nb in requested_bins:
    source=OUT/f'product_B_half_SD_1p5_3p5_9_25_EW{nb}_counts.csv'
    prior=pd.read_csv(source)
    counts=prior.loc[prior.own_band.isin(labels)].copy()
    summary_path=OUT/f'product_B_half_SD_1p5_3p5_9_25_EW{nb}_summary.csv'
    summary=pd.read_csv(summary_path)
    summary=summary.loc[summary.own_band.isin(labels)].copy()
    member_source=OUT/f'product_B_half_SD_1p5_3p5_9_25_EW{nb}_membership.csv.gz'
    members=pd.read_csv(member_source)
    members=members.loc[members.own_band.isin(labels)].copy()
    assert len(members)==2417 and members.Y_draft.sum()==331
    earlier=members.loc[members.season.le(2023)]
    assert len(earlier)==1983 and earlier.Y_draft.sum()==294
    assert counts.rate.max()<=ymax and members.perf.ge(1.5).all() and members.perf.lt(3).all()
    prefix=f'{PREFIX}_EW{nb}'
    counts.to_csv(OUT/f'{prefix}_counts.csv',index=False)
    summary.to_csv(OUT/f'{prefix}_summary.csv',index=False)
    members.to_csv(OUT/f'{prefix}_membership.csv.gz',index=False)
    fig,axes=plt.subplots(1,2,figsize=(22,12))
    fig.subplots_adjust(left=.085,right=.98,bottom=.36,top=.77,wspace=.24)
    fig.suptitle('Comparable own-performance bands across teammate environments',x=.085,ha='left',y=.97,fontsize=24)
    fig.text(.085,.93,f'Three disjoint 0.5-SD PPM bands. Same {nb} equal-width peer bins. Recorded NBA selections through 2025.',fontsize=14)
    handles=[]
    for ax,cohort,title in zip(axes,['Full','Earlier'],['Full 2009–2025 college sample','Exclude 2024–2025 final-season players']):
        for j,band in enumerate(labels):
            t=counts[counts.cohort.eq(cohort)&counts.own_band.eq(band)].reset_index(drop=True)
            x=t.bin.to_numpy()+offsets[j]
            h,=ax.plot(x,t.rate,color=colors[j],lw=1.65,alpha=.85,label=band+' SD')
            if cohort=='Full': handles.append(h)
            ax.errorbar(x,t.rate,yerr=np.vstack([t.rate-t.ci_low,t.ci_high-t.rate]),fmt='none',ecolor=colors[j],elinewidth=1,alpha=.32,capsize=2,zorder=2)
            for thin in [False,True]:
                use=t.n.gt(0)&(t.n.lt(10) if thin else t.n.ge(10))
                ax.scatter(x[use],t.loc[use,'rate'],marker=markers[j],s=40,facecolor='white' if thin else colors[j],edgecolor=colors[j],linewidth=1.1,zorder=4,clip_on=False)
            for xi in x[t.ci_high.gt(ymax)]:
                ax.annotate('',xy=(xi,ymax),xytext=(xi,ymax-.03),arrowprops=dict(arrowstyle='->',color=colors[j],lw=1.4),annotation_clip=False)
        ax.set_ylim(0,ymax);ax.set_yticks(np.arange(0,ymax+.001,.1));ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
        ax.set_xlim(.4,nb+.6);ax.set_xticks(range(1,nb+1));ax.grid(axis='y',alpha=.2);ax.set_axisbelow(True)
        ax.set_ylabel('Proportion drafted through 2025');ax.set_xlabel('Leave-one-out teammate performance bin (low → high)',labelpad=8)
        ax.set_title(title,loc='left',fontsize=17,pad=16)
        view=summary[summary.cohort.eq(cohort)]
        ax.text(0,1.1,'; '.join(f'{r.own_band}: {r.drafts}/{r.players}' for r in view.itertuples()),transform=ax.transAxes,fontsize=10)
        cellrows=[]
        for band in labels:
            t=counts[counts.cohort.eq(cohort)&counts.own_band.eq(band)]
            cellrows.append([f'{r.drafts}/{r.n}' if r.n else '—' for r in t.itertuples()])
        table=ax.table(cellText=cellrows,rowLabels=labels,colLabels=[str(i) for i in range(1,nb+1)],cellLoc='center',bbox=[0,-.44,1,.23])
        table.auto_set_font_size(False);table.set_fontsize(8.5)
        for (row,col),cell in table.get_celld().items():
            cell.set_edgecolor('#dddddd')
            if row>0:cell.get_text().set_color(colors[row-1])
        ax.text(0,-.49,'Table: drafted / players in each bin. Dash: no players.',transform=ax.transAxes,fontsize=10)
    fig.legend(handles,[x+' SD' for x in labels],loc='upper left',bbox_to_anchor=(.08,.902),ncol=3,frameon=False,fontsize=13)
    notes=[
        'Purple 3.0–3.5 SD series omitted from this view only; earlier four-band figures remain available. Peer scores and bin boundaries are unchanged.',
        'Shared 0–60% y-axis. Upward arrows mark 95% interval limits above the display; full intervals remain in the saved counts.',
        'Lines connect observed proportions, not fitted curves. Hollow markers: fewer than 10 players. Small horizontal offsets separate intervals.',
        'Whiskers: pointwise 95% Wilson intervals, without teammate-cluster or follow-up correction. Empty bins remain gaps.',
        'Right panel removes all 2024–2025 final-season players regardless of outcome. Earlier final seasons do not guarantee complete follow-up.',
        'Zero means no recorded selection through 2025, not lifetime nonselection. Own bands are lower-inclusive / upper-exclusive; peer winsorization is unchanged.'
    ]
    for i,line in enumerate(notes):fig.text(.085,.125-i*.021,line,fontsize=10)
    for ext in ['png','svg']:fig.savefig(OUT/f'{prefix}_overlay.{ext}',dpi=175)
    plt.close(fig)
    for cohort,sub in [('Full',members),('Earlier',earlier)]:
        t=counts[counts.cohort.eq(cohort)]
        assert t.n.sum()==len(sub) and t.drafts.sum()==sub.Y_draft.sum()
    pd.testing.assert_frame_equal(counts,prior.loc[prior.own_band.isin(labels)])
    assert all(sha(Path(p))==v for p,v in protected.items())
    meta={'date':'2026-12-11','change':'Presentation only: omit purple 3–3.5 band; retain three saved series; common y-axis 0–0.6',
        'n_peer_bins':nb,'own_bands':labels,'source_sha256':{str(p):sha(p) for p in [source,summary_path,member_source]},
        'same_bin_counts_rates_intervals_verified':True,'peer_scores_and_boundaries_unchanged':True,
        'display_only_offsets':offsets,'ymax':ymax,'upper_intervals_beyond_display':counts.loc[counts.ci_high.gt(ymax),['cohort','own_band','bin','n','drafts','ci_high']].to_dict('records'),
        'interval_display':'Up arrows at 60%; original untruncated limits in counts CSV',
        'followup':'Recorded selections through 2025. Earlier panel excludes every 2024/2025 final season regardless of outcome; not a censoring correction.',
        'full_players':len(members),'full_drafts':int(members.Y_draft.sum()),'earlier_players':len(earlier),'earlier_drafts':int(earlier.Y_draft.sum()),
        'preservation_verified':True,'preserved_sha256':protected,'manuscript_changed':False}
    (OUT/f'{prefix}_provenance.json').write_text(json.dumps(meta,indent=2)+'\n')
    print(f'EW{nb}: verified unchanged counts, rates and uncertainty; {len(meta["upper_intervals_beyond_display"])} upper intervals marked with arrows.')
assert all(sha(Path(p))==v for p,v in protected.items())
print('PASS: all existing plots and data preserved.')

