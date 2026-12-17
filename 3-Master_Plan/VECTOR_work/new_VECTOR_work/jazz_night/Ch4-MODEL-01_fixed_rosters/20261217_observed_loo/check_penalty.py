"""Check the penalty fit on its original scale by optimizing only temperature at each fixed penalty."""
from pathlib import Path
import importlib.util
import json
import numpy as np
import pandas as pd
from scipy.optimize import minimize_scalar
from scipy.special import expit

out=Path(__file__).resolve().parent
root=out.parents[5]
settings=json.loads((out/"settings.json").read_text())
src=out.parent/"20261214_synthetic_recovery/run.py"
spec=importlib.util.spec_from_file_location("recovery",src)
recovery=importlib.util.module_from_spec(spec)
spec.loader.exec_module(recovery)
fits=pd.read_csv(out/"fits.csv",float_precision="round_trip").set_index("model")
keys=["athlete_id","team_id","season"]
lookup=pd.read_csv(root/"datasets/mbb/draft_extension_2022_2025/athlete_id_draft_lookup_proposed_through_2025.csv",usecols=["athlete_id","draft_year"])
train=pd.read_csv(out.parent/"20261214_lambda/candidate_inputs.csv.gz",usecols=keys+["perf"],float_precision="round_trip")
train=train.loc[train.season.between(2009,2013)].merge(lookup,on="athlete_id",how="left",validate="one_to_one")
assert len(train)==train.athlete_id.nunique()==7423
train["selected"]=(train.draft_year-train.season).between(0,4)
assert train.selected.sum()==235
# A second implementation builds pressures from all training-season rosters.
roster=pd.read_pickle(out.parents[2]/"manuscript_figures/section_4_5/roster_pressure_comparison/cache/all.pkl")
roster=roster.loc[roster.season.between(2009,2013),keys+["perf"]].copy()
g=roster.groupby(["team_id","season"]).ngroup().to_numpy()
n=np.bincount(g)[g]
v=expit(2*(roster.perf-train.perf.quantile(.90)))
vsum=np.bincount(g,weights=v)[g]
roster["full"]=vsum/n
roster["loo"]=(vsum-v)/(n-1)
train=train.merge(roster[keys+["full","loo"]],on=keys,how="left",validate="one_to_one")
baseline=fits.loc["own","train_loglik"]
rows=[]
for name in ("full","loo"):
    samples=[(s.perf.to_numpy(),s[name].to_numpy(),np.flatnonzero(s.selected)) for _,s in train.groupby("season")]
    signed=fits.loc[name+"_signed","implied_lambda"]
    for lam in np.unique(np.r_[np.arange(-10.,2.01,.25),3.,4.,6.,8.,12.,16.,signed,0.001,0.01,0.1]):
        cohorts=[((a-lam*c)[:,None],idx) for a,c,idx in samples]
        def loss(invT):
            return -sum(recovery.evidence(np.array([invT]),x,ids,32)[0] for x,ids in cohorts)
        opt=minimize_scalar(loss,bounds=(.02,6.),method="bounded",options={"xatol":1e-10})
        assert opt.success and .02001<opt.x<5.9999
        if lam in [0.,signed]:
            fit=fits.loc[name+("_signed" if lam==signed else "")]
            assert abs(-opt.fun-fit.train_loglik)<1e-7 and abs(1/opt.x-fit["T"])<1e-6
        delta=-opt.fun-baseline
        if lam==0. and abs(delta)<1e-7: delta=0.
        rows.append(dict(model=name,penalty=lam,temperature=1/opt.x,train_loglik=-opt.fun,loglik_gain=delta))
grid=pd.DataFrame(rows)
grid.to_csv(out/"training_profile.csv",index=False)
print(grid.loc[grid.penalty.isin([0.,0.001,0.25,1.,2.,16.])].to_string(index=False))
print(grid.loc[grid.groupby("model").train_loglik.idxmax()].to_string(index=False))
for name,g in grid.query("penalty>=0").groupby("model"):
    assert (np.diff(g.loglik_gain)<0).all()

