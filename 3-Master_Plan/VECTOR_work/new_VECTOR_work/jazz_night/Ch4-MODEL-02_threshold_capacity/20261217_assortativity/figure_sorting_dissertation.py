"""Draw the Chapter 4 two-panel sorting figure from the fixed-median, K=81 comparison."""
from pathlib import Path
import csv, json, os
base = Path(__file__).resolve().parent
work = base / ".mplconfig"
work.mkdir(exist_ok=True)
os.environ.setdefault("MPLCONFIGDIR", str(work))
import numpy as np
import matplotlib as mpl
mpl.use("Agg")
from matplotlib import pyplot as plt, font_manager
from scipy.stats import t as student
from PIL import Image

def rows(filename):
    with (base/filename).open(encoding="utf-8") as f:
        return [r for r in csv.DictReader(f) if int(r["K"])==81]

cfg = json.loads((base/"settings.json").read_text())
A=np.array(cfg["a"])
k=cfg["K"].index(81)
q=cfg["theta_grid"].index(0)
assert cfg["temperature"]==[0,.7] and cfg["search"]==600 and cfg["n_reps"]==1200
series=rows("results.csv")
tests=rows("endpoint_tests.csv")
# Recheck both panels against the saved trials, including the points chosen on the search half.
values, sorting, overlap = [], [], []
for j in range(0,1200,100):
    with np.load(base/f"block_{j:04d}.npz") as b:
        values.append(b["D"][:,:,:,k,q].astype(float)*100/81)
        if j>=600:
            sorting.append(b["roster"][:,:,[0,2]])
            overlap.append(b["local"][:,:,:,k,0])
v=np.concatenate(values)
H,all_teams=np.concatenate(sorting).mean(0).T
near=np.concatenate(overlap).mean(0)
assert len(H)==21 and np.all(np.diff(H)>0)
for suffix in (""," Bold"):
    path=Path("/System/Library/Fonts/Supplemental/Verdana"+suffix+".ttf")
    if path.exists():font_manager.fontManager.addfont(path)
ink="#162f48"
mpl.rcParams.update({"font.family":["Verdana","DejaVu Sans"],"text.color":ink,"axes.labelcolor":ink,
                     "xtick.color":ink,"ytick.color":ink,"axes.spines.top":False,
                     "axes.spines.right":False,"axes.spines.left":False,"axes.spines.bottom":False,
                     "xtick.major.size":0,"ytick.major.size":0,"font.size":9})
fig,axes=plt.subplots(1,2,figsize=(6.5,3.40),dpi=180)
fig.subplots_adjust(left=.097,right=.976,bottom=.178,top=.800,wspace=.345)
left,right=axes
for ax in axes:
    ax.set_axisbelow(True)
    ax.grid(axis="y",color="#d0d9e1",lw=.55)
    ax.axhline(0,color="#798c9f",lw=.8)
    ax.set_xlim(.059,1.023)
    ax.set_xticks([.08,.20,.40,.60,.80,1.00],[".08",".20",".40",".60",".80","1.00"])
    ax.tick_params(axis="both",pad=4,labelsize=8.5)
    ax.set_xlabel(r"Realized sorting, $H_{\mathrm{sort}}$",labelpad=6,fontsize=10)
left.set(ylim=(-.45,16.9),yticks=np.arange(0,17,2))
right.set(ylim=(-6,231),yticks=np.arange(0,201,50))
left.set_title("A. Effect of roster pressure",fontsize=9.25,weight="bold",color=ink,pad=8)
right.set_title("B. Performance range overlap",fontsize=9.25,weight="bold",color=ink,pad=8)
left.set_ylabel("Places changing hands (%)",fontsize=10,labelpad=6)
right.set_ylabel("Mean number of other teams",fontsize=10,labelpad=6)
for i,(temp,color,marker,label) in enumerate([(0.,"#007965","o","Deterministic selection"),(.7,"#bd510e","s",r"Stochastic selection ($t_{\mathrm{sel}}=0.7$)")]):
    sub=[r for r in series if float(r["temperature"])==temp]
    def col(s):return np.array([float(r[s]) for r in sub])
    test,=[r for r in tests if r["rule"]=="median" and float(r["temperature"])==temp]
    ix=1+v[:600,1:-1,i].mean(0).argmax()
    assert A[ix]==float(test["interior_a"])
    y=v[600:,:,i].mean(0)
    ci=student.ppf(.975,599)*v[600:,:,i].std(0,ddof=1)/np.sqrt(600)
    for s,d in [("H",H),("a",A),("all_other",all_teams),("margin_other",near[:,i]),("median",y),("median_lo",y-ci),("median_hi",y+ci)]:
        np.testing.assert_allclose(d,col(s),atol=1e-10,rtol=0)
    print(label, "verified",len(H),"settings, highlighted",H[ix],y[ix])
    left.fill_between(H,y-ci,y+ci,color=color,alpha=.22,lw=0)
    for ax,z in [(left,y),(right,near[:,i])]:
        ax.plot(H,z,lw=1.45,marker=marker,ms=3.3,mew=.32,mec="white",color=color,zorder=3,label=label)
    left.plot(H[ix],y[ix],marker=marker,ms=7,mec="white",mew=.85,color=color,zorder=5)
    left.annotate(f"{y[ix]:.1f}%",(H[ix],y[ix]),xytext=(0,6),textcoords="offset points",ha="center",va="bottom",fontsize=9,weight="bold",color=color)
right.plot(H,all_teams,lw=1.65,ls=(0,(4,2)),color="#115DDB",label="All players (B only)")
handles,labels=right.get_legend_handles_labels()
fig.legend(handles,labels,ncol=3,loc="upper center",bbox_to_anchor=(.5,.987),frameon=False,
           handlelength=1.95,handletextpad=.5,columnspacing=1.25,borderaxespad=0,fontsize=8.45)
fig.canvas.draw()
r=fig.canvas.get_renderer()
bounds=fig.get_tightbbox(r)
print("Bounds in inches",bounds.bounds)
fig.savefig(work/"proof.png",dpi=180,facecolor="white")
assert bounds.x0>0 and bounds.y0>0 and bounds.x1<6.5 and bounds.y1<3.4
out=base/"Ch4_Assortativity_and_Roster_Pressure.png"
fig.savefig(out,dpi=600,facecolor="white")
with Image.open(out) as png:
    print(out.name,png.size,png.info['dpi'])
    assert png.size==(3900,2040)
    png.verify()

