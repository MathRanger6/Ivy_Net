"""Recorded NBA selections. Reuse the 14 December holdout, add teammate-only contender pressure."""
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
OLD=OUT.parent/"20261214_observed_holdout"
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
previous=json.loads((OLD/"settings.json").read_text())
for rel,digest in previous["files"].items():
    assert sha(ROOT/rel)==digest, rel
keys=["athlete_id","team_id","season"]
d=pd.read_csv(SOURCE,usecols=keys+["perf","roster_n","own_band","peer_bin"],float_precision="round_trip").merge(
    pd.read_csv(LOOKUP,usecols=["athlete_id","draft_year"]),on="athlete_id",how="left",validate="one_to_one")
assert len(d)==d.athlete_id.nunique()==22795 and d.draft_year.notna().sum()==688
lag=d.draft_year-d.season
prior=int(lag.lt(0).sum())
d["outcome"]=lag.between(0,4).astype(int)
d=d.loc[~lag.lt(0)].copy()
train=d.season.between(2009,2013)
theta=d.loc[train,"perf"].quantile(.9)
assert theta==previous["theta_train"] and prior==0
gamma=2.
roster=add_roster_pressure(pd.read_pickle(FULL),theta,gamma)
assert len(roster)==54582 and not roster.duplicated(keys).any()
d=d.merge(roster[keys+["perf","roster_n","rp_shared","rp_loo","competitive_relevance"]].rename(
        columns={"rp_shared":"pressure","rp_loo":"loo_pressure","perf":"roster_perf","roster_n":"check_n"}),
        on=keys,how="left",validate="one_to_one")
train=d.season.between(2009,2013)
assert (d.roster_n==d.check_n).all() and d.roster_n.min()==8
assert np.allclose(d.perf,d.roster_perf,rtol=0,atol=1e-12)
# Check both measures directly from the eligible players, including other graduating cohorts.
arrays={k:(s.athlete_id.to_numpy(),s.competitive_relevance.to_numpy())
        for k,s in roster.groupby(["team_id","season"])}
direct=[]
for r in d.itertuples():
    ids,values=arrays[(r.team_id,r.season)]
    other=values[ids!=r.athlete_id]
    assert len(other)==r.roster_n-1
    direct.append((values.mean(),other.mean()))
press=["pressure","loo_pressure"]
diff=np.abs(np.array(direct)-d[press].to_numpy()).max(axis=0)
assert np.max(diff)<1e-12
for var in press:
    d[var+"_z"]=(d[var]-d.loc[train,var].mean())/d.loc[train,var].std(ddof=0)
scales={var:d.loc[train,var].std(ddof=0) for var in press}
groups=list(d.loc[train].groupby("season"))
terms_by_model={"own":None,"full":"pressure","loo":"loo_pressure",
                "full_signed":"pressure","loo_signed":"loo_pressure"}
models={m:["perf"]+([v+"_z"] if v else []) for m,v in terms_by_model.items()}
main=["own","full","loo"]
params={};fit_rows=[]
for name,cols in models.items():
    constrained=name in ("full","loo")
    var=terms_by_model[name]
    samples=[(g[cols].to_numpy(),np.flatnonzero(g.outcome)) for _,g in groups]
    def objective(b):
        terms=[evidence(b,x,ids,32) for x,ids in samples]
        return -sum(t[0] for t in terms),-np.sum([t[1] for t in terms],axis=0)
    start=[1.]+[0.]*(len(cols)-1)
    bounds=[(.02,6.)]+([(-3,0 if constrained else 3)] if len(cols)==2 else [])
    res=minimize(objective,start,jac=True,method="L-BFGS-B",bounds=bounds,
                 options={"ftol":1e-14,"gtol":1e-7,"maxls":40})
    b=res.x.copy()
    assert .02001 < b[0] < 5.9999 and (res.success or np.max(np.abs(res.jac))<.001), (name,res)
    slope=np.nan
    if var:
        assert abs(b[1])<2.999
        # Derivative of training log likelihood w.r.t. raw lambda at 0, at own-only temperature.
        atzero=np.array([params["own"][0],0.])
        f0,grad0=objective(atzero)
        slope=grad0[1]*atzero[0]*scales[var]
        if constrained and abs(b[1])<1e-10:
            assert slope<=1e-7 and abs(f0-res.fun)<1e-8
            b=atzero
    for x,ids in samples: assert abs(evidence(b,x,ids,32)[0]-evidence(b,x,ids,64)[0])<1e-7
    params[name]=b
    lam=float(-b[1]/scales[var]/b[0]) if var else np.nan
    if lam==0: lam=0.
    if constrained: assert lam>=0
    if name=="full": assert lam*gamma<=4*d.roster_n.min()
    fit_rows.append(dict(model=name,beta_own=b[0],T=1/b[0],beta_environment_per_sd=b[1] if var else 0,
        implied_lambda=lam,train_loglik=-objective(b)[0],loglik_slope_at_lambda_zero=slope,
        optimizer_beta_own=res.x[0],optimizer_environment=res.x[1] if var else 0))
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
    batchrefs={}
    for name,cols in models.items():
        x=g[cols].to_numpy()
        scores=x@params[name]
        # Recompute even when scores are identical. No shared cache or score rounding.
        batches=marginal_batches(np.exp(scores),k,year)
        prob=batches.mean(axis=0)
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
pred[["athlete_id","team_id","season","perf","pressure","loo_pressure","roster_n","competitive_relevance","own_band","peer_bin","outcome"]+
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
# Require the historical rows, outcomes, baseline predictions and fitted coefficients to agree.
ref=pd.read_csv(OLD/"heldout_predictions.csv.gz",float_precision="round_trip")
assert len(pred)==len(ref)==9233 and pred.athlete_id.nunique()==len(pred)
assert not set(pred.athlete_id).intersection(d.loc[train,"athlete_id"])
assert np.array_equal(pred[keys+["outcome"]].to_numpy(),ref[keys+["outcome"]].to_numpy())
ref_year=pd.read_csv(OLD/"cohort_scores.csv").query("model=='own'")
assert np.array_equal(ref_year[["season","n","picks","forecast_places"]].to_numpy(),
    yr.query("model=='own'")[["season","n","picks","forecast_places"]].to_numpy())
ref_fits=pd.read_csv(OLD/"fits.csv",float_precision="round_trip").set_index("model")
fit=pd.DataFrame(fit_rows).set_index("model")
for m,old in [("own","own"),("full","penalty"),("full_signed","signed")]:
    for col in ("beta_own","T","beta_environment_per_sd","train_loglik"):
        assert abs(fit.loc[m,col]-ref_fits.loc[old,col])<1e-9
pred_diff={col:float(np.max(abs(pred[col]-ref[other]))) for col,other in
           [("perf","perf"),("pressure","pressure"),("p_own","p_own"),("p_full","p_penalty"),("p_full_signed","p_signed")]}
assert max(pred_diff.values())<1e-12,pred_diff
pairs=[];measures=[]
for scope,sub in [("train",d[train]),("primary",pred[pred.season<=2020]),("endpoint",pred[pred.season==2021])]:
    change=sub.loo_pressure-sub.pressure
    measures.append(dict(scope=scope,n=len(sub),different=int((change.abs()>1e-12).sum()),
        loo_lower=int((change < -1e-12).sum()),loo_higher=int((change > 1e-12).sum()),
        pressure_correlation=sub.pressure.corr(sub.loo_pressure),median_abs_change=change.abs().median(),
        max_abs_change=change.abs().max(),mean_full=sub.pressure.mean(),mean_loo=sub.loo_pressure.mean()))
    if scope=="train": continue
    teams,idx=np.unique(sub.team_id,return_inverse=True);ns=np.bincount(idx)
    rng=np.random.default_rng(12386)
    multiplicity=rng.multinomial(len(teams),np.ones(len(teams))/len(teams),size=6000)
    for m1,m2 in [("own","full"),("own","loo"),("full","loo"),("own","full_signed"),("own","loo_signed"),("full_signed","loo_signed")]:
        a,b=sub["p_"+m1],sub["p_"+m2]
        delta=(a-sub.outcome)**2-(b-sub.outcome)**2
        boot=multiplicity@np.bincount(idx,weights=delta)/(multiplicity@ns)
        pairs.append(dict(scope=scope,reference=m1,comparison=m2,n=len(sub),changed=int((a!=b).sum()),
                      max_absolute_probability_change=(a-b).abs().max(),gain=delta.mean(),
                      lo=np.quantile(boot,.025),hi=np.quantile(boot,.975)))
pd.DataFrame(measures).to_csv(OUT/"roster_checks.csv",index=False)
pd.DataFrame(pairs).to_csv(OUT/"paired_scores.csv",index=False)
(OUT/"checks.json").write_text(json.dumps(dict(heldout_keys_and_outcomes_match=True,heldout_n=len(pred),
    original_forecast_capacities_match=True,max_abs_difference_from_dec14=pred_diff,
    disjoint_training_and_test_ids=True,roster_rows=len(roster),unique_team_seasons=len(arrays),
    direct_check_players=len(d),max_abs_direct_pressure_error=dict(zip(press,diff.tolist())),
    min_roster_n=int(d.roster_n.min()),max_monotone_full_penalty=4*d.roster_n.min()/gamma,
    integration_loglik_check="32 vs 64 nodes within 1e-7 per cohort at fitted coefficients"),indent=2))
(OUT/"settings.json").write_text(json.dumps(dict(train_n=training_n,train_selected=training_y,train_rate=trainrate,
    theta_train=theta,gamma=gamma,pressure_sd_train=scales,prior_draftees_excluded=prior,
    min_selection_lag=0,max_selection_lag=4,mc_batches=BATCHES,draws_per_batch=PER_BATCH,
    marginal_seed="314159 + season",bootstrap_school_reps=6000,bootstrap_seed=12386,
    files={str(p.relative_to(ROOT)):sha(p) for p in [SOURCE,LOOKUP,FULL,recovery,RP/"roster_pressure_analysis.py",
        OUT/"design.md",OUT/"run.py",OLD/"run.py",OLD/"settings.json",OLD/"heldout_predictions.csv.gz",
        OLD/"fits.csv",OLD/"cohort_scores.csv"]}),indent=2))
print(training_n,training_y,theta)
print(fit.to_string())
print(scores.to_string(index=False))
print(pd.DataFrame(measures).to_string(index=False))

