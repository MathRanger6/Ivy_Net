"""Product B expanded college cohort, with explicit finite draft follow-up."""
from pathlib import Path
import os,json,hashlib
OUT=Path(__file__).resolve().parent
os.environ.setdefault('MPLCONFIGDIR',str(OUT/'.matplotlib_cache'))
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
ROOT=next(p for p in OUT.parents if (p/'datasets/mbb').is_dir())
PREFIX='product_B_z2_3_9_25'
EXT=ROOT/'datasets/mbb/draft_extension_2022_2025'
BFILE=EXT/'PASS_A_membership_q16_allt_min20_mg10_9_25_last_ps.csv.gz'
AFILE=OUT/'product_A_z2_3_membership.csv.gz'
LOOKUP=EXT/'athlete_id_draft_lookup_proposed_through_2025.csv'
PROV=ROOT/'3-Master_Plan/re_entry/HEROs_and_PASSes/pass_a/epoch_9_25/HERO_q16_allt_min20_mg10_9_25_last_ps_provenance.json'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
protected={str(p):sha(p) for p in OUT.iterdir() if p.suffix in ['.png','.svg','.csv','.gz','.json'] and not p.name.startswith(PREFIX)}
for p in [BFILE,AFILE,LOOKUP,PROV,OUT.parent/'04_canonical_naive/canonical_player_membership.csv.gz',ROOT/'datasets/mbb/athlete_id_draft_lookup.csv']:
    protected[str(p)]=sha(p)
full=pd.read_csv(BFILE); lu=pd.read_csv(LOOKUP); a=pd.read_csv(AFILE)
assert len(full)==full.athlete_id.nunique()==28355 and full.Y_draft.sum()==795
assert full.draft_followup_censored.equals((full.season.ge(2024)&full.Y_draft.eq(0)).astype(int))
assert full.draft_followup_censored.sum()==6056
assert full.Y_draft.equals(full.athlete_id.isin(lu.athlete_id).astype(int))
assert full.season.between(2009,2025).all()
assert full[['perf','poolq_loo','Y_draft']].notna().all().all()
assert len(a)==a.athlete_id.nunique()==733 and a.Y_through_2025.sum()==136
a['Y']=a.Y_through_2025;a['recent_zero']=0
b=full.loc[full.perf.ge(2)&full.perf.lt(3)].copy()
b['Y']=b.Y_draft;b['recent_zero']=b.draft_followup_censored
assert len(b)==918 and b.Y.sum()==162 and b.recent_zero.sum()==143
a['cohort']='A';b['cohort']='B'
low=min(a.poolq_loo.min(),b.poolq_loo.min());high=max(a.poolq_loo.max(),b.poolq_loo.max())
edges={};tables={};rebin={};names={'EW8':'8 equal-width bins','EW10':'10 equal-width bins','EW16':'16 equal-width bins','Q8':'8 quantile bins','Q16':'16 quantile bins','Fixed11':'Original 4 wide + 7 finer intervals'}
oldmeta=json.loads((OUT/'product_A_z2_3_provenance.json').read_text())
def wilson(k,n):
    if not n:return np.nan,np.nan
    z=1.96;p=k/n;d=1+z*z/n;m=(p+z*z/(2*n))/d;h=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return m-h,m+h
def count(s,mode,edge):
    nbin=len(edge)-1
    t=s.groupby(mode).agg(n=('athlete_id','size'),drafts=('Y','sum'),recent_zero=('recent_zero','sum'),own_mean=('perf','mean'),peer_mean=('poolq_loo','mean')).reindex(range(1,nbin+1)).reset_index().rename(columns={mode:'bin'})
    t[['n','drafts','recent_zero']]=t[['n','drafts','recent_zero']].fillna(0).astype(int)
    t['rate']=t.drafts/t.n.replace(0,np.nan)
    t[['ci_low','ci_high']]=[wilson(k,n) for k,n in zip(t.drafts,t.n)]
    t['edge_low']=edge[:-1];t['edge_high']=edge[1:];t['mode']=mode
    t['other_no_selection']=t.n-t.drafts-t.recent_zero
    assert t.n.sum()==len(s) and t.drafts.sum()==s.Y.sum() and t.recent_zero.sum()==s.recent_zero.sum()
    return t
for mode in names:
    for s,label in [(a,'A'),(b,'B')]:
        if mode.startswith('EW'):edge=np.linspace(low,high,int(mode[2:])+1);bins=pd.cut(s.poolq_loo,edge,labels=False,include_lowest=True)+1
        elif mode.startswith('Q'):bins,edge=pd.qcut(s.poolq_loo,int(mode[1:]),labels=False,retbins=True);bins=bins+1
        else:
            edge=np.array(oldmeta['edges']['Fixed11']);edge[0]=low;edge[-1]=high
            bins=pd.cut(s.poolq_loo,edge,labels=False,include_lowest=True)+1
        assert bins.notna().all()
        if label=='A':rebin[mode]=int((s[mode].to_numpy()!=bins.to_numpy()).sum())
        s[mode]=bins.astype(int);edges[f'{label}_{mode}']=edge.tolist()
        t=count(s,mode,edge);t['cohort']=label;tables[(label,mode)]=t
earlier=b.loc[b.season.le(2023)].copy();earlier['cohort']='B_earlier'
assert len(earlier)==759 and earlier.Y.sum()==146
for mode in names:
    t=count(earlier,mode,np.array(edges[f'B_{mode}']));t['cohort']='B_earlier';tables[('B_earlier',mode)]=t
counts=pd.concat(tables.values(),ignore_index=True)
counts.to_csv(OUT/f'{PREFIX}_counts.csv',index=False)
pd.concat([a,b],ignore_index=True).to_csv(OUT/f'{PREFIX}_membership.csv.gz',index=False)
# Cohort transitions: same people may now have a later season and a different own-performance band.
ids_a=set(a.athlete_id);ids_b=set(b.athlete_id)
joined=a[['athlete_id','season','team_id','perf','poolq_loo','Y']].merge(full[['athlete_id','season','team_id','perf','poolq_loo','Y_draft']],on='athlete_id',how='outer',suffixes=('_A','_B'),indicator=True)
joined=joined.loc[joined.athlete_id.isin(ids_a|ids_b)].copy()
joined['in_A_band']=joined.athlete_id.isin(ids_a);joined['in_B_band']=joined.athlete_id.isin(ids_b)
joined.to_csv(OUT/f'{PREFIX}_band_transitions.csv',index=False)
byyear=b.groupby('season').agg(n=('athlete_id','size'),drafts=('Y','sum'),recent_zero=('recent_zero','sum')).reset_index()
byyear['rate']=byyear.drafts/byyear.n
byyear.to_csv(OUT/f'{PREFIX}_followup_by_season.csv',index=False)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
ymax=max(.55,float(np.ceil((counts.ci_high.max()+.03)*20)/20))
def panel(ax,label,mode):
    t=tables[(label,mode)];x=np.arange(1,len(t)+1)
    color={'A':'#81919e','B':'#347da3','B_earlier':'#397e72'}[label]
    bars=ax.bar(x,t.rate,width=.72,color=color,zorder=2)
    for bar,n in zip(bars,t.n):
        if 0<n<30:bar.set_hatch('///');bar.set_edgecolor('#454545');bar.set_linewidth(.5)
    ax.errorbar(x,t.rate,yerr=np.vstack([t.rate-t.ci_low,t.ci_high-t.rate]),fmt='none',ecolor='#333333',capsize=2,elinewidth=1,zorder=3)
    for i,row in zip(x,t.itertuples()):
        if row.n:ax.text(i,row.ci_high+.012,f'{row.rate*100:.1f}',ha='center',fontsize=8)
        else:ax.text(i,.015,'Empty',ha='center',fontsize=8,rotation=90)
    ax.axhline(t.drafts.sum()/t.n.sum(),ls='--',lw=1,color='#666666')
    ax.set_ylim(0,ymax);ax.set_yticks(np.arange(0,ymax+.001,.1));ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
    ax.set_xlim(.4,len(t)+.6);ax.set_xticks(x);ax.grid(axis='y',alpha=.2);ax.set_axisbelow(True)
    ax.set_xlabel('LOO teammate performance bin (low → high)',labelpad=8)
    ax.set_ylabel('Proportion drafted through 2025')
    labeltext={'A':'College sample 2009–2021','B':'College sample 2009–2025','B_earlier':'Expanded sample: last season ≤2023'}[label]
    ax.set_title(labeltext,loc='left',fontsize=15,pad=30)
    ax.text(0,1.035,f'{int(t.drafts.sum())} / {int(t.n.sum())} ({t.drafts.sum()/t.n.sum():.1%})',transform=ax.transAxes,fontsize=11)
    tab=ax.table(cellText=[t.n.astype(str),t.drafts.astype(str),t.recent_zero.astype(str)],rowLabels=['Players','Drafted','Recent Y=0'],cellLoc='center',bbox=[0,-.36,1,.18])
    tab.auto_set_font_size(False);tab.set_fontsize(8)
    for cell in tab.get_celld().values():cell.set_edgecolor('#dddddd')
def figure(mode,labels,suffix,sensitivity=False):
    fig,axes=plt.subplots(1,2,figsize=(18,9))
    fig.subplots_adjust(left=.08,right=.98,bottom=.34,top=.77,wspace=.26)
    fig.suptitle(('Follow-up sensitivity: 2–3 SD own performance' if sensitivity else 'Expanded college sample: 2–3 SD own performance'),x=.08,ha='left',y=.965,fontsize=22)
    fig.text(.08,.918,names[mode]+'. Recorded NBA selections through 2025 in both panels.',fontsize=13)
    for ax,label in zip(axes,labels):panel(ax,label,mode)
    bin_note=('Separate quantiles within each cohort: bin numbers represent relative position, not identical score intervals.' if mode.startswith('Q') else 'Identical score boundaries in both panels; saved peer scores retained. Baseline rebinned only for this comparison.')
    notes=[bin_note,
    'Recent Y=0: last observed season 2024–2025, no recorded selection. Retained in the full sample; eligibility is not verified.',
    ('Sensitivity removes all 159 recent-season players, including 16 draftees. It does not certify lifetime outcomes for the rest.' if sensitivity else 'Finite follow-up: zero means no selection recorded through 2025, not lifetime nonselection. No outcome-based exclusions.'),
    '95% Wilson intervals describe observed proportions; no clustering or follow-up correction. Hatching: n<30. LOO: leave-one-out mean.']
    for i,line in enumerate(notes):fig.text(.08,.092-i*.022,line,fontsize=10)
    for ext in ['png','svg']:fig.savefig(OUT/f'{PREFIX}_{suffix}.{ext}',dpi=175)
    plt.close(fig)
for mode in names:figure(mode,['A','B'],mode)
for mode in ['EW8','EW10','EW16']:figure(mode,['B','B_earlier'],f'{mode}_followup_sensitivity',True)
assert all(sha(Path(p))==h for p,h in protected.items())
meta={'date':'2026-12-11','product':'B expanded college sample, compared with Product A outcomes through 2025','full_B':{'players':28355,'drafted':795,'recent_zero':6056},'band_A':{'players':733,'drafted':136},'band_B':{'players':918,'drafted':162,'recent_zero':143,'recent_zero_fraction':143/918},'sensitivity':{'rule':'Retain B final observed season <=2023 independently of Y; scores and B bins unchanged','players':759,'drafted':146,'excluded_players':159,'excluded_drafted':16,'not_a_fixed_followup_horizon':True},'transitions':{'common':len(ids_a&ids_b),'A_only':len(ids_a-ids_b),'B_only':len(ids_b-ids_a)},'edges':edges,'A_rebinned_rows':rebin,'boundary_policy':'EW uses pooled A/B band score range; fixed11 keeps interior cuts and widens outer endpoints; quantiles recomputed per cohort','ymax':ymax,'followup_flag':'season>=2024 & Y==0, not verified eligibility or actual censor times','zero_definition':'No recorded draft selection through 2025','uncertainty':'pointwise 95% Wilson, no clustering or follow-up correction','performance':'Source membership within-season PPM z; band 2<=perf<3; no additional own-score transformation','peer_scores':'Saved LOO values retained; source uses 1st–99th percentile winsorization for each epoch','source_sha256':{str(p):sha(p) for p in [BFILE,AFILE,LOOKUP,PROV]},'protected_sha256':protected,'preservation_verified':True,'manuscript_changed':False,'canonical_changed':False,'identity_matches_independently_audited':False}
(OUT/f'{PREFIX}_provenance.json').write_text(json.dumps(meta,indent=2)+'\n')
print(json.dumps({k:meta[k] for k in ['band_A','band_B','sensitivity','transitions','A_rebinned_rows','ymax']},indent=2))
for mode in ['EW8','EW10','EW16','Q8','Q16']:
    print(mode)
    print(tables[('B',mode)][['bin','n','drafts','recent_zero','rate']].to_string(index=False))
    if mode=='EW8':print('Earlier sensitivity',tables[('B_earlier',mode)][['bin','n','drafts','rate']].to_string(index=False))
print('PASS: input accounting, each bin sum, follow-up policy, preserved artifacts.')

