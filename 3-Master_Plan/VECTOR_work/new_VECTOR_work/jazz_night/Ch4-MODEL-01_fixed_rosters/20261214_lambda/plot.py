from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import MaxNLocator, PercentFormatter

out=Path(__file__).parent
d=pd.read_csv(out/"bin_results.csv")
meta=json.loads((out/"settings.json").read_text())
fig,axes=plt.subplots(2,2,figsize=(13.3,8.5),sharex='col',sharey='row',
                      gridspec_kw={'height_ratios':[2.1,1]})
fig.subplots_adjust(top=.78,bottom=.19,left=.09,right=.98,wspace=.13,hspace=.19)
fig.suptitle("Draft selection at fixed own performance",x=.09,ha="left",y=.975,fontsize=22,fontweight="bold")
fig.text(.09,.905,"Observed 2009–2021 basketball rosters  ·  615 places among 22,795 candidates  ·  12,000 paired selections per setting",fontsize=12)
colors=["#445168","#00766c","#b84715"]
styles=['--','-.','-']
def armline(ax,x,mid,lo,hi,arm):
    ax.fill_between(x,lo,hi,color=colors[arm],alpha=.20,zorder=2)
    ax.plot(x,mid,linestyle=styles[arm],lw=2.1,color=colors[arm],marker=['s','^','o'][arm],ms=4,zorder=3)

for col,(band,band_data) in enumerate(d.groupby("own_band",sort=True)):
    ax,dx=axes[:,col]
    obs=band_data[band_data['lambda']==0].sort_values('bin'); x=obs.bin.to_numpy()
    ax.set_title(f"Own scoring {band} above season mean   ·   n = {obs.n.sum():,}",fontsize=13,fontweight="bold",loc="left",pad=10)
    ax.errorbar(x-.08,obs.rate*100,yerr=[100*(obs.rate-obs.ci_low),100*(obs.ci_high-obs.rate)],fmt='o',ms=5,color="#191919",mfc="white",mew=1.2,capsize=3,lw=1.2,zorder=4)
    for arm,(a,p) in enumerate(band_data.groupby("lambda",sort=True)):
        armline(ax,x,100*p.modeled,100*p.modeled_mc_low,100*p.modeled_mc_high,arm)
        if a:
            armline(dx,x,100*p.paired_change,100*p.paired_change_mc_low,100*p.paired_change_mc_high,arm)
    dx.axhline(0,c=colors[0],ls="--",lw=1.1)
    dx.set_xticks(x, [f"{k}\n{y}/{n}" for k,y,n in zip(x,obs.drafts,obs.n)],fontsize=9)
    dx.set_xlabel("Peer bin, weakest (1) to strongest (8)\nObserved picks / players",fontsize=10,labelpad=7)
    for panel in (ax,dx):
        panel.spines[['right','top']].set_visible(False)
        panel.grid(axis="y",color="#dddddd",lw=.7,zorder=0)
        panel.set_xlim(.55,8.45)
    ax.set_ylim(0, 5 * np.ceil(100 * max(d.ci_high.max(), d.modeled_mc_high.max()) / 5))
axes[0,0].set_ylabel("Selected (%)")
axes[1,0].set_ylabel("Change from λ = 0\n(percentage points)")
axes[0,0].yaxis.set_major_formatter(PercentFormatter(100,decimals=0))
axes[1,0].yaxis.set_major_locator(MaxNLocator(nbins=5))
handles=[Line2D([],[],color='#191919',marker='o',mfc='white',ls='none',label='Observed draft share · 95% Wilson interval')]
handles += [Line2D([],[],ls=s,color=c,lw=2,label=f"Modeled λ = {a:g}") for s,c,a in zip(styles,colors,meta['lambda_values'])]
fig.legend(handles=handles,loc='upper left',bbox_to_anchor=(.08,.891),ncol=4,frameon=False,fontsize=11)
fig.text(.09,.062,"Peer bins use the saved leave-one-out mean. Selection scores use shared full-roster pressure. Shading shows pointwise 95% Monte Carlo intervals",fontsize=10)
fig.text(.09,.039,"for mean modeled shares (top) and paired changes (bottom). Some intervals are narrower than the lines. Both columns use the same vertical scales.",fontsize=10)
fig.savefig(out/"fixed_roster_lambda_EW8.png",dpi=175,facecolor='white')
