"""Plot paired exits per draft and net selection changes per 100 players."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

out = Path(__file__).resolve().parent
data = pd.read_csv(out/"peer_bins.csv")
fig, axes = plt.subplots(2, 2, figsize=(12, 8.0), sharex="col", sharey="row")
fig.subplots_adjust(left=.10,right=.98,top=.78,bottom=.205,hspace=.23,wspace=.10)
fig.text(.10,.956,"Who loses a place when roster pressure counts?",fontsize=21,weight="bold")
fig.text(.10,.915,"Same 22,795 candidates and rosters in each replay. Only the number of places available changes across colors.",fontsize=11)
bins = np.arange(1,9)
for col, (band, group) in enumerate(data.groupby("band", sort=False)):
    axes[0,col].set_title(f"Own scoring performance   {band}",fontsize=13,pad=11)
    for k, color, marker, dx in [(308,"#176f78","o",-.075),(615,"#b65b17","s",0),(1230,"#70459c","^",.075)]:
        arm = group[group.K==k].sort_values("peer_bin")
        for r,key in enumerate(["lost_places","net_change_pp"]):
            ax = axes[r,col]
            y = arm[key].to_numpy()
            ax.errorbar(bins+dx,y,yerr=np.array([y-arm[key+"_lo"],arm[key+"_hi"]-y]),
                        marker=marker,ms=4.5,color=color,lw=1.7,elinewidth=1,capsize=2.5,label=f"{k:,} places")
    axes[1,col].axhline(0,color="#596167",lw=.9)
    ns = group[group.K==615].sort_values("peer_bin").n
    axes[1,col].set_xticks(bins,[f"{b}\n{n:,}" for b,n in zip(bins,ns)])
    axes[1,col].set_xlabel("Peer bin (1 weakest → 8 strongest)\nPlayers in bin shown beneath bin number",fontsize=10)
    for ax in axes[:,col]:
        ax.set_axisbelow(True)
        ax.grid(axis="y",color="#dce1e3",lw=.65)
        ax.spines[["right","top"]].set_visible(False)
axes[0,0].set_ylim(bottom=0)
axes[0,0].set_ylabel("Players losing a place\n(mean per replay)")
axes[1,0].set_ylabel("Net change in selection rate\n(percentage points)")
handles,labels=axes[0,0].get_legend_handles_labels()
fig.legend(handles,labels,loc="upper left",bbox_to_anchor=(.093,.893),frameon=False,ncol=3)
fig.text(.1,.062,"Top counts players selected without pressure who lose their place with pressure. Bottom includes players who gain a place.",fontsize=10)
fig.text(.1,.037,"Whiskers give pointwise 95% Monte Carlo intervals for the paired means over 12,000 replays. Many fit inside the markers.",fontsize=10)
fig.savefig(out/"capacity_losses_EW8.png",dpi=180,facecolor="white")
