from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
import pandas as pd

out=Path(__file__).resolve().parent
df=pd.read_csv(out/"summary.csv")
designs=["Synthetic, 20%","Synthetic, 2.7%","Basketball inputs, 2.7%"]
fig,(left,right)=plt.subplots(1,2,figsize=(11.8,5.4),sharey=True)
fig.subplots_adjust(left=.215,right=.96,top=.72,bottom=.20,wspace=.22)
fig.text(.03,.93,"Can an unordered list of winners reveal roster pressure?",fontsize=20,weight="bold")
fig.text(.03,.865,"22,795 candidates per selection  ·  200 independent training selections per setting  ·  All winners simulated",fontsize=11)
for truth,offset,color,marker,label in [(0,-.12,"#22697a","o","True penalty = 0"),(1,.12,"#ad4c24","s","True penalty = 1")]:
    g=df[df.truth==truth].set_index("design").loc[designs]
    y=np.arange(3)+offset
    for ax,key,lo,hi in [(left,"median_lambda","lambda_p10","lambda_p90"),(right,"detect_rate","detect_lo","detect_hi")]:
        v=g[key].to_numpy()
        ax.errorbar(v,y,xerr=[np.maximum(0,v-g[lo]),np.maximum(0,g[hi]-v)],color=color,
                    marker=marker,ls="none",capsize=3,ms=7,lw=2,label=label)
for ax in (left,right):
    ax.set_yticks(np.arange(3),["Manufactured rosters\n20% selected","Same manufactured rosters\n2.7% selected","Basketball scoring & rosters\n2.7% selected"])
    ax.set_ylim(2.5,-.5)
    ax.grid(axis="x",color="#e2e4e6",lw=.7)
    ax.spines[["top","right","left"]].set_visible(False)
    ax.tick_params(axis="y",length=0)
left.set_title("Estimated pressure penalty (λ)",fontsize=13)
right.set_title("Selections detecting positive pressure",fontsize=13)
left.set_xlabel("Median and middle 80% of fitted values")
right.set_xlabel("Detection rate and 95% simulation interval")
right.xaxis.set_major_formatter(PercentFormatter(1))
right.set_xlim(-.025,1.025)
for v in (0,1):
    left.axvline(v,color="#7c7c7c",lw=.8,ls="--")
fig.legend(*left.get_legend_handles_labels(),ncol=2,loc="upper left",bbox_to_anchor=(.026,.843),frameon=False)
fig.text(.03,.045,"A detection with true λ = 0 is a false alarm. The fit estimated both temperature and the pressure penalty from winner identities.",fontsize=10)
fig.savefig(out/"synthetic_recovery.png",dpi=180)
