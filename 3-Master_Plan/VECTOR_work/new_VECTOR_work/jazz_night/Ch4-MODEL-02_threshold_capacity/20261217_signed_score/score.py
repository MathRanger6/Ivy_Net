"""Observed MBB draft rates versus signed score. Run with the sports_net interpreter."""
from pathlib import Path
import numpy as np, pandas as pd, json, hashlib
from scipy.special import expit
OUT=Path(__file__).resolve().parent
JAZZ=OUT.parents[1]
BASE=JAZZ/'Ch4-MODEL-01_fixed_rosters/20261214_lambda'
CAN=JAZZ/'04_canonical_naive'
P=BASE/'candidate_inputs.csv.gz'
F=JAZZ.parent/'manuscript_figures/section_4_5/roster_pressure_comparison/cache/all.pkl'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
meta=json.loads((BASE/'settings.json').read_text())
assert sha(F)==meta['sources'][str(F.relative_to(JAZZ.parent))]
assert sha(P)=='0d6a589f24ae72720b05d0900496e4caf8ea83670d74fbb438ab1eda4d9b50b8'
d=pd.read_csv(P,float_precision='round_trip')
x=pd.read_pickle(F).copy()
keys=['athlete_id','team_id','season']
assert not x.duplicated(keys).any()
assert len(d)==d.athlete_id.nunique()==22795 and d.Y_draft.sum()==615 and len(x)==54582
assert x.perf.notna().all() and d.Y_draft.isin([0,1]).all()
theta=0.; gamma=2.; lam=1.
q=d.perf.quantile(.90)
assert np.isclose(q,meta['theta'])
x['v']=expit(gamma*(x.perf-theta))
x['v90']=expit(gamma*(x.perf-q))
group=x.groupby(['team_id','season'],sort=False)
x['n']=group.perf.transform('size')
assert (x.n>1).all()
x['C_LOO_raw']=(group.perf.transform('sum')-x.perf)/(x.n-1)
x['C_j']=group.v.transform('mean')
x['C_j_p90']=group.v90.transform('mean')
x['T_j']=group.perf.transform('mean')
low,high=x.C_LOO_raw.quantile([.01,.99])
def close(a,b):
    np.testing.assert_allclose(a,b,rtol=0,atol=1e-10)
d=d.merge(x[keys+['n','perf','Y_draft','T_j','C_LOO_raw','C_j','C_j_p90']],on=keys,how='left',sort=False,validate='one_to_one',suffixes=('','_check'))
for a,b in [('perf','perf_check'),('Y_draft','Y_draft_check'),('roster_n','n'),('rp_shared','C_j_p90')]:close(d[a],d[b])
d.drop(columns=['perf_check','Y_draft_check','n'],inplace=True)
d['A_i']=d.perf
d['minus_mean']=d.A_i-d.C_LOO_raw
d['C_j_minus_gap']=d.C_j-d.minus_mean
d['S_i']=d.A_i-lam*(d.C_j-(d.A_i-d.C_LOO_raw))
d['S_i_expanded']=(1+lam)*d.A_i-lam*(d.C_j+d.C_LOO_raw)
d['S_i_p90']=d.A_i-lam*(d.C_j_p90-(d.A_i-d.C_LOO_raw))
d['LOO_changed']=np.abs(d.poolq_loo-d.C_LOO_raw)>1e-10
close(d.S_i,d.S_i_expanded)
close(d.minus_mean,d.roster_n/(d.roster_n-1)*(d.A_i-d.T_j))
cap_match=np.allclose(x.C_LOO_raw.clip(low,high),x.poolq_loo,atol=1e-10,rtol=0)
print('percentiles',low,high,cap_match,'actual',x.poolq_loo.min(),x.poolq_loo.max())
close(d.C_LOO_raw.clip(x.poolq_loo.min(),x.poolq_loo.max()),d.poolq_loo)
assert np.isfinite(d[['S_i','S_i_p90','C_LOO_raw']]).all().all()
def wilson(k,n):
    if not n:return np.nan,np.nan
    z=1.95996398454;p=k/n;den=1+z*z/n
    mid=(p+z*z/(2*n))/den;h=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return max(0,mid-h),min(1,mid+h)
def summarize(col,method):
    s=d[col]
    if method=='Q16':
        b=((s.rank(method='first')-1)*16//len(d)).astype(int)+1
    else:
        b,edges=pd.cut(s,np.linspace(s.min(),s.max(),17),labels=False,include_lowest=True,retbins=True);b=b+1
    d[col+'_'+method]=b
    r=d.groupby(b).agg(n=('Y_draft','size'),drafted=('Y_draft','sum'),score_min=(col,'min'),score_median=(col,'median'),score_max=(col,'max')).reindex(range(1,17)).rename_axis('bin').reset_index()
    for c in ['n','drafted']:r[c]=r[c].fillna(0).astype(int)
    r['rate']=r.drafted/r.n
    r[['lo','hi']]=[wilson(k,n) for k,n in zip(r.drafted,r.n)]
    if method!='Q16':
        r['left']=edges[:-1];r['right']=edges[1:]
    assert r.n.sum()==22795 and r.drafted.sum()==615
    if col=='A_i':
        ref=pd.read_csv(CAN/'canonical_bin_counts.csv')
        close(r.n,ref.n);close(r.drafted,ref.drafted)
    r.to_csv(OUT/(col+'_'+method+'.csv'),index=False)
    return r
for col in ['A_i','S_i','S_i_p90']:
    r=summarize(col,'Q16')
    print(col,'counts',r.drafted.tolist(),r.n.iloc[-1])
    if col=='S_i': print(summarize(col,'EW16')[['bin','left','right','n','drafted','rate']].round(3).to_string(index=False))
d.to_csv(OUT/'MBB_player_scores.csv',index=False)
settings=dict(inputs={str(p.relative_to(JAZZ.parent)):sha(p) for p in (P,F)},N=len(d),drafted=int(d.Y_draft.sum()),full_roster_rows=len(x),
    theta=theta,theta_p90=float(q),gamma=gamma,penalty=lam,LOO_values_changed=int(d.LOO_changed.sum()),capped_at_1_99=bool(cap_match),
    largest_algebra_error=float(abs(d.S_i-d.S_i_expanded).max()),score='A_i - lambda * (C_j - (A_i - C_LOO_raw))')
print(settings)
(OUT/'settings.json').write_text(json.dumps(settings,indent=2)+'\n')
