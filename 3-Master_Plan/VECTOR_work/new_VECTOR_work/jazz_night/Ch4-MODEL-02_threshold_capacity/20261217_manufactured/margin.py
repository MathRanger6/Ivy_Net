"""Follow-up after seeing curves: teammates of ten just inside and ten just outside."""
from run import *
import csv
total=np.zeros((2,2,len(K),2))
cuts=np.arange(-10,10)+K[:,None]
for rep in range(TRAIN,R):
    rng=np.random.default_rng([SEED,rep])
    rosters=[rng.permutation(N),np.argsort(.75*A+np.sqrt(1-.75**2)*rng.normal(size=N))]
    noise=-np.log(rng.standard_exponential(N))
    for g,order in enumerate(rosters):
        sums=np.empty(N)
        sums[order]=np.repeat(A[order].reshape(-1,M).sum(1),M)
        mates=(sums-A)/(M-1)
        for t,temp in enumerate(TEMPS):
            margin=np.argsort(-(A+temp*noise))[cuts]
            total[g,t,:,0]+=A[margin].mean(axis=1)
            total[g,t,:,1]+=mates[margin].mean(axis=1)
with open(out/'margin.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['assignment','temperature','K','mean_own_performance','mean_other_11'])
    for g,group in enumerate(GROUPS):
        for t,temp in enumerate(TEMPS):
            for j,k in enumerate(K):
                row=[group,temp,k,*(total[g,t,j]/(R-TRAIN))]
                w.writerow(row)
                if k in (1500,81,30): print(group,temp,k,*np.round(row[3:],3))
