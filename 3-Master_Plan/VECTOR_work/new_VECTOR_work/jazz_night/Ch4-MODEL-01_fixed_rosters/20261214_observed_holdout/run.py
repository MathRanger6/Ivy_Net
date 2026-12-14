"""Observed exact-K model comparison with a locked chronological holdout."""
import os
for name in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","VECLIB_MAXIMUM_THREADS","MKL_NUM_THREADS"):
    os.environ[name]="1"
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd
from scipy.optimize import minimize

OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[5]
RP=OUT.parents[2]/"manuscript_figures/section_4_5/roster_pressure_comparison"
sys.path.insert(0,str(RP))
from roster_pressure_analysis import add_roster_pressure
recovery=OUT.parent/"20261214_synthetic_recovery/run.py"
spec=importlib.util.spec_from_file_location("recovery",recovery)
module=importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
evidence=module.evidence
SOURCE=OUT.parent/"20261214_lambda/candidate_inputs.csv.gz"
LOOKUP=ROOT/"datasets/mbb/draft_extension_2022_2025/athlete_id_draft_lookup_proposed_through_2025.csv"
FULL=RP/"cache/all.pkl"
d=pd.read_csv(SOURCE,float_precision="round_trip").merge(
    pd.read_csv(LOOKUP,usecols=["athlete_id","draft_year"]),on="athlete_id",how="left",validate="one_to_one")
assert len(d)==d.athlete_id.nunique()==22795 and d.draft_year.notna().sum()==688
lag=d.draft_year-d.season
prior=int(lag.lt(0).sum())
d["outcome"]=lag.between(0,4).astype(int)
d=d.loc[~lag.lt(0)].copy()
train=d.season.between(2009,2013)
theta=d.loc[train,"perf"].quantile(.9)
full=add_roster_pressure(pd.read_pickle(FULL),theta,2.)
keys=["athlete_id","team_id","season"]
d=d.merge(full[keys+["rp_shared","loo_performance"]].rename(columns={"rp_shared":"pressure"}),
          on=keys,how="left",validate="one_to_one")
train=d.season.between(2009,2013)
assert np.isfinite(d[["perf","pressure","loo_performance"]]).all().all()
for var in ["pressure","loo_performance"]:
    d[var+"_z"]=(d[var]-d.loc[train,var].mean())/d.loc[train,var].std(ddof=0)
scale=d.loc[train,"pressure"].std(ddof=0)
groups=list(d.loc[train].groupby("season"))
models={"own":["perf"],"penalty":["perf","pressure_z"],"signed":["perf","pressure_z"],
        "peer_mean":["perf","loo_performance_z"]}
params={};fit_rows=[]
for name,cols in models.items():
    samples=[(g[cols].to_numpy(),np.flatnonzero(g.outcome)) for _,g in groups]
    def objective(b):
        terms=[evidence(b,x,ids,32) for x,ids in samples]
        return -sum(t[0] for t in terms),-np.sum([t[1] for t in terms],axis=0)
    start=[1.]+[0.]*(len(cols)-1)
    bounds=[(.02,6.)]+([(-3,0 if name=="penalty" else 3)] if len(cols)==2 else [])
    res=minimize(objective,start,jac=True,method="L-BFGS-B",bounds=bounds,
                 options={"ftol":1e-14,"gtol":1e-7,"maxls":40})
    b=res.x
    assert .02001 < b[0] < 5.9999 and (res.success or np.max(np.abs(res.jac))<.001), (name,res)
    if len(b)==2 and name!="penalty": assert abs(b[1])<2.999
    if name=="penalty" and abs(b[1])<1e-10:
        # At this boundary the own-only optimum is the exact constrained solution.
        assert objective(np.array([params["own"][0],0.]))[1][1]<=1e-5
        b=np.array([params["own"][0],0.])
    for x,ids in samples: assert abs(evidence(b,x,ids,32)[0]-evidence(b,x,ids,64)[0])<1e-7
    params[name]=b
    fit_rows.append(dict(model=name,beta_own=b[0],T=1/b[0],beta_environment_per_sd=b[1] if len(b)>1 else 0,
        implied_lambda=-b[1]/scale/b[0] if name in ["penalty","signed"] else np.nan,
        train_loglik=-objective(b)[0]))
pd.DataFrame(fit_rows).to_csv(OUT/"fits.csv",index=False)
trainrate=d.loc[train,"outcome"].mean()
training_n=int(train.sum());training_y=int(d.loc[train,"outcome"].sum())
# Rao-Blackwell marginal inclusion. Integrate each player's clock conditional on
# the Kth earliest clock among everyone else. Same simulated clocks in all models.
BATCHES=20; PER_BATCH=500
def marginal_batches(weights,k,season):
    rng=np.random.default_rng(314159+season)
    batches=[]
    for _ in range(BATCHES):
        total=np.zeros(len(weights))
        for _ in range(PER_BATCH//25):
            clocks=rng.standard_exponential((25,len(weights)))/weights
            ranks=np.partition(clocks,(k-1,k),axis=1)
            kth=ranks[:,k-1,None];following=ranks[:,k,None]
            boundary=np.where(clocks<=kth,following,kth)
            total+=(-np.expm1(-boundary*weights)).sum(axis=0)
        batches.append(total/PER_BATCH)
    return np.array(batches)
yearly=[];pred=[];mc_results=[]
for year,g in d[d.season.between(2018,2021)].groupby("season"):
    g=g.copy(); y=g.outcome.to_numpy()
    actual=int(y.sum());k=round(len(g)*trainrate)
    assert 0<k<len(g) and actual>0
    cache={}; batchrefs={}
    for name,cols in models.items():
        x=g[cols].to_numpy()
        scores=x@params[name]
        key=np.round(scores,12).tobytes()
        if key not in cache: cache[key]=marginal_batches(np.exp(scores),k,year)
        batches=cache[key];prob=batches.mean(axis=0)
        assert abs(prob.sum()-k)<6*batches.sum(axis=1).std(ddof=1)/np.sqrt(BATCHES) and np.all((prob>=0)&(prob<=1)), (year,name,prob.sum(),k)
        g["p_"+name]=prob
        lprob=evidence(params[name],x,np.flatnonzero(y),32)[0]
        assert abs(lprob-evidence(params[name],x,np.flatnonzero(y),64)[0])<1e-7
        yearly.append(dict(season=year,model=name,n=len(g),picks=actual,forecast_places=k,
            predicted_sum=prob.sum(),brier=np.mean((prob-y)**2),conditional_logscore=lprob))
        batchrefs[name]=np.mean((batches-y)**2,axis=1)
    for name in models:
        for i,val in enumerate(batchrefs["own"]-batchrefs[name]):
            mc_results.append(dict(season=year,n=len(g),model=name,batch=i,brier_gain=val))
    pred.append(g)
pred=pd.concat(pred,ignore_index=True);yr=pd.DataFrame(yearly)
yr.to_csv(OUT/"cohort_scores.csv",index=False)
pred[["athlete_id","team_id","season","perf","pressure","own_band","peer_bin","outcome"]+
     ["p_"+m for m in models]].to_csv(OUT/"heldout_predictions.csv.gz",index=False)
out=[]; cal=[]
for scope,sub in [("primary",pred[pred.season<=2020]),("endpoint",pred[pred.season==2021])]:
    teams,idx=np.unique(sub.team_id,return_inverse=True);ns=np.bincount(idx)
    rng=np.random.default_rng(12386)
    multiplicity=rng.multinomial(len(teams),np.ones(len(teams))/len(teams),size=6000)
    y=sub.outcome.to_numpy()
    for name in models:
        p=sub["p_"+name].to_numpy(); delta=(sub.p_own-y)**2-(p-y)**2
        boot=multiplicity@np.bincount(idx,weights=delta)/(multiplicity@ns)
        f=yr[yr.season.isin(sub.season.unique())]
        mc=pd.DataFrame(mc_results).query("model==@name")
        mc=mc[mc.season.isin(sub.season.unique())]
        batch_means=(mc.brier_gain*mc.n).groupby(mc.batch).sum()/len(sub)
        out.append(dict(scope=scope,model=name,n=len(sub),picks=int(y.sum()),teams=len(teams),
            places_forecast=f[f.model==name].forecast_places.sum(),brier=np.mean((p-y)**2),
            brier_gain=delta.mean(),lo=np.quantile(boot,.025),hi=np.quantile(boot,.975),
            mc_se=batch_means.std()/np.sqrt(BATCHES),conditional_log_gain=f[f.model==name].conditional_logscore.sum()-f[f.model=="own"].conditional_logscore.sum()))
        for (band,bin_id),g in sub.dropna(subset=["own_band"]).groupby(["own_band","peer_bin"]):
            cal.append(dict(scope=scope,model=name,band=band,peer_bin=bin_id,n=len(g),
                            selected=g.outcome.sum(),observed=g.outcome.mean(),predicted=g["p_"+name].mean()))
scores=pd.DataFrame(out);scores.to_csv(OUT/"heldout_scores.csv",index=False)
pd.DataFrame(cal).to_csv(OUT/"band_calibration.csv",index=False)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
(OUT/"settings.json").write_text(json.dumps(dict(train_n=training_n,train_selected=training_y,train_rate=trainrate,
    theta_train=theta,gamma=2,pressure_sd_train=scale,prior_draftees_excluded=prior,
    min_selection_lag=0,max_selection_lag=4,mc_batches=BATCHES,draws_per_batch=PER_BATCH,
    files={str(p.relative_to(ROOT)):sha(p) for p in [SOURCE,LOOKUP,FULL,recovery,OUT/"design.md"]}),indent=2))
print(training_n,training_y,theta)
print(pd.DataFrame(fit_rows).round(5).to_string(index=False))
print(scores.round(7).to_string(index=False))
