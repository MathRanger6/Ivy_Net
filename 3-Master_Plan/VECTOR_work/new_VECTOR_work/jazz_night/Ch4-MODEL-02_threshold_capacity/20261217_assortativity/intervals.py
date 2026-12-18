"""Illustrate the first validation assignment at three sorting settings."""
from run import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.colors import Normalize
import csv
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False,
'axes.spines.left':False,'axes.spines.bottom':False,'axes.labelcolor':'#173355','xtick.color':'#536677','ytick.color':'#536677',
'text.color':'#173355','axes.titleweight':'bold','xtick.major.size':0,'ytick.major.size':0})
eps=np.random.default_rng([SEED,TRAIN]).normal(size=N)
geom=np.load('block_0600.npz')['roster'][0]
f,axes=plt.subplots(1,3,figsize=(13,6.5),sharey=True,sharex=True)
f.subplots_adjust(left=.075,right=.978,bottom=.255,top=.78,wspace=.11)
f.text(.064,.931,'How many teams could contain a player at the cutoff?',fontsize=20,weight='bold')
f.text(.064,.866,'One horizontal line per team, from its lowest to its highest performance. Teams are ordered by mean performance.',fontsize=12,color='#536677')
bound=(A[-81]+A[-82])/2
with open(out/'example_teams.csv','w',newline='') as handle:
    w=csv.writer(handle);w.writerow(['a','rank','low','mean','high','pressure','straddles_cutoff'])
    for i,(ax,a,label) in enumerate(zip(axes,[0,.60,1],['Random assignment','Intermediate sorting','Complete sorting'])):
        perf=A[np.argsort(a*A+np.sqrt(1-a*a)*eps)].reshape(B,M)
        perf=perf[np.argsort(perf.mean(1))]
        lo,hi=perf.min(1),perf.max(1)
        crosses=(lo<=bound)&(hi>=bound)
        colors=np.where(crosses,'#b84614','#126674')
        y=np.arange(B)+1
        lines=ax.hlines(y,lo,hi,color=colors,lw=.68,alpha=.88)
        if i==2: ax.scatter(perf.mean(1),y,s=3,color=colors,linewidth=0)
        ax.axvline(bound,ls='--',lw=1.4,color='#952e0b')
        ax.set_title(label,pad=15,fontsize=13)
        ax.set(xlim=(-3.8,3.8),ylim=(-4,B+6),xticks=[-3,-2,-1,0,1,2,3],yticks=[1,50,100,150,200,250])
        ax.grid(axis='x',color='#dbe5e8',alpha=.65)
        ax.set_axisbelow(True)
        ax.text(.5,-.16,('1 team spans the cutoff' if sum(crosses)==1 else f'{sum(crosses)} teams span the cutoff'),transform=ax.transAxes,ha='center',weight='bold',fontsize=11,color='#a23b14')
        for j in range(B):w.writerow([a,y[j],lo[j],perf[j].mean(),hi[j],expit(2*perf[j]).mean(),int(crosses[j])])
        print(a,sum(crosses),bound,perf.mean(1).var()/A.var())
        assert np.isclose(perf.mean(1).var()/A.var(),geom[np.where(ALPHA==a)[0][0],0])
axes[0].set_ylabel('Team rank by mean performance',labelpad=10)
f.text(.52,.106,'Individual performance (standard deviations)',ha='center',fontsize=12)
f.text(.064,.045,'Dashed line = boundary between 81st and 82nd on performance alone. Orange teams have members on both sides. One check trial.',fontsize=10.5,color='#536677')
f.savefig(out/'team_intervals.png',dpi=165)
