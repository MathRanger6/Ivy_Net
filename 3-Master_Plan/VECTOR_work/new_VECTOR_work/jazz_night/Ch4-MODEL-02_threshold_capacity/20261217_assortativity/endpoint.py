"""Follow-up on weighted turnover at perfect sorting. Paired check, fixed median."""
from run import *
import csv
p=expit(2*A).reshape(B,M).mean(1).repeat(M)
rows=[]
for start in range(TRAIN,R,100):
    d=np.load(out/f'block_{start:04}.npz')['D']
    for i in range(start,start+100):
        rng=np.random.default_rng([SEED,i])
        rng.normal(size=N)
        baseline=A-.7*np.log(rng.standard_exponential(N))
        w0=np.argsort(-baseline)[:81]
        w1=np.argsort(-(baseline-p))[:81]
        leave=np.setdiff1d(w0,w1)
        enter=np.setdiff1d(w1,w0)
        assert len(leave)==len(enter)==d[i-start,-1,1,6,60]
        assert p[leave].sum()+1e-10>=p[enter].sum()
        rows.append([i,len(leave),A[leave].sum(),A[enter].sum(),p[leave].sum(),p[enter].sum()])
with open(out/'perfect_sort_check.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['rep','places','exiting_A_sum','entering_A_sum','exiting_pressure_sum','entering_pressure_sum']);w.writerows(rows)
values=np.sum(rows,axis=0)
print('changes, mean per draw, mean A and pressure lost/gained',values[1],values[1]/len(rows),values[2:]/values[1])
