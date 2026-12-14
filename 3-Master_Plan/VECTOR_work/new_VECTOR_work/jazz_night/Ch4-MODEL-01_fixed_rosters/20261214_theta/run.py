"""Paired threshold sweep on the frozen full rosters at lambda = 1."""
from pathlib import Path
import hashlib
import json
import sys
import numpy as np
import pandas as pd

out = Path(__file__).resolve().parent
previous = out.parent / "20261214_lambda"
jazz = out.parents[1]
rp = jazz.parent / "manuscript_figures/section_4_5/roster_pressure_comparison"
sys.path.insert(0, str(rp))
from roster_pressure_analysis import add_roster_pressure

settings = json.loads((previous / "settings.json").read_text())
ref = pd.read_csv(previous / "bin_results.csv")
ref = ref.loc[ref["lambda"]==1].sort_values(["own_band","bin"])
keys = ["athlete_id","team_id","season"]
sources = [jazz / "04_canonical_naive/canonical_player_membership.csv.gz",rp / "cache/all.pkl",
           jazz / "MBB-TOP7-01_top7_pair/bands_1_2_vs_2_3_EW8_membership.csv.gz"]
for p in sources:
    assert hashlib.sha256(p.read_bytes()).hexdigest()==settings["sources"][str(p.relative_to(jazz.parent))]
d = pd.read_csv(sources[0])
rosters = pd.read_pickle(sources[1])
ix = pd.MultiIndex.from_frame(d[keys])
assert ix.is_unique and len(d)==d.athlete_id.nunique()==22795
b = pd.read_csv(sources[2]).set_index(keys).reindex(ix)
inside = b.own_band.notna().to_numpy()
assert np.array_equal(inside,(d.perf>=1)&(d.perf<3))
assert np.allclose(d.perf[inside],b.perf[inside]) and np.array_equal(d.Y_draft[inside],b.Y_draft[inside])
cells = np.full(len(d),16)
cells[inside] = 8*(d.perf.to_numpy()[inside]>=2)+b.peer_bin.to_numpy()[inside]-1
n = np.bincount(cells)[:16]
assert np.array_equal(n,ref.n) and np.array_equal(np.bincount(cells,weights=d.Y_draft)[:16],ref.drafts)
qs = [80,90,98]
gamma,temp,k,reps = (settings[s] for s in ("gamma","temperature","selection_capacity","repetitions"))
thresholds = d.perf.quantile(np.array(qs)/100).to_numpy()
pressure = []
for theta in thresholds:
    panel = add_roster_pressure(rosters,theta,gamma).set_index(keys).loc[ix]
    assert np.allclose(panel.perf,d.perf) and np.allclose(panel.poolq_loo[inside],b.poolq_loo[inside])
    pressure.append(panel.rp_shared.to_numpy())
pressure = np.array(pressure)
assert np.all(np.diff(pressure,axis=0)<0)
scores = (d.perf.to_numpy()-pressure)/temp
rng = np.random.default_rng(settings["seed"])
counts = np.zeros((reps,len(qs),16),dtype=np.int16)
swaps = np.zeros((reps,len(qs)),dtype=np.int16)
for rep in range(reps):
    shock = -np.log(rng.standard_exponential(len(d)))
    winners = np.argpartition(scores+shock,-k,axis=1)[:,-k:]
    selected_ref = np.zeros(len(d),dtype=bool)
    selected_ref[winners[1]] = True
    for arm,ids in enumerate(winners):
        totals = np.bincount(cells[ids],minlength=17)
        assert totals.sum()==k
        counts[rep,arm] = totals[:16]
        swaps[rep,arm] = k-selected_ref[ids].sum()
rates = counts/n
def interval(x):
    mean = x.mean(axis=0)
    half = 1.96*x.std(axis=0,ddof=1)/np.sqrt(reps)
    return mean,mean-half,mean+half
tables=[]; contrasts=[]
for a,q in enumerate(qs):
    tab=ref[["own_band","bin","n","drafts","edge_low","edge_high","rate","ci_low","ci_high","roster_nunique","minutes_median","own_mean"]].copy()
    tab["percentile"]=q
    tab["theta"]=thresholds[a]
    tab["pressure"]=np.bincount(cells,weights=pressure[a])[:16]/n
    tab["modeled"],tab["mc_low"],tab["mc_high"]=interval(rates[:,a])
    tab["change_vs_P90"],tab["change_mc_low"],tab["change_mc_high"]=interval(rates[:,a]-rates[:,1])
    tab["mean_selected_count"]=counts[:,a].mean(axis=0)
    tables.append(tab)
    if q==90:
        for new,old in [("pressure","rp_shared_mean"),("modeled","modeled"),("mc_low","modeled_mc_low"),("mc_high","modeled_mc_high")]:
            assert np.allclose(tab[new],ref[old],rtol=0,atol=1e-13)
    gap=rates[:,a,15]-rates[:,a,14]
    baseline=rates[:,1,15]-rates[:,1,14]
    for label,x in [("upper bin 8 less bin 7",gap),("upper gap change from P90",gap-baseline),("winner replacements vs P90",swaps[:,a])]:
        m,lo,hi=interval(x)
        contrasts.append(dict(percentile=q,contrast=label,mean=m,low=lo,high=hi))
result=pd.concat(tables)
result.to_csv(out/"bin_results.csv",index=False)
pd.DataFrame(contrasts).to_csv(out/"paired_contrasts.csv",index=False)
(out/"settings.json").write_text(json.dumps(dict(quantile_reference="all 22795 final-season candidates, linear quantiles",thresholds=dict(zip(["P80","P90","P98"],thresholds)),lambda_value=1,gamma=gamma,temperature=temp,k=k,reps=reps,seed=settings["seed"],previous_binwise_pressure_and_rate_match_tolerance=1e-13,inputs={str(p.relative_to(jazz.parent)):settings["sources"][str(p.relative_to(jazz.parent))] for p in sources}),indent=2)+"\n")
print(result.query('bin in [1,7,8]')[["own_band","bin","percentile","theta","pressure","modeled"]].round(5).to_string(index=False))
print(pd.DataFrame(contrasts).round(6).to_string(index=False))
