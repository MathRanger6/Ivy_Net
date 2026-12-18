"""Draft share against the adjustment alone. Run after score.py, via sports_net."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter, MultipleLocator
from matplotlib.lines import Line2D

root=Path(__file__).resolve().parent
d=pd.read_csv(root/'MBB_player_scores.csv',float_precision='round_trip')
d['X_adjustment']=-(d.C_j-(d.A_i-d.C_LOO_raw))
x=d.X_adjustment
assert len(d)==d.athlete_id.nunique()==22795 and d.Y_draft.sum()==615
assert np.isfinite(x).all()
np.testing.assert_allclose(x,-d.C_j_minus_gap,atol=1e-12,rtol=0)
np.testing.assert_allclose(x,d.S_i-d.A_i,atol=1e-12,rtol=0)
ink='#172f4c';muted='#445e73';blue='#246f9f';gray='#dfe7ed';orange='#a54a12'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'axes.spines.top':False,'axes.spines.right':False,
 'axes.spines.left':False,'axes.spines.bottom':False,'text.color':ink,'axes.labelcolor':ink,
 'xtick.color':muted,'ytick.color':muted,'xtick.major.size':0,'ytick.major.size':0})
formula=r'$-\left[C_j-\left(A_i-C_{\mathrm{LOO},i}\right)\right]$'
for method in ('Q16','EW16'):
    q=method=='Q16'
    if q:
        b=((x.rank(method='first')-1)*16//len(x)).astype(int)+1
    else:
        edges=np.linspace(x.min(),x.max(),17)
        b=pd.cut(x,edges,include_lowest=True,labels=False)+1
    d['X_'+method]=b
    r=d.groupby('X_'+method).agg(players=('Y_draft','size'),drafted=('Y_draft','sum'),minimum=('X_adjustment','min'),median=('X_adjustment','median'),maximum=('X_adjustment','max')).reindex(range(1,17)).rename_axis('bin').reset_index()
    for col in ['players','drafted']:r[col]=r[col].fillna(0).astype(int)
    assert r.players.sum()==22795 and r.drafted.sum()==615
    if q: assert r.players.max()-r.players.min()<=1
    n=r.players.replace(0,np.nan);p=r.drafted/n;z=1.95996398454
    m=(p+z*z/(2*n))/(1+z*z/n);h=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
    r['draft_share']=p;r['low']=(m-h).clip(lower=0);r['high']=(m+h).clip(upper=1)
    if not q:r['left']=edges[:-1];r['right']=edges[1:]
    r.to_csv(root/f'adjustment_{method}.csv',index=False)
    print(method);print(r[['players','drafted','median','draft_share']].tail(6).round(5))
    f=plt.figure(figsize=(12.4,7.6))
    f.text(.066,.91,'NBA draft rate by relative performance minus roster pressure',fontsize=19.5,weight='bold')
    f.text(.067,.855,'2009–2021    /    22,795 players    /    615 recorded selections    /    '+('16 equal-count groups' if q else '16 equal-width intervals')+'    /    θ = 0, γ = 2',fontsize=12,color=muted)
    ax=f.add_axes([.105,.255,.848,.51])
    ax.set_axisbelow(True);ax.grid(axis='y',color=gray)
    ax.set_ylabel('Observed share drafted',labelpad=13,size=13)
    ax.axhline(0,color='#94a8b6',lw=.95)
    ax.axvline(0,ls=(0,(4,4)),color='#78909f',lw=1.35,zorder=1)
    ax.tick_params(pad=8)
    ax.set_xlabel(formula,labelpad=10,fontsize=16)
    ax.yaxis.set_major_formatter(PercentFormatter(xmax=1,decimals=0))
    if q:
        xx=r['median'].to_numpy()
        ax.set_xlim(-2.6,2.18); ax.set_ylim(-.004,.18)
        ax.xaxis.set_major_locator(MultipleLocator(.5));ax.yaxis.set_major_locator(MultipleLocator(.02))
        ax.plot(xx,p,lw=2.25,color=blue,zorder=2)
        ax.vlines(xx,r.low,r.high,color=ink,lw=1.35,zorder=3)
        for end in (r.low,r.high):ax.hlines(end,xx-.032,xx+.032,color=ink,lw=1.35)
        ax.scatter(xx,p,s=59,color=blue,edgecolors='white',linewidth=1.1,zorder=4)
        for i in [12,13,14,15]:
            ax.annotate(f'{p[i]:.2%}',(xx[i],r.high[i]),xytext=(0,8),textcoords='offset points',ha='center',weight='bold',fontsize=11.5)
        ax.text(.025,.905,'Each dot represents 1,424 or 1,425 players.',fontsize=12,weight='bold',transform=ax.transAxes)
        ax.text(.025,.823,'Its horizontal position is the group median.\nWhiskers show 95% Wilson intervals.',va='top',linespacing=1.5,fontsize=11.5,transform=ax.transAxes,color=muted)
        footer="All players are included. The final group spans %.2f to %.2f and contains %d draft selections."%(r.minimum[15],r.maximum[15],r.drafted[15])
    else:
        ax.set_xlim(edges[0],edges[-1]);ax.set_ylim(0,.9)
        ax.xaxis.set_major_locator(MultipleLocator(1));ax.yaxis.set_major_locator(MultipleLocator(.1))
        for i,row in r.iterrows():
            mid=(edges[i]+edges[i+1])/2
            if row.players:
                ax.bar(mid,p[i],width=np.diff(edges)[0]*.92,color=blue if row.players>=30 else orange,zorder=2)
                ax.vlines(mid,row.low,row.high,color=ink,lw=1.3)
                ax.hlines([row.low,row.high],mid-.07,mid+.07,color=ink,lw=1.3)
            ax.text(mid,(row.high+.025) if row.players else .04,f'{int(row.players):,}' if row.players else 'Empty',ha='center',size=10.5)
        ax.text(.024,.9,'Labels give player counts. Whiskers show 95% Wilson intervals.',transform=ax.transAxes,color=muted)
        footer='The last interval contains one player. Treat the far-right rates with caution. Orange indicates fewer than 30 players.'
    f.text(.067,.095,'The player’s standardized scoring rate minus the mean of his teammates’ rates, less the full team’s roster pressure.',size=11,color=ink)
    f.text(.067,.052,footer,size=10.6,color=muted)
    f.savefig(root/f'adjustment_{method}.png',dpi=160,facecolor='white')
    plt.close(f)
d.to_csv(root/'MBB_player_adjustments.csv',index=False)
