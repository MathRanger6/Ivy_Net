"""Three-way identification on fixed rosters. Usage: python -B run.py, then python -B summarize.py."""
import os
for name in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","VECLIB_MAXIMUM_THREADS","MKL_NUM_THREADS"):
    os.environ[name]="1"
from pathlib import Path
import sys, hashlib, json, csv, importlib.util, time
from functools import lru_cache
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import pandas as pd
import scipy
from scipy.optimize import minimize
from scipy.special import expit

OUT=Path(__file__).resolve().parent
PREV=OUT.parent/"20261214_synthetic_recovery"
OLD_RUN=PREV/"run.py"
spec=importlib.util.spec_from_file_location("old_recovery",OLD_RUN)
old=importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
evidence=old.evidence
INPUTS=OUT.parent/"20261214_lambda"
FILE=INPUTS/"candidate_inputs.csv.gz"
ROSTERS=OUT.parents[2]/"manuscript_figures/section_4_5/roster_pressure_comparison/cache/all.pkl"
N,K,T,GAMMA,REPS,CAL,SEED=22795,615,.7,2.,2000,3999,1094612
THETA=json.loads((INPUTS/"settings.json").read_text())["theta"]
KEY=["athlete_id","team_id","season"]
MODELS=["none","full","loo"]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def read():
    d=pd.read_csv(FILE,usecols=KEY+["perf","rp_shared","roster_n"],float_precision="round_trip")
    assert len(d)==d.athlete_id.nunique()==N and d.roster_n.min()==8
    assert abs(d.perf.quantile(.9)-THETA)<1e-12
    v=expit(GAMMA*(d.perf-THETA))
    d["loo"]=(d.rp_shared*d.roster_n-v)/(d.roster_n-1)
    assert d.loo.between(0,1).all()
    return d
def validate():
    assert sha(FILE)==json.loads((PREV/"settings.json").read_text())['source_sha256']
    assert sha(ROSTERS)==json.loads((INPUTS/"settings.json").read_text())["sources"]["manuscript_figures/section_4_5/roster_pressure_comparison/cache/all.pkl"]
    d=read()
    raw=pd.read_pickle(ROSTERS)[KEY+["perf"]].copy()
    assert not raw.duplicated(KEY).any() and len(raw)==54582
    raw["v"]=expit(GAMMA*(raw.perf-THETA))
    g=raw.groupby(KEY[1:]).v
    assert g.ngroups==4534
    raw['n']=g.transform("size")
    raw['f']=g.transform("mean")
    raw['l']=(g.transform('sum')-raw.v)/(raw.n-1)
    j=d.merge(raw,on=KEY,validate="one_to_one",how='left')
    assert len(j)==N and (j.n==j.roster_n).all()
    errors={}
    for i,h in [('perf_x','perf_y'),('f','rp_shared'),('l','loo')]:
        e=np.abs(j[i].to_numpy()-j[h].to_numpy()).max()
        assert e<1e-11,e
        errors[i]=float(e)
    # Independent exclusion, summing only peers, checked for every candidate.
    groups={key:s for key,s in raw.groupby(KEY[1:])}
    alt=[]
    arrays={k:(s.athlete_id.to_numpy(),s.v.to_numpy()) for k,s in groups.items()}
    for r in d.itertuples():
        ids,values=arrays[(r.team_id,r.season)]
        alt.append(values[ids!=r.athlete_id].mean())
    errors["direct_exclusion"]=float(np.abs(d.loo-np.array(alt)).max())
    assert errors["direct_exclusion"]<1e-11
    old.verify()
    return dict(roster_rows=len(raw),team_seasons=g.ngroups,represented_rosters=len(d.groupby(KEY[1:])),
      n_min=int(j.n.min()),n_max=int(j.n.max()),sd_full=float(d.rp_shared.std(ddof=0)),sd_loo=float(d.loo.std(ddof=0)),
      pressure_correlation=float(d.rp_shared.corr(d.loo)),max_abs_error=errors)
@lru_cache(None)
def inputs():
    d=read()
    a=d.perf.to_numpy()
    xs=[a[:,None]]
    sds=[0.]
    for key in ('rp_shared','loo'):
        z=d[key].to_numpy()
        xs.append(np.column_stack([a,(z-z.mean())/z.std()]))
        sds.append(z.std())
    true=[np.array([1/T])]+[np.array([1/T,-s/T]) for s in sds[1:]]
    return xs,sds,true,[x@b for x,b in zip(xs,true)]
def fit(x,ids,sd,base,check):
    # If the score gradient points out of the feasible set at lambda zero,
    # the nested optimum is exactly M0. Check constrained optima explicitly.
    if base is None:
        guess=np.array([1.]); bounds=[(.15,6.)]
    else:
        guess=np.array([base[0][0],0.])
        val,g=evidence(guess,x,ids)
        assert abs(val-base[1])<1.e-7
        if g[1]>=0: return guess,base[1],0.
        bounds=[(.15,6.),(-3.,0.)]
    def objective(b):
        v,g=evidence(b,x,ids)
        return -v,-g
    res=minimize(objective,guess,jac=True,method="L-BFGS-B",bounds=bounds,
                 options=dict(gtol=1.e-6,ftol=1.e-14,maxiter=70,maxls=50))
    b=res.x
    assert .15001 < b[0] < 5.9999 and (len(b)==1 or -2.9999<b[1]<=0),res
    assert abs(res.jac).max()<.0015 and (res.success or abs(res.jac).max()<.0001),res
    ll=-res.fun
    if check:
        ll2,g2=evidence(b,x,ids,24)
        np.testing.assert_allclose(ll2,ll,rtol=0,atol=1e-7)
        np.testing.assert_allclose(g2,-res.jac,rtol=0,atol=2e-6)
    return b,ll,0. if not sd else -b[1]/(sd*b[0])
def fit_three(ids,test,check):
    xs,sds,true,_=inputs()
    fits=[]
    for x,sd in zip(xs,sds):
        fits.append(fit(x,ids,sd,fits[0] if fits else None,check))
    assert fits[1][2]*GAMMA<=4*8 # if inactive, unconstrained positive solution also satisfies shared bound
    out={}
    for label,x,(b,ll,lam) in zip(MODELS,xs,fits):
        out["T_"+label]=1/b[0]
        if label!="none":
            assert ll>=fits[0][1]-1e-7
            out["lambda_"+label]=lam
            out["lr_"+label]=max(0.,2*(ll-fits[0][1]))
        if test is not None:
            out["test_"+label]=evidence(b,x,test)[0]
    if test is not None:
        out['known_full_minus_loo']=evidence(true[1],xs[1],ids)[0]-evidence(true[2],xs[2],ids)[0]
    return out
def simulate(key):
    tag,rep=key
    cal=tag=="calibration"
    rng=np.random.default_rng(np.random.SeedSequence([SEED,3 if cal else 2,rep]))
    shocks=-np.log(rng.standard_exponential((1 if cal else 2,N)))
    scores=inputs()[-1]
    draws=[np.argpartition(shocks+s,-K,axis=1)[:,-K:] for s in (scores[:1] if cal else scores)]
    rows=[]
    for idx,win in enumerate(draws):
        assert win.shape[1]==K and np.unique(win[0]).size==K
        out={"rep":rep,"truth":MODELS[idx]}
        out.update(fit_three(np.sort(win[0]),None if cal else np.sort(win[1]),rep%100==0))
        if not cal:
            for m,ww in zip(MODELS,draws):
                out["swaps_vs_"+m]=K-np.intersect1d(win[0],ww[0],assume_unique=True).size
        rows.append(out)
    return tag,rows
def run():
    audit=validate()
    info=dict(population=N,capacity=K,T=T,gamma=GAMMA,theta=THETA,truth=MODELS,lambda_truth=[0,1,1],
      seed=SEED,seed_sequence="root, stream (2 paired replays / 3 null calibration), replication",
      repetitions=REPS,calibration=CAL,order_statistic_1based=3800,alpha=.05,
      check=audit,numpy=np.__version__,pandas=pd.__version__,scipy=scipy.__version__,
      files={os.path.relpath(p,OUT):sha(p) for p in [FILE,ROSTERS,OLD_RUN,PREV/"replications.csv",INPUTS/"settings.json",OUT/"design.md",Path(__file__)]})
    print(audit,flush=True)
    if "--check" in sys.argv:
        t=time.monotonic()
        print(simulate(("replays",0)))
        print('Sec/3',time.monotonic()-t)
        return
    path=OUT/'settings.json'
    if path.exists(): assert json.loads(path.read_text())==info,"Analysis files changed. Use a new directory."
    else: path.write_text(json.dumps(info,indent=2)+'\n')
    todo=[]
    files={};writers={}
    for tag,n in [("calibration",CAL),("replays",REPS)]:
        p=OUT/(tag+'.csv')
        done=set()
        if p.exists() and p.stat().st_size:
            t=pd.read_csv(p)
            assert not t.isna().any().any() and not t.duplicated(['rep','truth']).any()
            assert t.groupby('rep').size().eq(1 if tag=='calibration' else 3).all()
            done=set(t.rep)
        todo.extend((tag,i) for i in range(n) if i not in done)
        files[tag]=p.open("a",newline="")
    start=time.monotonic()
    with ProcessPoolExecutor(max_workers=4) as pool:
        for i,(tag,rows) in enumerate(pool.map(simulate,todo,chunksize=8),1):
            if tag not in writers:
                writers[tag]=csv.DictWriter(files[tag],fieldnames=list(rows[0]))
                if not files[tag].tell(): writers[tag].writeheader()
            writers[tag].writerows(rows);files[tag].flush()
            if i%500==0:print(i,"of",len(todo),"seconds",round(time.monotonic()-start,1),flush=True)
    for f in files.values(): f.close()
    print("Complete",flush=True)
if __name__=="__main__": run()

