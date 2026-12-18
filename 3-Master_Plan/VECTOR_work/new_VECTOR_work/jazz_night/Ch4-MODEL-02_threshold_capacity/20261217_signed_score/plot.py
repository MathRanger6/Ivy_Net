"""Observed rates. Run after score.py in the same directory."""
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
OUT=Path(__file__).resolve().parent
navy='#172f4c'; muted='#485e72'; blue='#347da3'; ochre='#b45822'; grid='#dbe5ee'
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':navy,'axes.labelcolor':navy,'xtick.color':muted,'ytick.color':muted,
 'axes.spines.left':False,'axes.spines.right':False,'axes.spines.top':False,'axes.spines.bottom':False,
 'xtick.major.size':0,'ytick.major.size':0,'font.size':11})
def draw(col,kind):
    d=pd.read_csv(OUT/f'{col}_{kind}.csv')
    q=kind=='Q16'
    theta='0' if col=='S_i' else '1.438 (90th percentile)'
    f=plt.figure(figsize=(15,8.45))
    left=.099;right=.976
    f.text(.043,.923,'NBA draft rate by performance, roster pressure and relative standing',size=21,weight='bold')
    f.text(.044,.868,'Men’s college basketball   /   2009–2021     •     22,795 players     •     615 recorded selections     •     One final eligible season per player',color=muted,size=13)
    f.text(.044,.795,r'$S_i = A_i - \lambda\,[C_j - (A_i - C_{\mathrm{LOO},i})]$',fontsize=18)
    f.text(.456,.800,f'λ = 1     θ = {theta}     γ = 2',fontsize=13,color=muted)
    ax=f.add_axes([left,.321,right-left,.403])
    if q:
        x=d.bin.to_numpy(float); dx=1.; xt=np.arange(1,17)
        ax.set_xlim(.5,16.5)
        labels=[str(i) for i in xt]
    else:
        x=((d.left+d.right)/2).to_numpy(float); dx=d.right[0]-d.left[0]; xt=x
        ax.set_xlim(d.left.iloc[0],d.right.iloc[-1])
        labels=[f'{v:.2f}'.replace('-','−') for v in xt]
    ax.set_xticks(xt,labels)
    ymax=.20 if q else .90
    ax.set_ylim(0,ymax)
    ax.set_yticks(np.linspace(0,ymax,9 if q else 10))
    ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=1 if q else 0))
    ax.set_axisbelow(True);ax.grid(axis='y',color=grid,lw=.9)
    ax.axhline(0,color=muted,lw=1.5);ax.tick_params(pad=7)
    ax.set_ylabel('Observed share drafted',labelpad=12,size=13)
    for i,r in d.iterrows():
        xx=x[i]
        if r.n==0:
            ax.text(xx,.07*ymax,'Empty',fontsize=10,ha='center',color=muted)
            continue
        c=blue if r.n>=30 else ochre
        ax.bar(xx,r.rate,width=dx*.77,color=c,zorder=3)
        ax.vlines(xx,max(0,r.lo),r.hi,color=navy,zorder=4,lw=1.4)
        ax.hlines([max(0,r.lo),r.hi],xx-dx*.07,xx+dx*.07,color=navy,zorder=4,lw=1.4)
        v=('0%' if r.drafted==0 else (f'{100*r.rate:.2f}%' if q else f'{100*r.rate:.1f}%'))
        ax.text(xx,r.hi+.019*ymax,v,ha='center',va='bottom',size=10.6,weight='bold')
    f.text((left+right)/2,.244,'Score group     •     1 = lowest score, 16 = highest score     •     Equal player counts' if q else 'Selection score     •     Midpoints of 16 equal-width intervals',ha='center',size=12,weight='bold')
    for y,key,label in [(.187,'n','Players'),(.152,'drafted','Drafted')]:
        f.text(left-.004,y,label,weight='bold',ha='right',fontsize=10.5)
        for i,v in enumerate(d[key]):
            f.text(left+(i+.5)*(right-left)/16,y,f'{v:,}',ha='center',fontsize=10.5,color=muted if key=='n' else navy)
    f.text(.044,.089,'A is season points per minute standardized within season. Roster pressure includes the player. The teammate mean excludes him.',fontsize=11.4,color=muted)
    f.text(.044,.046,'Whiskers show pointwise 95% Wilson intervals. '+('The groups have 1,424 or 1,425 players each. Rates use recorded draft outcomes.' if q else 'Orange bars have fewer than 30 players. The final interval has one player. The preceding interval is empty.'),fontsize=11.4,color=muted)
    f.savefig(OUT/f'{col}_{kind}.png',dpi=174)
    plt.close(f)
draw('S_i','Q16');draw('S_i','EW16');draw('S_i_p90','Q16')
