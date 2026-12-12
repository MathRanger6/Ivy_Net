"""Outcome-only update of preserved 2–3 SD views; no original file is replaced."""
from pathlib import Path
import os,json,hashlib
OUT=Path(__file__).resolve().parent
os.environ.setdefault('MPLCONFIGDIR',str(OUT/'.matplotlib_cache'))
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
ROOT=next(p for p in OUT.parents if (p/'datasets/mbb').is_dir())
EXT=ROOT/'datasets/mbb/draft_extension_2022_2025'
PREFIX='product_A_z2_3'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
protected={str(p):sha(p) for p in OUT.iterdir() if p.suffix in ['.png','.svg','.csv','.gz','.json'] and not p.name.startswith(PREFIX)}
sources=[OUT/'narrow_z2_3_player_membership.csv.gz',OUT.parent/'04_canonical_naive/canonical_player_membership.csv.gz',EXT/'athlete_id_draft_lookup_proposed_through_2025.csv',EXT/'cohort_2009_2021_new_positives_through_2025_slim.csv']
protected.update({str(p):sha(p) for p in sources})
s=pd.read_csv(sources[0]); c=pd.read_csv(sources[1]); lu=pd.read_csv(sources[2]); extra=pd.read_csv(sources[3])
assert len(s)==s.athlete_id.nunique()==733 and s.Y_draft.sum()==135
assert s.perf.ge(2).all() and s.perf.lt(3).all()
assert len(c)==c.athlete_id.nunique()==22795 and c.Y_draft.sum()==615
assert len(lu)==lu.athlete_id.nunique()==970
c['Y_through_2025']=c.athlete_id.isin(lu.athlete_id).astype(int)
assert c.Y_through_2025.sum()==688 and (c.Y_through_2025>=c.Y_draft).all()
assert set(c.loc[c.Y_through_2025>c.Y_draft,'athlete_id'])==set(extra.athlete_id) and len(extra)==73
original=s.copy()
s=s.merge(c[['athlete_id','Y_through_2025']],how='left',on='athlete_id',validate='one_to_one')
pd.testing.assert_frame_equal(s[original.columns],original)
s['Y_through_2021']=s.Y_draft
s['added']=s.Y_through_2025-s.Y_through_2021
assert s.added.isin([0,1]).all()
specs={
'EW8':('bands_1_2_vs_2_3_EW8_counts.csv','bands_1_2_vs_2_3_EW8_membership.csv.gz','peer_bin','8 equal-width bins'),
'EW10':('bands_1_2_vs_2_3_EW10_counts.csv','bands_1_2_vs_2_3_EW10_membership.csv.gz','peer_bin','10 equal-width bins'),
'EW16':('narrow_z2_3_EW16_counts.csv','narrow_z2_3_Q16_EW16_membership.csv.gz','EW16','16 equal-width bins'),
'Q8':('narrow_z2_3_Q8_counts.csv','narrow_z2_3_Q8_membership.csv.gz','peer_Q8','8 quantile bins'),
'Q16':('narrow_z2_3_Q16_counts.csv','narrow_z2_3_Q16_EW16_membership.csv.gz','Q16','16 quantile bins'),
'Fixed11':('narrow_z2_3_HERO_counts.csv','narrow_z2_3_player_membership.csv.gz','hero_bin','Original 4 wide + 7 finer intervals')}
def wilson(k,n):
    if not n:return np.nan,np.nan
    p=k/n; z=1.96; d=1+z*z/n
    m=(p+z*z/(2*n))/d; h=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return m-h,m+h
tables={};edges_saved={}
for mode,(cf,mf,bcol,title) in specs.items():
    old=pd.read_csv(OUT/cf)
    if 'own_band' in old:old=old.loc[old.own_band.eq('2–3 SD')].reset_index(drop=True)
    mem=pd.read_csv(OUT/mf).set_index('athlete_id')
    assert set(s.athlete_id).issubset(mem.index)
    matched=mem.loc[s.athlete_id]
    for col in ['perf','poolq_loo','Y_draft']:
        assert np.allclose(s[col],matched[col],atol=1e-12,rtol=0)
    s[mode]=matched[bcol].to_numpy()
    edges_saved[mode]=[float(old.edge_low.iloc[0])]+old.edge_high.tolist()
    for year in [2021,2025]:
        t=s.groupby(mode).agg(n=('athlete_id','size'),drafts=(f'Y_through_{year}','sum'),added=('added','sum'),peer_mean=('poolq_loo','mean'),own_mean=('perf','mean')).reindex(range(1,len(old)+1)).reset_index().rename(columns={mode:'bin'})
        t[['n','drafts','added']]=t[['n','drafts','added']].fillna(0).astype(int)
        t['rate']=t.drafts/t.n.replace(0,np.nan)
        t[['ci_low','ci_high']]=[wilson(k,n) for k,n in zip(t.drafts,t.n)]
        t['edge_low']=old.edge_low;t['edge_high']=old.edge_high
        t['mode']=mode;t['outcome_cutoff']=year
        assert t.n.sum()==733 and t.drafts.sum()==s[f'Y_through_{year}'].sum()
        if year==2021:
            for col in ['n','drafts','rate','ci_low','ci_high','own_mean','peer_mean']:
                assert np.allclose(t[col],old[col],atol=1e-12,rtol=0,equal_nan=True),(mode,col)
        tables[(mode,year)]=t
pd.concat(tables.values(),ignore_index=True).to_csv(OUT/f'{PREFIX}_counts.csv',index=False)
s.to_csv(OUT/f'{PREFIX}_membership.csv.gz',index=False)
s.loc[s.added.eq(1)].merge(extra[['athlete_id','player_name','draft_year','pick_overall','decision_reason']],on='athlete_id',validate='one_to_one').to_csv(OUT/f'{PREFIX}_new_selections.csv',index=False)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
def panel(ax,mode,year):
    t=tables[(mode,year)]; x=np.arange(1,len(t)+1)
    colors=['#81919e']*len(t) if year==2021 else (['#347da3']*4+['#c47b35']*7 if mode=='Fixed11' else ['#347da3']*len(t))
    bars=ax.bar(x,t.rate,width=.72,color=colors,zorder=2)
    for bar,n in zip(bars,t.n):
        if 0<n<30:bar.set_hatch('///');bar.set_edgecolor('#454545');bar.set_linewidth(.5)
    ax.errorbar(x,t.rate,yerr=np.vstack([t.rate-t.ci_low,t.ci_high-t.rate]),fmt='none',ecolor='#333333',capsize=2,elinewidth=1,zorder=3)
    for i,row in zip(x,t.itertuples()):
        if row.n:ax.text(i,row.ci_high+.012,f'{row.rate*100:.1f}',ha='center',fontsize=8)
    ax.axhline(t.drafts.sum()/733,color='#666666',ls='--',lw=1)
    ax.set_ylim(0,.55);ax.set_yticks(np.arange(0,.501,.1));ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
    ax.set_xlim(.4,len(t)+.6);ax.set_xticks(x);ax.grid(axis='y',alpha=.2);ax.set_axisbelow(True)
    ax.set_ylabel('Recorded NBA draft selection')
    ax.set_xlabel('LOO teammate performance bin (low → high)',labelpad=8)
    ax.set_title(f'{specs[mode][3]} — through {year}',loc='left',fontsize=14,pad=28)
    ax.text(0,1.035,f'{int(t.drafts.sum())} / 733 ({t.drafts.sum()/733:.1%})',transform=ax.transAxes,fontsize=11)
    rows=[t.n.astype(str),t.drafts.astype(str),t.added.astype(str) if year==2025 else ['—']*len(t)]
    tab=ax.table(cellText=rows,rowLabels=['Players','Drafted','Added'],cellLoc='center',bbox=[0,-.36,1,.18])
    tab.auto_set_font_size(False);tab.set_fontsize(8)
    for cell in tab.get_celld().values():cell.set_edgecolor('#dddddd')
def figure(modes,suffix):
    nr=len(modes);fig,axes=plt.subplots(nr,2,figsize=(18,7*nr+2),squeeze=False)
    fig.subplots_adjust(left=.065,right=.98,bottom=.34 if nr==1 else .15,top=.77 if nr==1 else .89,wspace=.23,hspace=.85)
    fig.suptitle('Same 733 players: 2–3 SD own performance, later draft follow-up',x=.065,ha='left',y=.965,fontsize=21)
    fig.text(.065,.915 if nr==1 else .94,f'College seasons 2009–2021 held fixed. Recorded selections: 135 → {int(s.Y_through_2025.sum())}. Only draft follow-up changes.',fontsize=13)
    for row,mode in enumerate(modes):
        for col,year in enumerate([2021,2025]):panel(axes[row,col],mode,year)
    notes=['Same identities, scores, bin memberships and original peer winsorization. LOO = leave-one-out teammate mean.',
    'Whiskers: pointwise 95% Wilson intervals, no teammate-cluster adjustment. Hatching: fewer than 30 players. Labels: rate (%).',
    'Dashed lines: band-wide rate at each cutoff. Zero means no recorded selection through that year, not lifetime nonselection.',
    'Bin-number axes preserve bin order; quantile and original fixed intervals differ in score width. All previous versions retained.']
    for i,line in enumerate(notes):fig.text(.065,.085-i*.021 if nr==1 else .065-i*.015,line,fontsize=10)
    for ext in ['png','svg']:fig.savefig(OUT/f'{PREFIX}_{suffix}.{ext}',dpi=175)
    plt.close(fig)
for mode in specs:figure([mode],mode)
figure(['EW8','EW10','EW16'],'equal_width_comparison')
assert all(sha(Path(p))==h for p,h in protected.items())
meta={'date':'2026-12-11','product':'A: fixed college cohort, extended draft outcomes only','players':733,'through_2021':135,'through_2025':int(s.Y_through_2025.sum()),'added':int(s.added.sum()),'college_window':[2009,2021],'outcome_cutoffs':[2021,2025],'edges':edges_saved,'baseline_reproduced_for_all_six_modes':True,'same_membership_scores_bins':True,'sources_sha256':{str(p):sha(p) for p in sources},'protected_files_sha256':protected,'all_prior_artifacts_unchanged':True,'link_identity_independently_audited':False,'link_source':'SCOUT accepted extension; outcome accounting checked here','manuscript_changed':False,'product_B_used':False,'y_axis':[0,.55],'y_axis_note':'Matched axes for all new comparisons; previously 0–50% in some views, now 0–55% to give labels headroom.'}
(OUT/f'{PREFIX}_provenance.json').write_text(json.dumps(meta,indent=2)+'\n')
for mode in specs:
    print(mode);print(tables[(mode,2025)][['bin','n','drafts','added','rate']].to_string(index=False))
print('PASS',meta['players'],meta['through_2021'],meta['through_2025'],meta['added'])

