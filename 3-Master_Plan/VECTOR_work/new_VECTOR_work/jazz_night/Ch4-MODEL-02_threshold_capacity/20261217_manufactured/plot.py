"""Visual guide to the search. See summary.csv for independent check results."""
from run import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from matplotlib.lines import Line2D
import csv
navy='#173355'; teal='#00786e'; gold='#ae511e'; grey='#536677'; gray='#687885'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11.5,'axes.spines.top':False,'axes.spines.right':False,
'axes.spines.left':False,'axes.spines.bottom':False,'axes.labelcolor':navy,'xtick.color':grey,'ytick.color':grey,
'text.color':navy,'axes.titleweight':'bold','axes.titlecolor':navy,'axes.titlepad':12,'xtick.major.size':0,'ytick.major.size':0})
with open(out/'summary.csv') as f:
    rows=list(csv.DictReader(f))
def series(g,t,col):
    r=[x for x in rows if x['assignment']==GROUPS[g] and float(x['temperature'])==TEMPS[t]]
    assert np.array_equal([int(x['K']) for x in r],K)
    return np.array([float(x[col]) for x in r])
def base(ax):
    ax.set_axisbelow(True)
    ax.grid(axis='y',color='#dce5e8',lw=.85)
    ax.tick_params(pad=7)
def header(f,title,sub):
    f.text(.065,.94,title,fontsize=20,weight='bold')
    f.text(.065,.886,sub,fontsize=12,color=grey)
def key(f,handles,y):
    f.legend(handles=handles,loc='upper center',bbox_to_anchor=(.51,y),frameon=False,ncol=len(handles),handlelength=2.4,columnspacing=2.1)
def finish(f,name,notes):
    for i,line in enumerate(notes): f.text(.065,.074-.036*i,line,color=grey,fontsize=10.5)
    f.savefig(out/name,dpi=170,facecolor='white')
    plt.close(f)
f,axes=plt.subplots(1,2,figsize=(13,6.55),sharey=True)
f.subplots_adjust(top=.71,bottom=.225,left=.084,right=.973,wspace=.09)
header(f,'Where does roster pressure change the most places?', 'The peak rises as places grow scarce when similar performers tend to share rosters. With random rosters it stays near the median.')
x=np.arange(len(K))
handles=[]
for t,ax in enumerate(axes):
    base(ax)
    ax.set_title(['Highest scores win','Weighted draws  ·  temperature 0.7'][t],loc='left',fontsize=14)
    ax.axhline(0,color='#aab8c2',lw=1.1)
    ax.set(ylim=(-.38,2.52),xlim=(-.32,8.32),yticks=np.arange(0,2.51,.5))
    ax.set_xticks(x,[f'{100*k/N:g}%' for k in K],fontsize=10.5)
    ax.set_xlabel('Share selected (K/N)   →   fewer places',labelpad=11)
    if not t: ax.set_ylabel('Threshold θ in performance standard deviations',labelpad=10,fontsize=11)
    for g,c,m in [(1,teal,'o'),(0,navy,'s')]:
        y=series(g,t,'theta')
        ax.fill_between(x,series(g,t,'within_2pct_low'),series(g,t,'within_2pct_high'),alpha=.115,color=c,lw=0)
        handles.append(ax.plot(x,y,lw=2.4,marker=m,ms=6,color=c,label=['Random rosters','Similar performers grouped'][g])[0])
    handles.append(ax.plot(x,Q,color=gold,lw=2,ls='--',label='Capacity rule (quantile 1 − K/N)')[0])
key(f,handles[:3],.859)
finish(f,'peak_threshold.png',[
'Dots locate the threshold that maximizes the mean share replaced in 1,500 trials. Shading shows thresholds within 2% of that peak.',
'Shading shows how flat each peak is. Each trial uses the same 3,000 manufactured people across all nine capacities, shown at equal spacing.'])
D=np.load(out/'replacements.npz')['D']
f,axes=plt.subplots(2,2,figsize=(12,8.6),sharex=True,sharey=True)
f.subplots_adjust(top=.762,bottom=.16,left=.087,right=.98,wspace=.09,hspace=.34)
header(f,'How much does the choice of threshold matter?', 'Each curve holds the number of places fixed and changes only θ. Dots mark the largest average fraction of places changing hands.')
handles=[]
for g in range(2):
    for t in range(2):
        ax=axes[g,t]; base(ax)
        ax.set_title(('Random rosters' if g==0 else 'Similar performers grouped')+'  ·  '+('highest scores' if t==0 else 'weighted draws'),loc='left',fontsize=12.6)
        ax.set(xlim=(-3,3),ylim=(0,22.5),yticks=range(0,21,5))
        ax.yaxis.set_major_formatter(PercentFormatter(100,decimals=0))
        if not t: ax.set_ylabel('Places replaced')
        if g: ax.set_xlabel('Threshold θ (standard deviations)',labelpad=9)
        for j,c in [(0,navy),(3,'#6e5ab0'),(6,teal),(8,gold)]:
            y=D[:TRAIN,g,t,j,:len(GRID)].mean(axis=0)*100/K[j]
            ix=y.argmax()
            handles.append(ax.plot(GRID,y,color=c,lw=2.1,label=f'{100*K[j]/N:g}%  ({K[j]:,} places)')[0])
            ax.plot(GRID[ix],y[ix],'o',color=c,ms=7,mec='white',mew=.8)
key(f,handles[:4],.866)
finish(f,'replacement_curves.png',[
'All panels use the same scale. A 10% replacement rate means 1 in 10 available places goes to a different person when pressure enters SCORE.',
'Means over 1,500 paired trials per point. Each team has 12 people. Penalty λ = 1, sharpness γ = 2. Weighted draws use temperature 0.7.'])
