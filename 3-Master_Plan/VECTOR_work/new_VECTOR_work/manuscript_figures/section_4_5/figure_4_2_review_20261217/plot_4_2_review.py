"""Review alternatives for Figure 4-2. Run alongside the original CSV and JSON.
Recreates the nine-player SCORE and SELECT illustration from the source inputs.
The split view limits which score lines appear, never who can be selected.
"""
import csv
import json
import math
from pathlib import Path
from itertools import combinations
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.lines import Line2D
from matplotlib import font_manager

out = Path(__file__).resolve().parent
src = out.parent
with (src / 'illustrative_population.csv').open() as f:
    rows = list(csv.DictReader(f))
cfg = json.loads((src / 'illustration_settings.json').read_text())
A = {int(r['person'][1:]): float(r['performance_A']) for r in rows}
G = {int(r['person'][1:]): int(r['group']) for r in rows}
V = {i: 1/(1+math.exp(-cfg['gamma']*(a-cfg['theta']))) for i,a in A.items()}
C = {j: sum(V[i] for i in A if G[i]==j)/list(G.values()).count(j) for j in set(G.values())}
for r in rows:
    i = int(r['person'][1:])
    assert abs(C[G[i]]-float(r['roster_pressure_C']))<1e-12
    assert abs(V[i]-float(r['competitive_relevance_v']))<1e-12
lo,hi = cfg['lambda_range']
assert (lo, hi, cfg['K'], len(A))==(0,2,3,9)
def score(i,x):
    return A[i] - x*C[G[i]]
def selected(x):
    return set(sorted(A, key=lambda i:(-score(i,x),i))[:cfg['K']])
def meeting(i,h):
    return (A[i]-A[h])/(C[G[i]]-C[G[h]])
t1,t2 = meeting(2,7),meeting(1,4)
events = sorted({lo,hi} | {meeting(i,h) for i,h in combinations(A,2)
    if G[i]!=G[h] and lo<meeting(i,h)<hi})
runs = [(a,b,selected((a+b)/2)) for a,b in zip(events,events[1:])]
assert len(runs)==len(cfg['winner_sets'])
for (a,b,ids),rec in zip(runs,cfg['winner_sets']):
    assert all(abs(p-q)<1e-11 for p,q in zip([a,b],rec['lambda_interval']))
    assert {f'P{i}' for i in ids} == set(rec['winners'])
assert all(ids==({1,2,4} if b<=t1 else {1,4,7}) for a,b,ids in runs)
assert round(t1,3)==.336 and round(t2,3)==.617
print('Exact crossings and all original selection intervals verified.',t1,t2)
print([(i,round(score(i,lo),3),round(score(i,hi),3)) for i in A])

font='Verdana' if any(f.name=='Verdana' for f in font_manager.fontManager.ttflist) else 'DejaVu Sans'
ink,muted,grid='#192A38','#465A69','#DBE2E7'
pal={1:'#1C609D',2:'#AC4D02',3:'#087253'}
color=lambda i:pal[G[i]]
mpl.rcParams.update({'font.family':font,'font.size':8.6,'text.color':ink,'axes.labelcolor':ink,
 'xtick.color':muted,'ytick.color':muted,'axes.edgecolor':grid,'svg.fonttype':'path',
 'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,
 'axes.spines.bottom':False,'lines.solid_capstyle':'butt','savefig.facecolor':'white'})
L,R=.162,.838
W=R-L
def txt(fig,x,y,s,sz=8.5,weight='normal',ha='left',c=ink,**kw):
    return fig.text(x,y,s,fontsize=sz,weight=weight,ha=ha,va='center',color=c,**kw)
def guide(ax):
    ax.set_xlim(lo,hi)
    ax.set_xticks([]);ax.set_yticks([])
    for x in [0,.5,1,1.5,2]:
        ax.axvline(x,color=grid,lw=.6,zorder=0,clip_on=False)
def simple_axis(ax, name=False):
    ax.set_xticks([0,.5,1,1.5,2],['0','0.5','1.0','1.5','2.0'])
    ax.tick_params(axis='x',length=2.5,width=.65,pad=2,labelsize=8)
    if name:
        ax.set_xlabel('Penalty strength λ',labelpad=3.4,fontsize=9.2)
def apart(ax,people,x,distance):
    ys={i:score(i,x) for i in people}
    order=sorted(people,key=ys.get)
    blocks=[]
    for i in order:
        blocks.append([i])
        while len(blocks)>1:
            a,b=blocks[-2:]
            first=lambda g:sum(ys[n] for n in g)/len(g)-(len(g)-1)*distance/2
            if first(a)+len(a)*distance<=first(b): break
            blocks[-2:]=[a+b]
    for g in blocks:
        center=sum(ys[i] for i in g)/len(g)
        for k,i in enumerate(g): ys[i]=center+(k-(len(g)-1)/2)*distance
    return ys
def score_plot(fig,y,height,people,ylim,marks):
    ax=fig.add_axes([L,y,W,height])
    guide(ax)
    ax.set_ylim(ylim)
    for k in range(-3,7):
        v=k*.5
        if ylim[0]<v<ylim[1]:
            ax.axhline(v,color='#E9EDF0',lw=.5,zorder=0)
    for i in people:
        c=color(i)
        for a,b,ids in [(lo,t1,selected(lo)),(t1,hi,selected(hi))] if i in [2,7] else [(lo,hi,selected(lo))]:
            win=i in ids
            ax.plot([a,b],[score(i,a),score(i,b)],color=c,lw=2.25 if win else 1.25,
                    ls='-' if win else (0,(3.7,2.2)),zorder=3 if win else 2)
        ax.scatter([lo,hi],[score(i,lo),score(i,hi)],s=10,color=c,lw=0,clip_on=False,zorder=5)
    for x,sgn in [(lo,-1),(hi,1)]:
        ys=apart(ax,people,x,(ylim[1]-ylim[0])*(11/(height*fig.get_figheight()*72)))
        for i,v in ys.items():
            c=color(i)
            ax.plot([x,x+sgn*.051],[score(i,x),v],color=c,lw=.75,clip_on=False)
            ax.text(x+sgn*.063,v,'P'+str(i),ha='right' if x==lo else 'left',va='center',
                    fontsize=8.4,weight='bold',color=c,clip_on=False)
            ax.text(x+sgn*.19,v,f'{score(i,x):.2f}'.replace('-','−'),ha='right' if x==lo else 'left',
                    fontsize=8.0,color=ink,va='center',clip_on=False)
    for i,h,x,tx,ty in marks:
        v=score(i,x)
        ax.plot([x,x],[ylim[0],v],color=muted,ls=(0,(2,2)),lw=.75)
        ax.annotate(f'λ ≈ {x:.3f}',xy=(x,v),xytext=(tx,ty),fontsize=8.4,va='center',ha='center',
                    bbox=dict(facecolor='white',edgecolor='none',pad=.45),
                    arrowprops=dict(arrowstyle='-',lw=.8,color=ink,shrinkB=3.2))
        ax.scatter([x],[v],s=33,facecolor='white',edgecolor=ink,lw=1.2,zorder=7)
    return ax
def selection(fig):
    y0,ht=.085,.254
    ax=fig.add_axes([L,y0,W,ht])
    ax.set_xlim(lo,hi);ax.set_ylim(8.5,-.5)
    ax.set_yticks([])
    for i in A:
        y=i-1
        ax.add_patch(Rectangle((lo,y-.345),hi-lo,.69,fc='#E8EDF0',ec='none'))
        for a,b in [(lo,t1),(t1,hi)]:
            if i in selected((a+b)/2):
                ax.add_patch(Rectangle((a,y-.345),b-a,.69,fc=color(i),ec='none'))
        ax.text(-.06,y,'P'+str(i),va='center',ha='right',fontsize=8.4,weight='bold',color=color(i))
        ax.text(-.19,y,f'{A[i]:.2f}'.replace('-','−'),va='center',ha='right',fontsize=8.0,color=ink)
    txt(fig,.085,.354,'Score at λ = 0',7.6,ha='center',c=muted)
    for x in (t1,t2):
        ax.axvline(x,color='white',lw=1.45)
        ax.axvline(x,color=ink,lw=.72,ls=(0,(2.5,2.8)))
        ax.text(x,-.64,f'{x:.3f}',ha='center',va='bottom',fontsize=7.6,color=muted)
    simple_axis(ax,True)
    txt(fig,.012,.392,'B   SELECT',9.3,'bold')
    txt(fig,.183,.392,'Who receives the three places?',9.3,'bold')
    for yy,lab,clr in [(.298,'Selected',ink),(.234,'Outside',muted),(.208,'top three',muted)]:
        txt(fig,.865,yy,lab,7.7,c=clr)
    for j in [1,2,3]:
        fig.add_artist(Rectangle((.865+.027*(j-1),.319),.023,.011,transform=fig.transFigure,fc=pal[j],ec='none'))
    fig.add_artist(Rectangle((.865,.256),.077,.011,transform=fig.transFigure,fc='#E8EDF0',ec='none'))
def render(split):
    fig=plt.figure(figsize=(6.5,6.30),facecolor='white')
    txt(fig,.012,.973,'A   SCORE',9.3,'bold')
    txt(fig,.183,.973,'How do selection scores change as λ increases?',9.3,'bold')
    for j,x in enumerate([.016,.346,.676],1):
        fig.add_artist(Rectangle((x,.924),.021,.017,transform=fig.transFigure,fc=pal[j],ec='none'))
        txt(fig,x+.034,.933,f'Group {j}    C = {C[j]:.3f}',8,c=pal[j])
    for x,sty,lw,label in [(.217,'-',2.25,'In the top three'),(.526,(0,(3.7,2.2)),1.25,'Outside the top three')]:
        fig.add_artist(Line2D([x,x+.054],[.896,.896],transform=fig.transFigure,lw=lw,color=ink,ls=sty))
        txt(fig,x+.066,.896,label,7.8)
    txt(fig,.085,.854,'Score at λ = 0',7.6,ha='center',c=muted)
    txt(fig,.912,.854,'Score at λ = 2',7.6,ha='center',c=muted)
    if split:
        txt(fig,.5,.854,'P7 replaces P2 in third place',8.8,'bold','center')
        ax1=score_plot(fig,.67,.155,[2,7],(.26,2.76),[(2,7,t1,.775,2.43) ])
        txt(fig,.5,.637,'P4 overtakes P1 and both advance',8.8,'bold','center')
        ax2=score_plot(fig,.454,.155,[1,4],(.26,2.76),[(1,4,t2,1.07,2.425) ])
        simple_axis(ax2)
    else:
        txt(fig,.5,.854,'All nine individuals',8.4,'bold','center')
        ax=score_plot(fig,.454,.376,list(A),(-1.72,3.45),
            [(2,7,t1,.27,3.15),(1,4,t2,.965,2.93) ])
        simple_axis(ax)
    selection(fig)
    stem='Fig_4-2_'+('paired' if split else 'all_nine')
    fig.savefig(out/(stem+'.png'),dpi=420)
    fig.savefig(out/(stem+'.svg'))
    if (out.parents[2]/'scratch_tmp').is_dir():
        fig.savefig(out.parents[2]/'scratch_tmp'/(stem+'_preview.png'),dpi=165)
    plt.close(fig)
if __name__=='__main__':
    render(True)
    render(False)

