"""Summarize search and independent trials, with paired endpoint comparisons."""
from run import *
from scipy.stats import t as student
import csv
def save(name,rows):
    with open(out/name,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader();w.writerows(rows)
def read():
    files=[out/f'block_{i:04}.npz' for i in range(0,R,100)]
    return [np.concatenate([np.load(p)[name] for p in files]) for name in ['D','roster','local']]
def add(row,label,vals,tests=1):
    mean=vals.mean()
    margin=student.ppf(1-.025/tests,len(vals)-1)*vals.std(ddof=1)/np.sqrt(len(vals))
    row.update({label:mean,label+'_lo':mean-margin,label+'_hi':mean+margin})
def summarize():
    D,ro,loc=read()
    assert D.shape==(R,21,2,9,130)
    rows=[];tests=[];geometry=[]
    H=ro[TRAIN:,:,0].mean(0)
    assert np.all(np.diff(H)>0)
    for i,a in enumerate(ALPHA):
        r=dict(a=a,H=H[i])
        for col,name in enumerate(['sort','pair_overlap','other_ranges','interval_width']):
            add(r,name,ro[TRAIN:,i,col])
        geometry.append(r)
    save('overlap.csv',geometry)
    for t,temp in enumerate(TEMP):
        for j,k in enumerate(K):
            avg=D[:TRAIN,:,t,j,:].mean(0)*100/k
            best=avg[:,:121].argmax(-1)
            predicted=np.abs(GRID[None,:]-loc[:TRAIN,:,t,j,1].mean(0)[:,None]).argmin(1)
            ix=np.arange(len(ALPHA))
            ii={'median':np.full(len(ix),60),'capacity':np.full(len(ix),121+j),'optimized':best,'predicted':predicted}
            train={name:avg[ix,ids] for name,ids in ii.items()}
            hold={name:D[TRAIN:,:,t,j,:][:,ix,ids]*100./k for name,ids in ii.items()}
            for i,a in enumerate(ALPHA):
                row=dict(temperature=temp,K=k,a=a,H=H[i],capacity_pct=100*k/N,q_theta=Q[j],
                         optimized_theta=GRID[best[i]],predicted_theta=GRID[predicted[i]],pair_overlap=geometry[i]['pair_overlap'],
                         all_other=geometry[i]['other_ranges'])
                for l,name in enumerate(['margin_other','peer_mean','own_mean','pressure_sd']):
                    row[name]=loc[TRAIN:,i,t,j,l].mean()
                row['margin_other_search']=loc[:TRAIN,i,t,j,0].mean()
                for name in ii:
                    row[name+'_train']=train[name][i]
                    add(row,name,hold[name][:,i])
                for name in ['median','capacity','optimized']:
                    add(row,'prediction_minus_'+name,hold['predicted'][:,i]-hold[name][:,i])
                rows.append(row)
            for name in ii:
                peak=int(np.argmax(train[name][1:-1]))+1
                y=hold[name]
                all_best=train[name].argmax()
                r=dict(temperature=temp,K=k,rule=name,search_best_a=ALPHA[all_best],interior_a=ALPHA[peak],interior_H=H[peak],
                       pair_overlap=geometry[peak]['pair_overlap'],margin_other=loc[TRAIN:,peak,t,j,0].mean(),
                       theta=TH[ii[name][peak]],random=y[:,0].mean(),interior=y[:,peak].mean(),sorted=y[:,-1].mean())
                family=4 if name=='median' and k==81 else 36
                r['family_size']=family
                add(r,'vs_random',y[:,peak]-y[:,0],family)
                add(r,'vs_sorted',y[:,peak]-y[:,-1],family)
                r['clears_both']=int(min(r['vs_random_lo'],r['vs_sorted_lo'])>0)
                tests.append(r)
    save('results.csv',rows)
    save('endpoint_tests.csv',tests)
    print('T    K   rule   a   H     random%  interior%  sorted%    adjusted CI vs random / vs sorted')
    for r in tests:
        if r['K']==81 or r['rule']=='median':
            print(r['temperature'],r['K'],r['rule'],r['interior_a'],' '.join(f'{r[q]:.3f}' for q in ['interior_H','random','interior','sorted','vs_random_lo','vs_random_hi','vs_sorted_lo','vs_sorted_hi']),r['clears_both'])
    for t in TEMP:
        for name in ii:
            print(t,name, [int(r['K']) for r in tests if r['temperature']==t and r['rule']==name and r['clears_both']])
    print('Search at boundaries',[(r['K'],r['temperature'],r['a'],r['optimized_theta'],r['optimized_train']) for r in rows if abs(r['optimized_theta'])>=3])
if __name__=='__main__':summarize()
