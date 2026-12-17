"""One graphic for the comparison of recorded outcomes, with the direction check separated."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

out=Path(__file__).resolve().parent
profile=pd.read_csv(out/"training_profile.csv")
pairs=pd.read_csv(out/"paired_scores.csv").query("scope=='primary' and reference=='own'").set_index("comparison")
scores=pd.read_csv(out/"heldout_scores.csv").query("scope=='primary'").set_index("model")
checks=pd.read_csv(out/"roster_checks.csv").set_index("scope")
assert checks.loc["primary","different"]==4961 and pairs.loc[["loo","full"],"changed"].sum()==0
assert np.all(pairs.loc[["loo_signed","full_signed"],"gain"]<0)
ink="#132d40"; grey="#425e6d"; blue="#295e91"; teal="#006e6c"; rust="#a3461e"; grid="#dce5e9"
plt.rcParams.update({"font.family":"DejaVu Sans","text.color":ink,"axes.labelcolor":ink,"axes.edgecolor":grey,
                    "xtick.color":grey,"ytick.color":grey,"font.size":11})
fig=plt.figure(figsize=(13,7.45),facecolor="white")
def text(x,y,s,size=11,c=ink,w="normal",**kw):
    fig.text(x,y,s,fontsize=size,color=c,weight=w,**kw)
text(.045,.942,"CHAPTER 4     /     MEN’S COLLEGE BASKETBALL     /     RECORDED NBA DRAFT OUTCOMES",10.3,teal,"bold")
text(.045,.865,"All three models agreed on each player’s draft probability",19.6,ink,"bold")
text(.045,.808,"Leaving each player out changed all 4,961 pressure values. Both roster models fitted a penalty of zero.",12.1,grey)
fig.add_artist(Line2D([.045,.96],[.771,.771],transform=fig.transFigure,color=grid))
text(.045,.712,"1    What the earlier seasons favored",14,ink,"bold")
text(.045,.665,"2009–2013    ·    7,423 players    ·    235 drafted",10.9,grey)
text(.539,.712,"2    Did forecasts improve for later players?",14,ink,"bold")
text(.539,.665,"2018–2020    ·    4,961 players    ·    150 drafted",10.9,grey)
a=fig.add_axes([.099,.298,.366,.310])
a.axvspan(0,2.2,color="#fbece2")
a.axvline(0,color=ink,ls=":",lw=1.4)
a.axhline(0,color=grey,lw=1)
for key,c,lab,ls in [("full",blue,"Full roster","-"),("loo",teal,"Teammates only (LOO)","--")]:
    v=profile.query("model==@key and penalty<=2")
    a.plot(v.penalty,v.loglik_gain,lw=2.55,linestyle=ls,label=lab,color=c)
    peak=v.loc[v.loglik_gain.idxmax()]
    a.scatter([peak.penalty],[peak.loglik_gain],s=35,color=c,zorder=4,ec="white",lw=.8)
a.scatter([0],[0],s=48,zorder=5,color=ink,ec="white")
a.annotate("Zero penalty",xy=(0,0),xytext=(-3.9,-6.8),arrowprops=dict(arrowstyle="->",color=grey,lw=1),
           color=ink,fontsize=10.4,weight="bold")
a.text(1.08,21,"Penalty",color=rust,weight="bold",fontsize=10,ha="center")
a.text(-4.8,23.5,"Bonus",color=grey,ha="center",weight="bold",fontsize=10)
a.set(xlim=(-10,2.2),ylim=(-16,26),xticks=np.arange(-10,2.01,2),yticks=[-10,0,10,20])
a.set_ylabel("Gain in training log likelihood",fontsize=10.6,labelpad=8)
a.set_xlabel("Roster penalty (λ)     ·     Higher curve means better fit",fontsize=10.6,labelpad=7)
a.legend(frameon=False,loc="lower left",fontsize=9.7,handlelength=2.2,borderaxespad=.3,labelspacing=.35)
a.set_axisbelow(True)
a.grid(axis="y",color=grid,lw=.8)
b=fig.add_axes([.685,.298,.263,.310])
b.axvline(0,color=ink,lw=1.2,ls=":")
b.axhline(1.50,color=grid,lw=1.2,xmin=-.54,xmax=1.02,clip_on=False)
for y,key,c in [(3,"full",blue),(2.22,"loo",teal),(.8,"full_signed",blue),(0,"loo_signed",teal)]:
    r=pairs.loc[key]
    x=r.gain*1000
    b.errorbar(x,y,xerr=None if r.lo==r.hi else [[1000*(r.gain-r.lo)],[1000*(r.hi-r.gain)]],
               fmt="o",ms=7.5,elinewidth=2,capsize=4,color=c,mec="white",mew=1.1)
    if x==0: b.text(.08,y,"Tie",color=c,va="center",weight="bold",fontsize=10)
b.set(ylim=(-.5,3.62),xlim=(-1.65,.58),xticks=[-1.5,-1,-.5,0,.5])
b.set_yticks([3,2.22,.8,0],["Full roster","Teammates only","Full roster","Teammates only"])
b.tick_params(axis="y",length=0,labelsize=10.5,pad=9)
b.text(-1.66,3.32,"Penalty only",weight="bold",fontsize=10.3,color=ink)
b.text(-1.66,1.12,"Either direction",weight="bold",fontsize=10.3,color=ink)
b.set_xlabel("Brier gain × 1,000    ·    Positive means better",labelpad=7,fontsize=10.6)
b.spines["left"].set_visible(False)
b.set_axisbelow(True)
b.grid(axis="x",color=grid,lw=.8)
for ax in (a,b):
    ax.spines[["top","right"]].set_visible(False)
    ax.tick_params(axis="x",labelsize=10)
fig.add_artist(Line2D([.045,.96],[.185,.185],transform=fig.transFigure,color=grid))
text(.045,.131,"We re-estimated temperature at each value of λ. A zero penalty leaves only the player’s scoring rate in the model.",11.2,ink,"bold")
text(.045,.081,"Brier gain measures the reduction in mean squared probability error relative to own scoring alone. Whiskers show 95% intervals",10.4,grey)
text(.045,.044,"from resampling schools with the models held fixed. The two penalty fits gave identical forecasts in every resample.",10.4,grey)
fig.savefig(out/"observed_loo_comparison.png",dpi=185)

