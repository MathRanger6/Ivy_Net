from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import PercentFormatter

out=Path(__file__).resolve().parent
d=pd.read_csv(out/"bin_results.csv")
colors=["#247b72","#364c85","#bd5726"]
lines=["-","--","-."]
markers=["o","s","^"]
fig,axes=plt.subplots(2,2,figsize=(12,9),sharey="col",sharex="col")
fig.subplots_adjust(left=.10,right=.97,bottom=.16,top=.78,hspace=.40,wspace=.16)
fig.text(.10,.945,"How the contender threshold changes pressure and selection",fontsize=20,weight="bold")
fig.text(.10,.907,"Fixed rosters   ·   λ = 1   ·   615 places among 22,795 players   ·   12,000 paired selections per threshold",fontsize=11)
handles=[]
for i,q in enumerate([80,90,98]):
    value=d.loc[d.percentile==q,"theta"].iloc[0]
    handles.append(Line2D([],[],color=colors[i],ls=lines[i],marker=markers[i],label=f"P{q} (θ = {value:.2f} SD)"))
handles.append(Line2D([],[],marker="o",mfc="white",color="black",linestyle="none",label="Observed draft share (95% Wilson)"))
fig.legend(handles=handles,loc="upper left",bbox_to_anchor=(.09,.891),ncol=4,frameon=False,fontsize=10)
for row,(band,data) in enumerate(d.groupby("own_band")):
    left,right=axes[row]
    obs=data[data.percentile==90]
    x=obs.bin.to_numpy()
    for i,(q,part) in enumerate(data.groupby("percentile")):
        for ax,y in [(left,part.pressure),(right,100*part.modeled)]:
            ax.plot(x,y,color=colors[i],linestyle=lines[i],marker=markers[i],ms=4,lw=2.1)
        right.fill_between(x,100*part.mc_low,100*part.mc_high,color=colors[i],alpha=.20)
    right.errorbar(x-.09,obs.rate*100,yerr=[100*(obs.rate-obs.ci_low),100*(obs.ci_high-obs.rate)],fmt="o",ms=4.5,mfc="white",color="#202020",lw=1.1,capsize=3,zorder=5)
    left.set_title(f"{band} scorers   ·   Mean roster pressure",loc="left",fontsize=13,weight="bold")
    right.set_title(f"{band} scorers   ·   Selection rate",loc="left",fontsize=13,weight="bold")
    left.set_ylabel("Mean competitive relevance (0–1)")
    right.yaxis.set_major_formatter(PercentFormatter(100,decimals=0))
    for ax in (left,right):
        ax.grid(axis="y",alpha=.23); ax.spines[["top","right"]].set_visible(False)
        ax.set_xticks(x); ax.tick_params(axis="x",labelbottom=True)
        ax.set_xlim(.55,8.45)
    right.set_xlabel("Observed picks / players:  "+"   ".join(f"{v}/{n}" for v,n in zip(obs.drafts,obs.n)),fontsize=8.3,labelpad=5)
axes[0,0].set_ylim(0,np.ceil(d.pressure.max()*10)/10)
axes[0,1].set_ylim(0,5*np.ceil(100*max(d.ci_high.max(),d.mc_high.max())/5))
fig.text(.10,.081,"Bins 1–8 run from weakest to strongest leave-one-out teammate performance. Each player contributes the shared pressure of his full team-season roster.",fontsize=9)
fig.text(.10,.055,"Pressure is fixed for each roster and threshold. Shading on selection curves gives pointwise 95% Monte Carlo intervals, often narrower than the lines.",fontsize=9)
fig.savefig(out/"pressure_selection_theta_EW8.png",dpi=175,bbox_inches="tight",pad_inches=.24)
