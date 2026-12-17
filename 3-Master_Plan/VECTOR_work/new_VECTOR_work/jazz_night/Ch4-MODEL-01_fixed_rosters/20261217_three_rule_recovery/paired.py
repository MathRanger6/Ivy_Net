"""Paired comparisons using identical simulated lists across estimator settings."""
from pathlib import Path
import numpy as np, pandas as pd
base=Path(__file__).resolve().parent
s=pd.read_csv(base/'single_parameter_trials.csv',keep_default_na=False)
d=pd.read_csv(base/'replays.csv',keep_default_na=False)
z=s.merge(d[['rep','truth','lr_full','lr_loo']],on=['rep','truth'],validate='1:1')
z['both']=(z.lr_full-z.lr_loo)/2
assert z.shape[0]==4000 and z.groupby('rep').size().eq(2).all()
records=[]
for m in ['oracle','lambda','T','both']:
    x=z[m]*np.where(z.truth=='full',1,-1)
    z[m]=1.*(x>1e-8)+.5*(np.abs(x)<=1e-8)
for label,g in [('full',z[z.truth=='full']),('loo',z[z.truth=='loo']),('equal_weight',z.groupby('rep')[['oracle','lambda','T','both']].mean())]:
    for m,ref in [('oracle',None),('lambda',None),('T',None),('both',None),('lambda','oracle'),('T','oracle'),('T','lambda'),('both','lambda'),('both','T')]:
        value=(g[m]-(g[ref] if ref else 0))*100
        h=1.96*value.std(ddof=1)/np.sqrt(len(value))
        records.append(dict(truth=label,change=m+('_minus_'+ref if ref else ''),percent_or_pp=value.mean(),mc_low=value.mean()-h,mc_high=value.mean()+h))
result=pd.DataFrame(records)
result.to_csv(base/'paired_changes.csv',index=False)
print(result.round(3).to_string(index=False))
