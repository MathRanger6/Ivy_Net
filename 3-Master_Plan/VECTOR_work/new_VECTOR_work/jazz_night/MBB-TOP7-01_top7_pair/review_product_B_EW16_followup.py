"""Presentation-only review copy of saved EW16 follow-up comparison."""
from pathlib import Path
import hashlib,os
OUT=Path(__file__).resolve().parent
os.environ.setdefault('MPLCONFIGDIR',str(OUT/'.matplotlib_cache'))
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
p=OUT/'product_B_z2_3_9_25_counts.csv'
old=OUT/'product_B_z2_3_9_25_EW16_followup_sensitivity.png'
before={f:hashlib.sha256(f.read_bytes()).hexdigest() for f in [p,old]}
d=pd.read_csv(p);d=d[d['mode'].eq('EW16')]
a=d[d.cohort.eq('B')].sort_values('bin').reset_index(drop=True)
b=d[d.cohort.eq('B_earlier')].sort_values('bin').reset_index(drop=True)
assert (a.n.sum(),a.drafts.sum(),b.n.sum(),b.drafts.sum())==(918,162,759,146)
assert np.array_equal(a[['edge_low','edge_high']],b[['edge_low','edge_high']])
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig,axes=plt.subplots(1,2,figsize=(18,9))
fig.subplots_adjust(left=.08,right=.98,bottom=.34,top=.77,wspace=.26)
fig.suptitle('2–3 SD own PPM: does excluding recent final seasons change the tail?',x=.08,ha='left',y=.965,fontsize=21)
fig.text(.08,.918,'16 equal-width peer bins. Recorded NBA draft selections through 2025 in both panels.',fontsize=13)
for ax,t,title,color in zip(axes,[a,b],['Full 2009–2025 college sample','Exclude 2024–2025 final-season players'],['#347da3','#397e72']):
    x=t.bin.to_numpy()
    bars=ax.bar(x,t.rate,width=.72,color=color,zorder=2)
    for bar,n in zip(bars,t.n):
        if n<30:bar.set_hatch('///');bar.set_edgecolor('#454545');bar.set_linewidth(.5)
    ax.errorbar(x,t.rate,yerr=np.vstack([t.rate-t.ci_low,t.ci_high-t.rate]),fmt='none',ecolor='#333333',capsize=2,elinewidth=1,zorder=3)
    for row in t.itertuples():ax.text(row.bin,row.ci_high+.012,f'{row.rate*100:.1f}',ha='center',fontsize=8)
    ax.axhline(t.drafts.sum()/t.n.sum(),color='#666666',ls='--',lw=1)
    ax.set_ylim(0,.6);ax.set_yticks(np.arange(0,.601,.1));ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
    ax.set_xlim(.4,16.6);ax.set_xticks(x);ax.grid(axis='y',alpha=.2);ax.set_axisbelow(True)
    ax.set_xlabel('LOO teammate performance bin (low → high)',labelpad=8);ax.set_ylabel('Proportion drafted through 2025')
    ax.set_title(title,loc='left',fontsize=15,pad=30)
    ax.text(0,1.035,f'{int(t.drafts.sum())} / {int(t.n.sum())} ({t.drafts.sum()/t.n.sum():.1%})',transform=ax.transAxes,fontsize=11)
    tab=ax.table(cellText=[t.n.astype(str),t.drafts.astype(str),t.recent_zero.astype(str)],rowLabels=['Players','Drafted','Recent Y=0'],cellLoc='center',bbox=[0,-.36,1,.18])
    tab.auto_set_font_size(False);tab.set_fontsize(8)
    for cell in tab.get_celld().values():cell.set_edgecolor('#dddddd')
notes=['Identical bin boundaries in both panels. Retained players keep their scores and bins; only the final-season inclusion rule changes.',
'Recent Y=0: final observed season 2024–2025, no recorded selection. The exclusion removes all 159 recent players, including 16 draftees.',
'Zero means no selection recorded through 2025, not lifetime nonselection. Earlier final seasons do not guarantee complete follow-up.',
'95% Wilson intervals; no clustering or follow-up correction. Hatching: n<30. Dashed line: sample rate. LOO: leave-one-out teammate mean.']
for i,line in enumerate(notes):fig.text(.08,.092-i*.022,line,fontsize=10)
for ext in ['png','svg']:fig.savefig(OUT/f'product_B_z2_3_9_25_EW16_followup_review.{ext}',dpi=175)
plt.close(fig)
assert all(hashlib.sha256(f.read_bytes()).hexdigest()==h for f,h in before.items())
print('Saved presentation-only review; original figure and all counts unchanged.')

