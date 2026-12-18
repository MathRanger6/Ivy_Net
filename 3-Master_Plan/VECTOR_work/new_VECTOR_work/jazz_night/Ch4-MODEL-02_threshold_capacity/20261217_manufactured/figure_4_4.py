"""Render the dissertation figure directly from the original threshold search results."""
from pathlib import Path
import csv
import os
base=Path(__file__).resolve().parent
os.environ.setdefault("MPLCONFIGDIR",str(base/".mplconfig"))
import matplotlib as mpl
mpl.use("Agg")
from matplotlib import pyplot as plt, font_manager
import numpy as np

def read(name):
    with (base/name).open(encoding="utf8") as f:
        return list(csv.DictReader(f))
summary=read("summary.csv")
curves=read("curves.csv")
def key(r):
    return r["assignment"],float(r["temperature"]),int(r["K"])
assert len(summary)==len({key(r) for r in summary})==36
# Confirm all 36 peaks and their near-peak ranges against the 121-point searches.
for r in summary:
    pairs=sorted((float(v["theta"]),float(v["search_pct"])) for v in curves if key(v)==key(r))
    x,y=np.array(pairs).T
    good=x[y>=.98*y.max()]
    assert len(x)==121 and np.allclose([x[y.argmax()],good[0],good[-1]],[float(r[c]) for c in ("theta","within_2pct_low","within_2pct_high")])

for suffix in (""," Bold"):
    path=Path("/System/Library/Fonts/Supplemental/Verdana"+suffix+".ttf")
    if path.is_file():font_manager.fontManager.addfont(path)
ink="#162f48"
mpl.rcParams.update({"font.family":["Verdana","DejaVu Sans"],"text.color":ink,"axes.labelcolor":ink,
                     "xtick.color":ink,"ytick.color":ink,"axes.spines.top":False,
                     "axes.spines.right":False,"axes.spines.left":False,"axes.spines.bottom":False,
                     "xtick.major.size":0,"ytick.major.size":0,"font.size":9})
fig,axes=plt.subplots(1,2,figsize=(6.5,3.40),sharey=True,dpi=180)
fig.subplots_adjust(left=.106,right=.988,bottom=.169,top=.808,wspace=.104)
for idx,(ax,t) in enumerate(zip(axes,[0.,.7])):
    ax.set_axisbelow(True)
    ax.set(ylim=(-.38,2.54),xlim=(-.36,8.36),yticks=np.arange(0,2.51,.5))
    ax.grid(axis='y',color="#d0d9e1",lw=.55)
    ax.axhline(0,color='#798c9f',lw=.8)
    ax.tick_params(axis='both',pad=4,labelsize=8.6)
    ax.set_title(["A. Deterministic selection","B. Stochastic selection  ($t_{\\mathrm{sel}}=0.7$)"][idx],fontsize=9.25,weight="bold",color=ink,pad=8)
    x=np.arange(9)
    for g,c,m,name in [('similar','#007965','o','Assortative assignment'),('random','#173b6a','s','Random assignment')]:
        rows=sorted([r for r in summary if key(r)[:2]==(g,t)],key=lambda r:-int(r["K"]))
        def col(field): return np.array([float(r[field]) for r in rows])
        assert np.allclose(col("capacity_pct"),[50,40,30,20,10,5,2.7,2,1])
        if idx==0 and g=='similar':benchmark=col('benchmark_theta')
        assert np.allclose(col('benchmark_theta'),benchmark)
        ax.fill_between(x,col("within_2pct_low"),col("within_2pct_high"),color=c,alpha=.132,lw=0)
        ax.plot(x,col("theta"),lw=1.55,marker=m,color=c,ms=4.6,mec='white',mew=.4,label=name,zorder=4)
    ax.plot(x,benchmark,color='#bd510e',lw=1.6,ls=(0,(4,2)),label='Benchmark quantile (1 − K/N)',zorder=3)
    ax.set_xticks(x,[f'{p:g}' for p in col('capacity_pct')])
    ax.set_xlabel("Share selected, K/N (%)",labelpad=6,fontsize=10)
axes[0].set_ylabel("Threshold θ (standard deviations)",fontsize=10,labelpad=6)
handles,labels=axes[0].get_legend_handles_labels()
fig.legend(handles,labels,ncol=3,loc='upper center',bbox_to_anchor=(.5,.987),frameon=False,handlelength=1.95,handletextpad=.5,columnspacing=1.45,borderaxespad=0,fontsize=8.45)
fig.canvas.draw()
bounds=fig.get_tightbbox(fig.canvas.get_renderer())
print('Figure bounds in inches',bounds.bounds)
assert bounds.x0>0 and bounds.y0>0 and bounds.x1<6.5 and bounds.y1<3.40
fig.savefig(base/"Figure_4-4_Threshold_and_Scarcity.png",dpi=600,facecolor="white")
fig.savefig(base/".mplconfig"/"figure44proof.png",dpi=180,facecolor="white")

