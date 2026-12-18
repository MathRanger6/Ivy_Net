"""Summarize replacement fractions and evaluate the chosen thresholds out of sample."""
from run import *
import csv
from scipy.stats import t as student
D=np.load(out/'replacements.npz')['D']
L=len(GRID)
assert D.shape==(R,2,2,len(K),L+len(K))
assert np.array_equal(D[...,60],D[...,L])
def save(name,rows):
    with open(out/name,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
def ci(x):
    e=student.ppf(.975,len(x)-1)*x.std(ddof=1)/np.sqrt(len(x))
    return [x.mean(),x.mean()-e,x.mean()+e]
def band(v):
    return np.quantile(v,[.025,.975],method='inverted_cdf')
def add(row,key,x):
    row[key],row[key+'_lo'],row[key+'_hi']=ci(x)
def analyze():
    summary=[]; curves=[]; differences=[]
    rng=np.random.default_rng(71253)
    weights=rng.multinomial(TRAIN,np.full(TRAIN,1/TRAIN),size=600).astype(float)
    for g,group in enumerate(GROUPS):
        for t,temp in enumerate(TEMPS):
            for j,k in enumerate(K):
                row=dict(assignment=group,temperature=temp,K=k,capacity_pct=100*k/N,benchmark_theta=Q[j])
                train=D[:TRAIN,g,t,j,:L].astype(float)*100/k
                check=D[TRAIN:,g,t,j].astype(float)*100/k
                mean=train.mean(0)
                peak=mean.argmax()
                assert 0<peak<L-1
                near=GRID[mean>=.98*mean[peak]]
                assert np.all(np.diff(near)<.051)
                boot=GRID[(weights@train).argmax(1)]
                if j==0: b0=boot
                row.update(theta=GRID[peak],theta_percentile=(A<GRID[peak]).mean()*100,within_2pct_low=near.min(),
                    within_2pct_high=near.max(),bootstrap_lo=band(boot)[0],bootstrap_hi=band(boot)[1],
                    shift_lo=band(boot-b0)[0],shift_hi=band(boot-b0)[1],
                    search_max_pct=mean[peak],mean_check_places=check[:,peak].mean()*k/100)
                for label,r in [('chosen_pct',check[:,peak]),('median_pct',check[:,60]),('benchmark_pct',check[:,L+j]),
                       ('vs_median_pp',check[:,peak]-check[:,60]),('vs_benchmark_pp',check[:,peak]-check[:,L+j])]:
                    add(row,label,r)
                if j==0: initial=check[:,peak]-check[:,60]
                add(row,'change_in_advantage_over_median_pp',check[:,peak]-check[:,60]-initial)
                summary.append(row)
                low,high=student.interval(.95,TRAIN-1,loc=mean,scale=np.maximum(1e-12,train.std(0,ddof=1)/np.sqrt(TRAIN)))
                for i,x in enumerate(GRID):
                    curves.append(dict(assignment=group,temperature=temp,K=k,theta=x,search_pct=mean[i],lo=low[i],hi=high[i]))
    save('summary.csv',summary)
    save('curves.csv',curves)
    for r in summary:
        if r['K'] in (1500,600,81,30):
            print(r['assignment'],r['temperature'],r['K'],' '.join(f'{r[q]:.3f}' for q in ['theta','bootstrap_lo','bootstrap_hi','shift_lo','shift_hi','chosen_pct','median_pct','benchmark_pct','vs_median_pp_lo','vs_median_pp_hi','vs_benchmark_pp_lo','vs_benchmark_pp_hi','mean_check_places']))
if __name__=='__main__': analyze()
