"""Post hoc diagnostic. Tell the fitter pressure exists. Free only lambda or only temperature."""
from run import OUT,N,K,T,REPS,SEED,inputs,evidence,MODELS,fit,ProcessPoolExecutor,sha
import numpy as np
import pandas as pd
from scipy.optimize import brentq
import json,csv
from scipy.stats import norm
def one_dim(x,ids,sd,mode):
    if mode=="T":
        # temperature free, pressure fixed to 1
        fixed=(x[:,0]-sd*x[:,1])[:,None]
        b=brentq(lambda r:evidence(np.array([r]),fixed,ids)[1][0],.15,6.,xtol=1.e-11)
        ll,g=evidence(np.array([b]),fixed,ids)
        assert abs(g[0])<1.e-6
        return ll,1./b
    # temperature fixed to 0.70, nonnegative lambda free
    def ev(lam):
        return evidence(np.array([1./T,-sd*lam/T]),x,ids)
    lam=0. if ev(0.)[1][1]>=0 else brentq(lambda r:ev(r)[1][1],0.,16.,xtol=1.e-11)
    ll,g=ev(lam)
    assert (abs(g[1])<1.e-6 or (lam==0 and g[1]>=0)) and lam<16
    return ll,lam
def trial(i):
    xs,sds,params,scores=inputs()
    rng=np.random.default_rng(np.random.SeedSequence([SEED,2,i]))
    shock=-np.log(rng.standard_exponential(N))
    rows=[]
    for index in [1,2]:
        winners=np.sort(np.argpartition(shock+scores[index],-K)[-K:])
        row=dict(rep=i,truth=MODELS[index])
        oracle=[evidence(params[j],xs[j],winners)[0] for j in [1,2]]
        row["oracle"]=oracle[0]-oracle[1]
        for mode in ['lambda','T']:
            a,b=[one_dim(xs[j],winners,sds[j],mode) for j in (1,2)]
            assert a[0]>=oracle[0]-1e-7 and b[0]>=oracle[1]-1e-7
            row[mode]=a[0]-b[0]
            row[mode+'_full']=a[1];row[mode+'_loo']=b[1]
        rows.append(row)
    return rows
def main():
    p=OUT/'single_parameter_trials.csv'
    hashes={f.name:sha(f) for f in [OUT/'run.py',OUT/'settings.json',OUT/'replays.csv',OUT/'isolate.py']}
    chk=OUT/'single_parameter_checks.json'
    if chk.exists():assert json.loads(chk.read_text())['inputs']==hashes
    else:chk.write_text(json.dumps(dict(inputs=hashes),indent=2)+'\n')
    done=set()
    if p.exists() and p.stat().st_size:
        finished=pd.read_csv(p)
        assert finished.groupby('rep').size().eq(2).all() and not finished.isna().any().any()
        done=set(finished.rep)
    with p.open('a',newline="") as f,ProcessPoolExecutor(max_workers=4) as pool:
        writer=None
        for batch in pool.map(trial,(i for i in range(REPS) if i not in done),chunksize=8):
            if writer is None:
                writer=csv.DictWriter(f,fieldnames=list(batch[0]))
                if not f.tell():writer.writeheader()
            writer.writerows(batch);f.flush()
    trials=pd.read_csv(p)
    data=pd.read_csv(OUT/'replays.csv',keep_default_na=False)
    data=trials.merge(data,on=['rep','truth'],suffixes=('_isolated',''),validate="1:1")
    assert len(data)==2*REPS and not data.isna().any().any()
    np.testing.assert_allclose(data.oracle,data.known_full_minus_loo,atol=1.e-8,rtol=0)
    data['both']=(data.lr_full-data.lr_loo)/2
    rows=[]
    for truth,g in data.groupby("truth"):
        for mode in ["oracle","lambda","T","both"]:
            margin=g[mode]*(1 if truth=='full' else -1)
            score=(margin>1.e-8).astype(float)+.5*margin.abs().le(1.e-8)
            half=norm.ppf(.975)*score.std()/np.sqrt(len(score))
            row=dict(truth=truth,free=mode,wins=(margin>1.e-8).sum(),ties=(margin.abs()<=1.e-8).sum(),losses=(margin< -1.e-8).sum(),
                accuracy=score.mean(),lo=score.mean()-half,hi=score.mean()+half,margin=margin.mean())
            for label in ['T_full','T_loo','lambda_full','lambda_loo']:
                row['median_'+label]=g[label].median() if mode=="both" else (g[label+'_isolated'].median() if label.startswith(mode+'_') else (1. if label.startswith("lambda") else T))
            rows.append(row)
    out=pd.DataFrame(rows)
    prior=pd.read_csv(OUT/'head_to_head.csv')
    for mode,cond in [('both','force_fitted'),('oracle','known_parameters')]:
        np.testing.assert_allclose(out[out.free==mode].accuracy,prior[prior.comparison==cond].accuracy)
    out.to_csv(OUT/'single_parameter_summary.csv',index=False)
    print(out.round(5).to_string(index=False))
if __name__=="__main__":main()

