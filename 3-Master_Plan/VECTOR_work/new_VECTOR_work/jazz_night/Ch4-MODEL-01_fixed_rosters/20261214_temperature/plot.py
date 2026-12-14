"""Display absolute selection rates and paired roster-pressure effects."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

out = Path(__file__).resolve().parent
data = pd.read_csv(out / "peer_bins.csv")
bands = ["1–2 SD", "2–3 SD"]
temps = [0.25, 0.7, 2.5]
bins = np.arange(1, 9)
fig, axes = plt.subplots(2, 3, sharey="row", figsize=(12.8, 7.3))
fig.subplots_adjust(left=.09, right=.98, top=.78, bottom=.15, hspace=.48, wspace=.13)
fig.text(.09,.955,"How reliably does the higher score win a place?",fontsize=21,weight="bold")
fig.text(.09,.905,"Modeled selection among the same players, from weakest to strongest teammate scoring. Each replay awards 615 places.",fontsize=11)
for row,band in enumerate(bands):
    for col,(temp,level) in enumerate(zip(temps,["Low","Reference","High"])):
        ax = axes[row,col]
        group = data[(data.band==band)&(data.temperature==temp)].sort_values("peer_bin")
        for key, label, color, ls, mark in [
            ("no_pressure_pct","Own performance alone","#245976","--","o"),
            ("pressure_pct","Own performance with roster pressure","#ab4625","-","s")]:
            ax.fill_between(bins,group[key+"_lo"],group[key+"_hi"],color=color,alpha=.19)
            ax.plot(bins,group[key],ls,marker=mark,color=color,ms=4.3,lw=1.8,label=label)
        ax.set_xticks(bins,[f"{b}\n{n:,}" for b,n in zip(bins, group.n)])
        ax.set_axisbelow(True)
        ax.grid(axis="y",color="#dce1e3")
        ax.spines[["right","top"]].set_visible(False)
        if row==0:
            ax.set_title(f"{level} temperature  ·  {temp:g}",fontsize=13)
        if col==0:
            ax.set_ylabel(f"Own scoring {band}\nSelection rate (%)")
    axes[row,0].set_ylim(bottom=0)
fig.legend(*axes[0,0].get_legend_handles_labels(),loc="upper left",bbox_to_anchor=(.082,.895),ncol=2,frameon=False)
fig.text(.09,.058,"Below each panel: peer bin (1 weakest, 8 strongest), then player count. The vertical scale is shared across each row.",fontsize=10)
fig.text(.09,.030,"Shading gives pointwise 95% Monte Carlo intervals for mean selection rates over 12,000 paired replays.",fontsize=10)
fig.savefig(out/"selection_temperature_EW8.png",dpi=170)
plt.close(fig)

fig, axes = plt.subplots(1,2,figsize=(11,5.5),sharey=True)
fig.subplots_adjust(left=.10,right=.98,bottom=.2,top=.74,wspace=.1)
fig.text(.1,.94,"How much does counting roster pressure change selection?",fontsize=17,weight="bold")
for ax,band in zip(axes,bands):
    for temp,color,marker in zip(temps,["#176f78","#ab4625","#70459c"],["o","s","^"]):
        group = data[(data.temperature==temp)&(data.band==band)].sort_values("peer_bin")
        ax.plot(bins,group.net_change_pp,color=color,marker=marker,label=f"T = {temp:g}")
        ax.fill_between(bins,group.net_change_pp_lo,group.net_change_pp_hi,color=color,alpha=.2)
    ax.set_title(f"Own scoring {band}")
    ax.set_xlabel("Peer bin (1 weakest → 8 strongest)")
    ax.set_xticks(bins)
    ax.axhline(0,color="#858585",lw=.8)
    ax.grid(axis="y",color="#dce1e3")
    ax.spines[["right","top"]].set_visible(False)
axes[0].set_ylabel("With minus without pressure\n(percentage points)")
fig.legend(*axes[0].get_legend_handles_labels(),loc="upper left",bbox_to_anchor=(.09,.905),frameon=False,ncol=3)
fig.text(.10,.055,"Each difference compares the same draw at the same temperature. Shading gives pointwise 95% paired Monte Carlo intervals.",fontsize=9)
fig.savefig(out/"paired_temperature_effect_EW8.png",dpi=170)
