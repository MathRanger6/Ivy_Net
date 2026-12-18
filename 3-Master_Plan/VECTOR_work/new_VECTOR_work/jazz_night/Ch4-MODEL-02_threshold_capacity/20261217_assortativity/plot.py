from run import *
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from matplotlib.lines import Line2D
import csv
def readrows(name):
    with open(out/name) as f:return list(csv.DictReader(f))
rows=readrows('results.csv')
tests=readrows('endpoint_tests.csv')
def line(t,k,label):
    return np.array([float(r[label]) for r in rows if float(r['temperature'])==t and int(r['K'])==k])
def idx(t,k,rule):
    row=next(r for r in tests if float(r['temperature'])==t and int(r['K'])==k and r['rule']==rule)
    return np.flatnonzero(ALPHA==float(row['interior_a']))[0]
H=line(0,81,'H')
navy='#192f4d'; teal='#007b71'; amber='#b74e1b'; gray='#516377'; violet='#6450ae'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11.5,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False,'axes.labelcolor':navy,'xtick.color':gray,'ytick.color':gray,'text.color':navy,'axes.titlecolor':navy,'axes.titleweight':'bold','xtick.major.size':0,'ytick.major.size':0,'axes.titlepad':10})
def style(ax,ylim):
    ax.grid(axis='y',color='#dce5e8',lw=.8)
    ax.set_axisbelow(True)
    ax.set(xlim=(.065,1.01),ylim=ylim,xticks=[.083,.2,.4,.6,.8,1])
    ax.set_xticklabels(['.08','.20','.40','.60','.80','1.00'])
    ax.tick_params(pad=6)
def header(f,title,sub):
    f.text(.07,.94,title,fontsize=19,weight='bold')
    f.text(.07,.89,sub,fontsize=12,color=gray)
def end(f,name,n1,n2):
    f.text(.07,.065,n1,fontsize=10.5,color=gray)
    f.text(.07,.028,n2,fontsize=10.5,color=gray)
    f.savefig(out/name,dpi=165,facecolor='white')
    plt.close(f)
def legend(f,hd):
    f.legend(handles=hd,loc='upper center',bbox_to_anchor=(.51,.866),frameon=False,ncol=len(hd),handlelength=2.6,columnspacing=2)
f,ax=plt.subplots(1,2,figsize=(13,6.4))
f.subplots_adjust(left=.075,right=.97,bottom=.225,top=.73,wspace=.24)
header(f,'Does roster pressure change the most winners at intermediate sorting?', '81 places among 3,000 people  •  250 teams of 12  •  Fixed threshold at the population median  •  600 independent check trials')
hd=[]
for a in ax:
    a.set_xlabel('Realized sorting  ($H_{\\mathrm{sort}}$)',labelpad=10)
style(ax[0],(0,16.5)); ax[0].yaxis.set_major_formatter(PercentFormatter(100,decimals=0))
ax[0].set_title('Share of places changing hands',loc='left')
style(ax[1],(-4,235))
ax[1].set_title('Other team ranges covering a person’s performance',loc='left',fontsize=12.5)
for t,c,name in [(0,teal,'Highest scores win'),(.7,amber,'Weighted draws (temperature 0.7)')]:
    y=line(t,81,'median');i=idx(t,81,'median')
    ax[0].fill_between(H,line(t,81,'median_lo'),line(t,81,'median_hi'),color=c,alpha=.2)
    hd.append(ax[0].plot(H,y,'o-',lw=2.3,ms=4,color=c,label=name)[0])
    ax[0].plot(H[i],y[i],'o',ms=10,mec='white',mew=1.4,color=c)
    ax[0].annotate(f'{y[i]:.1f}%',(H[i],y[i]),xytext=(0,11),textcoords='offset points',color=c,ha='center',weight='bold')
    ax[1].plot(H,line(t,81,'margin_other'),'o-',lw=2.3,ms=4,color=c)
hd.append(ax[1].plot(H,line(0,81,'all_other'),'--',color=navy,lw=2,label='All candidates (overlap only)')[0])
legend(f,hd)
end(f,'sorting_and_overlap.png','Left   Large dots mark the interior settings picked in advance on 600 search trials. Shading gives pointwise 95% intervals for check means.','Right   Colored lines follow the 20 people around the last place before pressure. The dashed line averages over everyone. Maximum = 249.')
f,axes=plt.subplots(2,2,figsize=(12.6,8.8),sharex=True,sharey=True)
f.subplots_adjust(left=.085,right=.969,bottom=.158,top=.762,wspace=.093,hspace=.29)
header(f,'What changes if we let the threshold move?', 'Top row holds θ at the median. Bottom row uses the threshold chosen separately for each setting on the search trials.')
hd=[]
upper=max(max(line(t,k,'optimized').max() for k in [1500,600,81,30]) for t in TEMP)
for g,r in enumerate(['median','optimized']):
    for j,t in enumerate(TEMP):
        ax=axes[g,j]
        style(ax,(-.4,upper*1.075))
        ax.set_title(['Highest scores','Weighted draws'][j]+'   /   '+['fixed θ','θ chosen for each setting'][g],loc='left',fontsize=13)
        ax.yaxis.set_major_formatter(PercentFormatter(100,decimals=0))
        if not j:ax.set_ylabel('Share replaced')
        if g:ax.set_xlabel('Realized sorting  ($H_{\\mathrm{sort}}$)',labelpad=6)
        for k,c in [(1500,navy),(600,violet),(81,teal),(30,amber)]:
            hd.append(ax.plot(H,line(t,k,r),'o-',ms=3.5,lw=2.2,color=c,label=f'{k/N*100:g}% ({k:,} places)')[0])
legend(f,hd[:4])
end(f,'capacity_comparison.png','Each curve shows the same 600 fresh trials. The lower row uses the threshold with the greatest average replacement share in 600 prior trials.','A sorting index near 0.08 corresponds to random assignment here. At the right edge, teams occupy disjoint ranges of performance.')
