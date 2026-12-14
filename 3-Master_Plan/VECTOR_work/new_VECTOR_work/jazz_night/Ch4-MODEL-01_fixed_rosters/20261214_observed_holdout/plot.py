from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
out=Path(__file__).resolve().parent
src=pd.read_csv(out.parent/"20261214_lambda/candidate_inputs.csv.gz")
edges=src[src.season.between(2009,2013)].perf.quantile([.2,.4,.6,.8]).to_numpy()
d=pd.read_csv(out/"heldout_predictions.csv.gz").query("season<=2020").copy()
d["fifth"]=np.digitize(d.perf,edges)+1
q=d.groupby("fifth").agg(n=("outcome","size"),picks=("outcome","sum"),observed=("outcome","mean"),own=("p_own","mean"))
q.to_csv(out/"own_performance_fifths.csv")
print(q)
print('constant score:',np.mean((235/7423-d.outcome)**2))
print(pd.read_csv(out/"cohort_scores.csv")[["season","model","n","picks","forecast_places","brier"]].round(6).to_string(index=False))
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,5.1))
fig.subplots_adjust(top=.78,bottom=.26,left=.07,right=.98,wspace=.42)
fig.text(.07,.94,"Does roster information improve prediction for later players?",fontsize=18,weight="bold")
fig.text(.07,.875,"Final observed seasons 2018–2020   ·   4,961 players   ·   150 recorded NBA draft selections",fontsize=11)
a.plot(q.index,q.observed*100,"o-",label="Observed",color="#213d60")
a.plot(q.index,q.own*100,"s--",label="Predicted from own scoring",color="#bf5823")
a.set_xticks(q.index,[f"{i}\n({n:,})" for i,n in zip(q.index,q.n)])
a.set_ylabel("Draft share (%)")
a.set_xlabel("Fifths of own scoring rate, low to high\nHeld-out player count in parentheses")
a.legend(frameon=False,fontsize=9)
a.set_title("Own-performance benchmark",fontsize=12)
rows=pd.read_csv(out/"heldout_scores.csv").query("scope=='primary'").set_index("model")
for y,(key,label) in enumerate([("penalty","Roster penalty"),("signed","Roster coefficient, either sign"),("peer_mean","Average teammate scoring")]):
    row=rows.loc[key]
    b.errorbar(row.brier_gain*1000,y,xerr=[[1000*(row.brier_gain-row.lo)],[1000*(row.hi-row.brier_gain)]],color="#176f78",fmt="o",capsize=4)
b.set_yticks([0,1,2],["Penalty","Either sign","Peer mean"]);b.set_ylim(2.7,-.7)
b.axvline(0,color="#7d7d7d",ls="--",lw=1)
b.set_xlabel("Brier score gain × 1,000\nPositive favors adding roster information")
b.set_title("Added predictive value over own scoring",fontsize=12)
for ax in (a,b):
    ax.spines[["top","right"]].set_visible(False);ax.set_axisbelow(True);ax.grid(axis="y" if ax==a else "x",color="#e4e7e8")
fig.text(.07,.055,"Cutpoints and coefficients came from 2009–2013. Whiskers are 95% team-bootstrap intervals conditional on the fitted models.",fontsize=9)
fig.savefig(out/"heldout_comparison.png",dpi=180)
