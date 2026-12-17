"""Reproduce the decision table and diagnostics from the saved runs."""
from pathlib import Path
import hashlib,json
import numpy as np
import pandas as pd
from scipy.stats import norm
OUT=Path(__file__).resolve().parent
p=json.loads((OUT/'settings.json').read_text())
for path,key in p["files"].items():
    assert hashlib.sha256((OUT/path).read_bytes()).hexdigest()==key
def load(name,n,labels):
    data=pd.read_csv(OUT/name,float_precision="round_trip",keep_default_na=False)
    assert not data.duplicated(["rep","truth"]).any()
    assert set(data.truth)==set(labels)
    for label in labels:
        assert np.array_equal(np.sort(data.loc[data.truth.eq(label),'rep']),np.arange(n))
    vals=data.drop(columns="truth")
    assert np.isfinite(vals).all().all()
    assert data.lambda_full.max()*p['gamma']<=4*p['check']['n_min']
    assert vals.min().loc[['lambda_full','lambda_loo']].min()>=0
    data["stat"]=data[["lr_full","lr_loo"]].max(axis=1)
    return data
cal=load('calibration.csv',p['calibration'],['none'])
d=load('replays.csv',p['repetitions'],p['truth'])
cut=np.sort(cal.stat)[p['order_statistic_1based']-1]
d["detected"]=d.stat>cut
d["choice"]=np.select([~d.detected,d.lr_full>d.lr_loo,d.lr_loo>d.lr_full],['none','full','loo'],default='tie')
assert not d.choice.eq('tie').any()
d["correct"]=d.choice==d.truth
legacy_cut=norm.ppf(.95)**2
past=pd.read_csv(OUT.parent/'20261214_synthetic_recovery/replications.csv')
past=past[past.design.str.startswith('Basketball')].copy()
past["truth"]=past.truth.map({0.:"none",1.:"full"})
t=past.merge(d,on=['rep','truth'],validate="1:1",how="left")
assert len(t)==400 and (t["lr_full"].gt(legacy_cut)==t.detected_x).all()
error=float(abs(t.lr_full-np.where(t.estimate>0,t.lr,0)).max())
assert error<1.e-6
assert np.allclose(t.lambda_full,np.maximum(t.estimate,0),atol=1.e-4)
g=d.groupby('truth')
arms={key:df.set_index("rep").sort_index() for key,df in g}
for a in arms:
    for b in arms:
        assert np.array_equal(arms[a]['swaps_vs_'+b],arms[b]['swaps_vs_'+a])
d[['rep','truth','stat','detected','choice','correct']].to_csv(OUT/'decisions.csv',index=False)
z=norm.ppf(.975)
rows=[]; moments=[]; ranks=[]
def record(truth,label,arr):
    n=len(arr); k=int(arr.sum()); prop=k/n
    center=(prop+z*z/(2*n))/(1+z*z/n)
    half=z*np.sqrt(prop*(1-prop)/n+z*z/(4*n*n))/(1+z*z/n)
    rows.append(dict(truth=truth,measure=label,hits=k,n=n,rate=prop,lower=center-half,upper=center+half))
def measure(truth,label,a):
    mean=a.mean(); h=z*a.std(ddof=1)/np.sqrt(len(a))
    moments.append(dict(truth=truth,measure=label,mean=mean,lo=mean-h,hi=mean+h,
                p10=a.quantile(.1),median=a.median(),p90=a.quantile(.9)))
def compete(truth,label,margin):
    # A tie counts 1/2 when forced to choose.
    val=(margin>0).astype(float)+.5*margin.eq(0)
    ranks.append(dict(truth=truth,comparison=label,wins=sum(margin>0),ties=sum(margin==0),losses=sum(margin<0),
                   accuracy=val.mean(),mean_margin=margin.mean(),median_margin=margin.median()))
    measure(truth,'fraction_correct_'+label,val)
for truth,h in arms.items():
    for pred in p['truth']: record(truth,'call_'+pred,h.choice==pred)
    record(truth,'any_pressure',h.detected)
    record(truth,'full_only_original_cut',h.lr_full>legacy_cut)
    record(truth,'loo_only_original_cut',h.lr_loo>legacy_cut)
    if truth!="none":
        record(truth,'correct_if_detected',h.loc[h.detected,'correct'])
        s=1 if truth=='full' else -1
        compete(truth,'force_fitted',s*(h.lr_full-h.lr_loo)/2)
        compete(truth,'known_parameters',s*h.known_full_minus_loo)
        compete(truth,'fresh_draft',s*(h.test_full-h.test_loo))
        measure(truth,'fresh_gain_true_vs_other',s*(h.test_full-h.test_loo))
        measure(truth,'fitted_winner_log_advantage_on_detection',abs(h.lr_full-h.lr_loo)[h.detected]/2)
        record(truth,'close_on_detection',abs(h.lr_full-h.lr_loo)[h.detected]/2<np.log(2))
    for field in ['T_none','T_full','T_loo','lambda_full','lambda_loo']:
        measure(truth,field,h[field])
    for m in p['truth']:
        if m!=truth:measure(truth,'swaps_vs_'+m,h['swaps_vs_'+m])
    for model in ['full','loo']:measure(truth,'fresh_gain_'+model+'_vs_none',h['test_'+model]-h.test_none)
    measure(truth,'fresh_gain_full_vs_loo',h.test_full-h.test_loo)
for pred in ['full','loo']:
    out=arms[pred]
    assert not out.loc[out.detected,'lr_full'].eq(out.loc[out.detected,'lr_loo']).any()
r=pd.DataFrame(rows)
m=pd.DataFrame(moments)
comp=pd.DataFrame(ranks)
r.to_csv(OUT/'recovery_rates.csv',index=False)
m.to_csv(OUT/'diagnostics.csv',index=False)
comp.to_csv(OUT/'head_to_head.csv',index=False)
mat=pd.crosstab(d.truth,d.choice).loc[p["truth"],p["truth"]]
mat.to_csv(OUT/'confusion_counts.csv')
check=dict(cutoff=float(cut),calibration_above=int((cal.stat>cut).sum()),null_calibration_n=len(cal),
    first_200_full_only={k:int(x.detected_x.sum()) for k,x in t.groupby('truth')},
    max_error_in_original_positive_LR=error,max_shared_penalty=float(max(d.lambda_full.max(),cal.lambda_full.max())),
    two_pressure_ties_after_detection=int((d.choice=='tie').sum()),reps_per_rule=p['repetitions'],
    mc_notes="Wilson intervals for rates and normal Monte Carlo intervals for means, conditional on fixed inputs and calibration cutoff.")
(OUT/'checks.json').write_text(json.dumps(check,indent=2)+'\n')
print(check);print(mat)
print(r.round(5).to_string(index=False))
print(comp.round(5).to_string(index=False))
print(m.round(5).to_string(index=False))

