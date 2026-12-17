"""Draw the prespecified recovery table and the exploratory paired diagnostic."""
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import pandas as pd
import numpy as np
out=Path(__file__).resolve().parent
def fmt(n,places=1):
    return str(Decimal(str(round(float(n),7))).quantize(Decimal(1).scaleb(-places),rounding=ROUND_HALF_UP))+'%'
ink='#132d40'; grey='#415d6a';blue='#285b86';teal='#006e6c';rust='#943e1a'
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':ink,'axes.labelcolor':ink,'axes.edgecolor':grey,'xtick.color':grey,'ytick.color':ink})
def start(title,subtitle,kicker,height):
    fig=plt.figure(figsize=(11.8,height),facecolor='white')
    fig.text(.049,.944,kicker,fontsize=10.3,weight='bold',color=teal)
    fig.text(.049,.862,title,fontsize=20.5,weight='bold')
    fig.text(.049,.800,subtitle,fontsize=12.3,color=grey)
    return fig
d=pd.read_csv(out/'confusion_counts.csv',index_col=0,keep_default_na=False)
fig=start("Can we tell which rule selected the 615 players?",
          "22,795 actual college players  ·  2,000 simulated drafts per rule  ·  One list of winners per attempt",
          "CHAPTER 4     /     BASKETBALL     /     SYNTHETIC RECOVERY                                            01    THREE RULES",7.35)
ax=fig.add_axes([.04,.279,.92,.468])
ax.set(xlim=(-1,3),ylim=(0,3.61));ax.axis('off')
ax.text(-.96,3.32,"Rule used to simulate",color=grey,weight="bold",fontsize=11,va='center')
for j,n in enumerate(['No signal detected','Full group favored','LOO favored']):
    ax.text(j+.5,3.32,n,ha='center',va='center',weight='bold',size=12.5)
for i,(key,n,t) in enumerate([('none','No pressure','Own performance only'),('full','Full group','Player and teammates'),('loo','Leave-one-out (LOO)','Teammates only')]):
    y=2-i
    ax.text(-.96,y+.59,n,va='center',size=13.2,weight='bold')
    ax.text(-.96,y+.31,t,va='center',size=10.6,color=grey)
    for j,k in enumerate(['none','full','loo']):
        value=d.loc[key,k]; q=value/d.loc[key].sum()
        correct=i==j
        bg,fg,sub=(teal,'white','#d9f6f2') if correct else (('#edf1f4',ink,grey) if j==0 else ('#faede4',rust,'#75462b'))
        ax.add_patch(Rectangle((j+.012,y+.035),.976,.93,color=bg,lw=0))
        ax.text(j+.5,y+.605,fmt(q*100,2),ha='center',va='center',size=18.3,weight='bold',color=fg)
        ax.text(j+.5,y+.263,f'{value:,} drafts',ha='center',va='center',size=11.2,color=sub)
fig.text(.05,.213,"Read across each row. Teal marks the correct call. A missed signal can occur even when pressure is real.",size=11.25)
fig.text(.05,.146,"Among drafts where we detected pressure, how often did we name the right rule?",weight='bold',size=12.6)
tokens=[]
for i,k in enumerate(['full','loo']):
    n=d.loc[k,k];total=d.loc[k,'full']+d.loc[k,'loo']
    tokens.append(('Full group' if i==0 else 'LOO')+f'   {n:,} of {total:,}   ({fmt(100*n/total)})')
fig.text(.05,.094,'        •        '.join(tokens),size=12.5,color=teal,weight='bold')
fig.text(.05,.033,"Both pressure rules used λ = 1 and temperature 0.70. The detection cutoff targeted a 5% false alarm rate across both rules.",size=9.7,color=grey)
fig.savefig(out/'three_rule_recovery.png',dpi=175)
plt.close(fig)

fig=start("Fitting temperature makes the rules harder to tell apart",
    "Here the fitter knows pressure exists. It must choose between full-group and leave-one-out pressure.",
    "CHAPTER 4     /     BASKETBALL     /     FOLLOW-UP CHECK                                       02    TWO PRESSURE RULES",6.35)
p=pd.read_csv(out/'paired_changes.csv').query("truth=='equal_weight'").set_index('change')
ax=fig.add_axes([.314,.269,.603,.433])
ax.set_xlim(47,74); ax.set_ylim(-.6,3.56)
ax.set_xticks([50,55,60,65,70],[str(i)+'%' for i in [50,55,60,65,70]],fontsize=11)
ax.set_yticks(range(4),['Fit λ and temperature','Fit temperature only','Fit λ only','Both values supplied'],size=12)
ax.set_axisbelow(True); ax.grid(axis="x",lw=.85,color="#d8e3e8")
ax.axvline(50,color=grey,lw=1.2,dashes=(3,3))
ax.text(50,3.57,'Chance',va='bottom',ha='center',fontsize=10.3,color=grey)
ax.spines[:].set_visible(False);ax.tick_params(axis='both',length=0,pad=8)
for i,key in enumerate(['both','T','lambda','oracle']):
    r=p.loc[key];v=r.percent_or_pp
    color=rust if i<2 else teal
    ax.errorbar(v,i,xerr=[[v-r.mc_low],[r.mc_high-v]],fmt='o',lw=2.4,ms=9,mec='white',mew=1,color=color,zorder=3)
    ax.text(r.mc_high+.54,i,fmt(v),size=12.7,weight="bold",va="center",color=color,bbox=dict(fc='white',ec='none',pad=0.15))
ax.set_xlabel("Share of simulated drafts assigned to the correct pressure rule",fontsize=12.2,labelpad=11)
fig.text(.046,.086,"Each row uses the same 2,000 pairs of drafts. The two rules count equally. Tied fits receive half credit.",size=10.5,color=grey)
fig.text(.046,.037,"Lines show 95% simulation intervals accounting for pairing. The values supplied when fixed are λ = 1 and temperature = 0.70.",size=10.15,color=grey)
fig.savefig(out/'temperature_diagnostic.png',dpi=175)
plt.close(fig)

