"""Add declared Q16/EW16 sensitivity views; preserve every prior artifact."""
from pathlib import Path
import hashlib,json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
OUT=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
protected=list(OUT.glob('narrow_z2_3_HERO*'))+list(OUT.glob('narrow_z2_3_Q8*'))+list(OUT.glob('narrow_z2_3_fixed_vs_Q8*'))+[OUT/'narrow_z2_3_player_membership.csv.gz',OUT/'narrow_z2_3_provenance.json']
before={p.name:sha(p) for p in protected}
s=pd.read_csv(OUT/'narrow_z2_3_player_membership.csv.gz')
assert len(s)==s.athlete_id.nunique()==733 and s.Y_draft.sum()==135
assert s.perf.between(2,3).all() and s.poolq_loo.notna().all()
def wilson(k,n):
    if n==0:return np.nan,np.nan
    z=1.96;p=k/n;den=1+z*z/n
    m=(p+z*z/(2*n))/den;h=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return m-h,m+h
tables={};edge_sets={}
for mode in ['Q16','EW16']:
    if mode=='Q16':labels,edges=pd.qcut(s.poolq_loo,16,labels=False,retbins=True)
    else:
        edges=np.linspace(s.poolq_loo.min(),s.poolq_loo.max(),17)
        labels=pd.cut(s.poolq_loo,edges,labels=False,include_lowest=True)
    assert labels.notna().all()
    s[mode]=labels+1
    assert s.groupby('poolq_loo')[mode].nunique().max()==1
    t=s.groupby(mode).agg(n=('Y_draft','size'),drafts=('Y_draft','sum'),peer_mean=('poolq_loo','mean'),own_mean=('perf','mean')).reindex(range(1,17)).reset_index().rename(columns={mode:'bin'})
    t[['n','drafts']]=t[['n','drafts']].fillna(0).astype(int)
    t['edge_low']=edges[:-1];t['edge_high']=edges[1:];t['width']=np.diff(edges)
    t['rate']=t.drafts/t.n.replace(0,np.nan)
    t[['ci_low','ci_high']]=[wilson(k,n) for k,n in zip(t.drafts,t.n)]
    assert t.n.sum()==733 and t.drafts.sum()==135
    t.to_csv(OUT/f'narrow_z2_3_{mode}_counts.csv',index=False)
    tables[mode]=t;edge_sets[mode]=edges.tolist()
    print(mode);print(t[['bin','n','drafts','rate','ci_low','ci_high','edge_low','edge_high']].to_string(index=False))
assert tables['Q16'].n.min()==45 and tables['Q16'].n.max()==46
s.to_csv(OUT/'narrow_z2_3_Q16_EW16_membership.csv.gz',index=False)
old=pd.read_csv(OUT/'narrow_z2_3_HERO_counts.csv');q8=pd.read_csv(OUT/'narrow_z2_3_Q8_counts.csv')
all_tables=[old,q8,tables['Q16'],tables['EW16']]
ymax=max(.5,float(np.ceil((max(t.ci_high.max() for t in all_tables)+.02)*10)/10))
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
def panel(ax,t,title,subtitle,original=False):
    x=np.arange(1,len(t)+1)
    colors=(['#347da3']*4+['#c47b35']*7) if original else ['#347da3']*len(t)
    bars=ax.bar(x,t.rate,width=.72,color=colors,zorder=2)
    for bar,n in zip(bars,t.n):
        if 0<n<30:bar.set_hatch('///');bar.set_edgecolor('#454545');bar.set_linewidth(.5)
    ax.errorbar(x,t.rate,yerr=np.vstack([t.rate-t.ci_low,t.ci_high-t.rate]),fmt='none',ecolor='#333333',elinewidth=1,capsize=2,zorder=3)
    for i,row in zip(x,t.itertuples()):
        if row.n:ax.text(i,row.ci_high+.012,f'{row.rate*100:.1f}',ha='center',fontsize=8)
        else:ax.text(i,.02,'Empty',ha='center',rotation=90,fontsize=8)
    ax.axhline(135/733,color='#666666',ls='--',lw=1)
    ax.set_ylim(0,ymax);ax.set_yticks(np.arange(0,ymax+.001,.1));ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
    ax.set_xlim(.4,len(t)+.6);ax.set_xticks(x);ax.grid(axis='y',alpha=.2);ax.set_axisbelow(True)
    ax.set_ylabel('Observed ever-drafted proportion')
    ax.set_xlabel('LOO teammate performance bin (low → high)',labelpad=8)
    ax.set_title(title,loc='left',fontsize=15,pad=30)
    ax.text(0,1.035,subtitle,transform=ax.transAxes,fontsize=10)
    tab=ax.table(cellText=[[str(n) for n in t.n],[str(k) for k in t.drafts]],rowLabels=['Players','Drafted'],cellLoc='center',bbox=[0,-.32,1,.15])
    tab.auto_set_font_size(False);tab.set_fontsize(8)
    for cell in tab.get_celld().values():cell.set_edgecolor('#dddddd')
def footer(fig,left):
    fig.text(left,.085,'Labels above intervals: draft rates (%). Dashed line: 18.4%. Hatching: fewer than 30 players; empty bins have no estimated rate.',fontsize=10)
    fig.text(left,.061,'Intervals: pointwise 95% Wilson, no teammate-cluster adjustment. Same scores, outcomes, eligibility, and historical peer winsorization.',fontsize=10)
    fig.text(left,.037,'Quantile bins vary in score width; EW16 uses uniform score width. Bin-number axes are ordinal except for equal-width intervals.',fontsize=10)
    fig.text(left,.013,'2009–2021; all eligible colleges; final eligible observed season; >10 team games; ≥20 total player–team–season minutes; own PPM z = 2–3.',fontsize=10)
fig,axes=plt.subplots(2,2,figsize=(18,14))
fig.subplots_adjust(left=.065,right=.98,bottom=.23,top=.86,wspace=.23,hspace=.85)
fig.suptitle('Same 733 players: four ways to bin the peer environment',x=.065,ha='left',y=.975,fontsize=22)
fig.text(.065,.941,'135 ever drafted (18.4%) • own PPM z = 2–3 • only peer binning changes • all earlier versions preserved',fontsize=13)
panel(axes[0,0],old,'Original fixed intervals','4 wider lower intervals + 7 finer upper intervals',True)
panel(axes[0,1],q8,'8 quantile bins','91–92 players per bin; previously saved result')
panel(axes[1,0],tables['Q16'],'16 quantile bins','45–46 players per bin; equal peer scores stay together')
panel(axes[1,1],tables['EW16'],'16 equal-width bins',f'Each interval spans {np.diff(edge_sets["EW16"])[0]:.4f} peer-score z units')
footer(fig,.065)
for ext in ['png','svg']:fig.savefig(OUT/f'narrow_z2_3_four_binnings.{ext}',dpi=190)
plt.close(fig)
fig,axes=plt.subplots(1,2,figsize=(18,9));fig.subplots_adjust(left=.065,right=.98,bottom=.36,top=.76,wspace=.23)
fig.suptitle('Same 733 players: 16 quantile versus 16 equal-width peer bins',x=.065,ha='left',y=.96,fontsize=21)
fig.text(.065,.91,'Own PPM z = 2–3 • 135 ever drafted • same leave-one-out peer scores and outcomes',fontsize=13)
panel(axes[0],tables['Q16'],'16 quantile bins','45–46 players per bin; variable peer-score widths')
panel(axes[1],tables['EW16'],'16 equal-width bins',f'Uniform width: {np.diff(edge_sets["EW16"])[0]:.4f} peer-score z units')
footer(fig,.065)
for ext in ['png','svg']:fig.savefig(OUT/f'narrow_z2_3_Q16_vs_EW16.{ext}',dpi=220)
plt.close(fig)
assert all(sha(OUT/name)==h for name,h in before.items())
meta={'date':'2026-12-10','players':733,'drafted':135,'only_analytic_change':'Peer binning: Q16 and EW16 added','edges':edge_sets,'quantile_ties':'No splitting of tied scores; pandas.qcut','EW_range':'Minimum to maximum of the same saved winsorized peer scores in the 733-player band','interval_convention':'Right closed, lowest endpoint included','ymax':ymax,'preserved_files_sha256':before,'preservation_verified':True,'uncertainty':'Pointwise 95% Wilson z=1.96, no cluster adjustment','manuscript_changed':False,'new_tests_or_fits':False}
(OUT/'narrow_z2_3_Q16_EW16_provenance.json').write_text(json.dumps(meta,indent=2)+'\n')
print('PASS: all 733 players counted once in each display; all 135 outcomes retained; older artifacts unchanged. Common ymax:',ymax)
