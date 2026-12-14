"""Blind recovery of roster pressure from unordered exact-K winner sets."""
import os
for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","VECLIB_MAXIMUM_THREADS","MKL_NUM_THREADS"):
    os.environ[key] = "1"
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from itertools import permutations
from pathlib import Path
import hashlib, json, sys
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import expit, logsumexp
from scipy.stats import norm

OUT = Path(__file__).resolve().parent
SOURCE = OUT.parent/"20261214_lambda/candidate_inputs.csv.gz"
N = 22795
TEMPERATURE = .7
REPS = 200
SEED = 1094612
DESIGNS = [("Synthetic, 20%",4559),("Synthetic, 2.7%",615),("Basketball inputs, 2.7%",615)]
CRITICAL = norm.ppf(.95)**2

@lru_cache(None)
def inputs(real):
    if real:
        d = pd.read_csv(SOURCE, usecols=["perf","rp_shared"],float_precision="round_trip")
        a, c = d.perf.to_numpy(), d.rp_shared.to_numpy()
    else:
        rng = np.random.default_rng(SEED)
        sizes = rng.integers(9,16,N//9+1)
        group = np.repeat(np.arange(len(sizes)),sizes)[:N]
        if (group==group[-1]).sum()<8:
            group[group==group[-1]]=group[-1]-1
        a = .75*rng.normal(size=len(sizes))[group]+np.sqrt(1-.75**2)*rng.normal(size=N)
        a = (a-a.mean())/a.std()
        relevance = expit(2*(a-np.quantile(a,.9)))
        c = (np.bincount(group,weights=relevance)/np.bincount(group))[group]
    assert len(a)==N and np.isfinite(c).all()
    return np.column_stack((a,(c-c.mean())/c.std())), c.std()

@lru_cache(None)
def quad(nodes):
    return np.polynomial.hermite.hermgauss(nodes)

def evidence(beta,x,winners,nodes=8):
    # Exponential race. Integrate over the arrival of the FIRST unselected player.
    # Conditional on that time, every winner must have arrived earlier.
    score=x@beta
    selected=score[winners]
    mask=np.ones(len(x),dtype=bool);mask[winners]=False
    rest=np.exp(score[mask])
    total=rest.sum()
    rest_x=rest@x[mask]/total
    selw=np.exp(selected)
    def parts(z):
        e=np.exp(-z)
        return z*e/(-np.expm1(-z))
    t=len(winners)/total
    for _ in range(25):
        z=t*selw
        h=parts(z)
        slope=1-t*total+h.sum()
        curvature=t*total-np.sum(h*(1-z-h))
        step=np.clip(slope/curvature,-1,1)
        t*=np.exp(step)
        if abs(step)<1e-12: break
    nodes_x, weights=quad(nodes)
    scale=np.sqrt(2/curvature)
    times=t*np.exp(scale*nodes_x)
    z=times[:,None]*selw
    v=times*total
    log_density=np.log(v)-v+np.log(-np.expm1(-z)).sum(axis=1)
    log_mass=np.log(weights*scale)+nodes_x**2+log_density
    value=logsumexp(log_mass)
    mix=np.exp(log_mass-value)
    grad=(mix@(1-v))*rest_x+(mix@parts(z))@x[winners]
    return value,grad

def fit(x,win):
    def obj(b):
        ll,g=evidence(b,x,win)
        return -ll,-g
    bounds=[(.15,6.)]+([(-1.,1.)] if x.shape[1]==2 else [])
    start=np.array([1.,0.])[:x.shape[1]]
    opt=minimize(obj,start,jac=True,method="L-BFGS-B",bounds=bounds,
        options={"ftol":1e-14,"gtol":1e-4,"maxiter":70,"maxls":50})
    assert np.max(np.abs(opt.jac))<.015 and (opt.success or np.linalg.norm(opt.jac)<.001), (opt.message,opt.jac)
    assert all(lo+1e-5 < b < hi-1e-5 for b,(lo,hi) in zip(opt.x,bounds))
    return opt.x,-opt.fun

def trial(args):
    design,rep=args
    label,k=DESIGNS[design]
    x,sd=inputs(design==2)
    # Common draws for paired truths; same shocks across capacities of synthetic design.
    rng=np.random.default_rng(np.random.SeedSequence([SEED,1+int(design==2),rep]))
    shocks=-np.log(rng.standard_exponential((2,N)))
    rows=[]
    for truth in (0.,1.):
        score=(x[:,0]-truth*x[:,1]*sd)/TEMPERATURE
        train,test=np.argpartition(score+shocks,-k,axis=1)[:,-k:]
        b0,ll0=fit(x[:,:1],train)
        b,ll=fit(x,train)
        estimate=-b[1]/(b[0]*sd)
        # No observed draw order is supplied. Score one independently drawn whole
        # held-out selection at its true capacity using each fitted model.
        gain=evidence(b,x,test)[0]-evidence(b0,x[:,:1],test)[0]
        lr=2*(ll-ll0)
        assert lr >= -1e-6
        rows.append(dict(design=label,k=k,rep=rep,truth=truth,estimate=estimate,
            fitted_t=1/b[0], baseline_t=1/b0[0],lr=lr,
            detected=bool(estimate>0 and lr>CRITICAL),test_log_gain=gain,pressure_sd=sd))
    return rows

def verify():
    x=np.array([[-.8,.5],[.4,-.7],[.6,1.],[1.3,0.],[-1.,1.2]])
    b=np.array([.8,-.4]); w=np.exp(x@b); win=np.array([0,3])
    prob=sum(w[i]/sum(w)*w[j]/(sum(w)-w[i]) for i,j in permutations(win))
    ll,g=evidence(b,x,win,100)
    np.testing.assert_allclose(np.exp(ll),prob,rtol=1e-8)
    for j in range(2):
        delta=np.eye(2)[j]*1e-5
        diff=(evidence(b+delta,x,win,100)[0]-evidence(b-delta,x,win,100)[0])/2e-5
        np.testing.assert_allclose(g[j],diff,atol=1e-7)
    for design,(_,k) in enumerate(DESIGNS):
        x,_=inputs(design==2); ids=np.arange(k); b=np.array([1.4,-.1])
        l8,g8=evidence(b,x,ids,8); l24,g24=evidence(b,x,ids,24)
        np.testing.assert_allclose(l8,l24,rtol=0,atol=1e-7)
        np.testing.assert_allclose(g8,g24,rtol=0,atol=2e-6)

if __name__=="__main__":
    verify()
    if "smoke" in sys.argv:
        print(trial((0,0)));sys.exit(0)
    with ProcessPoolExecutor(max_workers=4) as pool:
        results=pool.map(trial,((d,r) for r in range(REPS) for d in range(3)),chunksize=3)
        rows=[row for pair in results for row in pair]
    data=pd.DataFrame(rows)
    data.to_csv(OUT/"replications.csv",index=False)
    summary=[]
    for (design,truth),d in data.groupby(["design","truth"],sort=False):
        n=len(d); count=int(d.detected.sum());p=count/n;z=norm.ppf(.975)
        center=(p+z*z/(2*n))/(1+z*z/n)
        half=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
        gain=d.test_log_gain; margin=z*gain.std()/np.sqrt(n)
        summary.append(dict(design=design,truth=truth,detected=count,reps=n,detect_rate=p,
            detect_lo=center-half,detect_hi=center+half,median_lambda=d.estimate.median(),
            lambda_p10=d.estimate.quantile(.1),lambda_p90=d.estimate.quantile(.9),
            median_T=d.fitted_t.median(),pressure_sd=d.pressure_sd.iloc[0],
            test_gain=gain.mean(),test_gain_lo=gain.mean()-margin,test_gain_hi=gain.mean()+margin,
            test_win_rate=(gain>0).mean()))
    summary=pd.DataFrame(summary);summary.to_csv(OUT/"summary.csv",index=False)
    (OUT/"settings.json").write_text(json.dumps(dict(root_seed=SEED,N=N,gamma=2,
        theta="90th percentile, frozen chapter value on basketball inputs",T=.7,
        repetitions=REPS,designs=DESIGNS,truth=[0,1],critical_one_sided_LR=CRITICAL,
        basketball_columns=["perf","rp_shared"],source_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest()),indent=2))
    print(summary.round(4).to_string(index=False))
