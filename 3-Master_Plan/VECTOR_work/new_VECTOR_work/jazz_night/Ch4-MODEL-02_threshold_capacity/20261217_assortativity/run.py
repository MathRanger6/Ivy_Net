"""Paired sorting experiment. See design.md. Uses no empirical data."""
from pathlib import Path
import numpy as np, sys, time,json
from scipy.special import ndtri, expit
from concurrent.futures import ThreadPoolExecutor
out=Path(__file__).resolve().parent
N,M,B=3000,12,250
R=1200
TRAIN=600
SEED=9172631
K=np.array([1500,1200,900,600,300,150,81,60,30])
A=ndtri((np.arange(N)+.5)/N)
GRID=np.arange(-60,61)/20
Q=np.quantile(A,1-K/N)
TH=np.r_[GRID,Q]
V=expit(2*(A[:,None]-TH))
ALPHA=np.array([0,.1,.2,.3,.4,.5,.55,.6,.65,.7,.75,.8,.85,.9,.925,.95,.975,.99,.995,.999,1])
TEMP=[0.,.7]
window=K[:,None]+np.arange(-10,10)
def run(rep):
    rng=np.random.default_rng([SEED,rep])
    e=rng.standard_normal(N)
    baseline=A[None,:]-np.array(TEMP)[:,None]*np.log(rng.standard_exponential(N))
    before=np.argsort(-baseline,axis=1)
    base_rank=np.argsort(before,axis=1)
    people=before[:,window]
    D=np.zeros((len(ALPHA),2,len(K),len(TH)),np.int16)
    roster=np.empty((len(ALPHA),4))
    local=np.empty((len(ALPHA),2,len(K),4))
    for h,a in enumerate(ALPHA):
        teams=np.argsort(a*A+np.sqrt(1-a*a)*e).reshape(B,M)
        team=np.empty(N,np.int32)
        team[teams.ravel()]=np.arange(N)//M
        mu=A[teams].mean(1)
        lo=teams.min(1); hi=teams.max(1)
        nintersect=(np.searchsorted(np.sort(lo),hi,side="right").sum()-B*(B+1)//2)
        coverage=(np.bincount(lo,minlength=N+1)-np.bincount(hi+1,minlength=N+1)).cumsum()[:N]-1
        roster[h]=[mu.var()/A.var(),nintersect/(B*(B-1)/2),coverage.mean(),(A[hi]-A[lo]).mean()]
        c=V[teams].mean(1)
        pressure=c.T[:,team]
        local[h,...,0]=coverage[people].mean(-1)
        local[h,...,1]=((mu[team[people]]*M-A[people])/(M-1)).mean(-1)
        local[h,...,2]=A[people].mean(-1)
        local[h,...,3]=pressure[60,people].std(-1)
        if rep<2:
            assert nintersect==np.triu((lo[:,None]<=hi)&(hi[:,None]>=lo),1).sum()
            assert coverage.sum()==np.sum(hi-lo+1)-N
            assert np.allclose(mu.var()/A.var(),1-((A-mu[team])**2).sum()/(A**2).sum())
        if h==len(ALPHA)-1: assert nintersect==0 and coverage.max()==0
        for t in range(2):
            scores=baseline[t][None,:]-pressure
            ranks=base_rank[t,np.argsort(-scores,axis=1)[:,:K.max()]]
            for j,k in enumerate(K):
                D[h,t,j]=(ranks[:,:k]>=k).sum(1)
            if rep==0 and h in [0,10,20]:
                for ix in [60,75,97]:
                    p=expit(2*(A-TH[ix]))
                    c0=np.bincount(team,weights=p)/M
                    for j,k in enumerate(K):
                        s1=set(before[t,:k])
                        s2=set(np.argpartition(c0[team]-baseline[t],k)[:k])
                        assert D[h,t,j,ix]==len(s1-s2)==len(s2-s1)
    assert np.array_equal(D[...,60],D[...,121])
    assert (D<=K[:,None]).all()
    return D,roster,local
if __name__=='__main__':
    start=time.perf_counter()
    (out/'settings.json').write_text(json.dumps(dict(seed=SEED,N=N,M=M,n_reps=R,search=TRAIN,theta_grid=GRID.tolist(),q=Q.tolist(),K=K.tolist(),a=ALPHA.tolist(),temperature=TEMP,penalties=[0,1],gamma=2,axes_D=['trial','a','temp','K','theta plus q'],roster=['H','pair_fraction','other_ranges','width'],local=['other_ranges','mean_peers','own','sd_pressure_at_median'],versions=[sys.version,np.__version__]),indent=2))
    with ThreadPoolExecutor(max_workers=6) as pool:
        for start_id in range(0,R,100):
            path=out/f'block_{start_id:04}.npz'
            if path.is_file():continue
            parts=list(pool.map(run,range(start_id,start_id+100)))
            d,ro,loc=map(np.stack,zip(*parts))
            tmp=path.with_suffix('.tmp.npz')
            np.savez_compressed(tmp,D=d,roster=ro,local=loc)
            tmp.replace(path)
            print(start_id+100, round(time.perf_counter()-start,1),flush=True)
