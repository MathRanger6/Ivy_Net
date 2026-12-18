"""Synthetic Chapter 4 capacity x threshold experiment. Python 3, NumPy, SciPy."""
from pathlib import Path
import json, sys, time, os
import numpy as np
from scipy.special import expit, ndtri
from concurrent.futures import ThreadPoolExecutor

out=Path(__file__).resolve().parent
N=3000
M=12
R=2000
TRAIN=1500
K=np.array([1500,1200,900,600,300,150,81,60,30])
GRID=np.arange(-60,61)/20
A=ndtri((np.arange(N)+.5)/N)
Q=np.quantile(A,1-K/N,method="linear")
THETA=np.r_[GRID,Q]
SHARP=2.
SEED=20261217
TEMPS=[0.,.7]
GROUPS=["random","similar"]
V=expit(SHARP*(A[:,None]-THETA))
def simulate(rep):
    rng=np.random.default_rng([SEED,rep])
    rosters=[rng.permutation(N),np.argsort(.75*A+np.sqrt(1-.75**2)*rng.normal(size=N))]
    noise=-np.log(rng.standard_exponential(N))
    result=np.empty((2,2,len(K),len(THETA)),np.int16)
    for g,order in enumerate(rosters):
        c=V[order].reshape(-1,M,len(THETA)).mean(1)
        group=np.empty(N,np.int32)
        group[order]=np.arange(N)//M
        pressure=c.T[:,group]
        for t,temp in enumerate(TEMPS):
            baseline=A+temp*noise
            base_rank=np.argsort(np.argsort(-baseline))
            adj=baseline[None,:]-pressure
            ranks=base_rank[np.argsort(-adj,axis=1)[:,:K.max()]]
            for j,k in enumerate(K):
                result[g,t,j]=(ranks[:,:k]>=k).sum(axis=1)
            if rep<2:
                for ix in [0,60,90,len(THETA)-1]:
                    by_person=expit(SHARP*(A-THETA[ix]))
                    avg=np.bincount(group,weights=by_person)/M
                    assert np.allclose(avg[group],pressure[ix])
                    for j,k in enumerate(K):
                        before=set(np.argpartition(-baseline,k)[:k])
                        after=set(np.argpartition(-(baseline-avg[group]),k)[:k])
                        assert len(before-after)==len(after-before)==result[g,t,j,ix]
                assert np.array_equal(base_rank[np.argsort(-(baseline-.123))],np.arange(N))
    return result
if __name__=='__main__':
    start=time.monotonic()
    n=int(sys.argv[1]) if len(sys.argv)>1 else R
    with ThreadPoolExecutor(max_workers=5) as pool:
        chunks=[]
        for i,x in enumerate(pool.map(simulate,range(n))):
            chunks.append(x)
            if (i+1)%250==0:print(i+1,round(time.monotonic()-start,1),flush=True)
    d=np.stack(chunks)
    assert (d>=0).all() and (d<=K[:,None]).all()
    if n==R:
        np.savez_compressed(out/'replacements.npz',D=d,K=K,theta=THETA,A=A)
        (out/'settings.json').write_text(json.dumps(dict(seed=SEED,N=N,group_size=M,assignment=GROUPS,temperatures=TEMPS,
            gamma=SHARP,penalty=[0,1],K=K.tolist(),theta=GRID.tolist(),benchmark=Q.tolist(),repetitions=R,
            search=TRAIN,check=R-TRAIN,numpy=np.__version__,python=sys.version,axes=['rep','assignment','temperature','K','theta (grid followed by benchmark thresholds)']),indent=2))
    print('done',d.shape,time.monotonic()-start)
