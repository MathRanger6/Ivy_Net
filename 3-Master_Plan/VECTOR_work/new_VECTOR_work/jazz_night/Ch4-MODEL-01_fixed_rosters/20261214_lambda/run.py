"""Repeat the preregistered fixed-roster lambda comparison using the frozen inputs."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

OUT = Path(__file__).resolve().parent
JAZZ = OUT.parents[1]
RP = JAZZ.parent / "manuscript_figures/section_4_5/roster_pressure_comparison"
PREV = JAZZ / "MBB-TOP7-01_top7_pair"
JN = JAZZ / "08_JN03_stochastic_gibbs"
sys.path.insert(0, str(RP))
from roster_pressure_analysis import add_roster_pressure

ARMS = [0., .5, 1.]
T = .7
K = 615
REPS = 12_000
SEED = 20261214
KEYS = ["athlete_id", "team_id", "season"]
files = dict(candidates=JAZZ / "04_canonical_naive/canonical_player_membership.csv.gz",
             all_rosters=RP / "cache/all.pkl", historical=JN / "gibbs_t_sweep_bin_rates.csv",
             band=PREV / "bands_1_2_vs_2_3_EW8_membership.csv.gz",
             bins=PREV / "bands_1_2_vs_2_3_EW8_counts.csv",
             settings=PREV / "bands_1_2_vs_2_3_EW8_provenance.json")
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(files["all_rosters"]) == json.loads((RP / "cache/source_manifest.json").read_text())["cache_sha256"]["all"]
canonical = pd.read_csv(files["candidates"])
band = pd.read_csv(files["band"])
ref = pd.read_csv(files["bins"]).sort_values(["own_band", "bin"]).reset_index(drop=True)
meta = json.loads(files["settings"].read_text())
assert sha(files["candidates"]) in meta["source_sha256"].values()
assert len(canonical) == canonical.athlete_id.nunique() == 22795 and canonical.Y_draft.sum() == K
theta = canonical.perf.quantile(.9)
full = add_roster_pressure(pd.read_pickle(files["all_rosters"]), theta, 2.)
full["roster"] = full.groupby(["team_id","season"]).ngroup()
d = canonical.merge(full[KEYS + ["perf","Y_draft","roster","roster_n","rp_shared","poolq_loo"]],on=KEYS,
                    validate="one_to_one", how="left", suffixes=("","_full"))
assert np.allclose(d.perf,d.perf_full) and np.array_equal(d.Y_draft,d.Y_draft_full)
d = d.merge(band[KEYS+["own_band","peer_bin","poolq_loo","perf","minutes","Y_draft"]],on=KEYS,how="left",
            validate="one_to_one",suffixes=("","_band"))
assert np.array_equal(d.athlete_id,canonical.athlete_id)
inside = d.own_band.notna()
assert np.array_equal(inside, (d.perf>=1)&(d.perf<3))
for c in ["poolq_loo","perf","minutes","Y_draft"]:
    assert np.allclose(d.loc[inside,c],d.loc[inside,c+"_band"])
assert np.array_equal(pd.cut(d.loc[inside,"poolq_loo"],meta["peer_edges"],labels=False,include_lowest=True)+1,d.loc[inside,"peer_bin"])
d["cell"] = 16
d.loc[inside,"cell"] = ((d.loc[inside,"perf"]>=2)*8 + d.loc[inside,"peer_bin"]-1).astype(int)
cells=d.cell.to_numpy(dtype=int)
n=ref.n.to_numpy()
assert np.array_equal(np.bincount(cells)[:16],n)
assert np.array_equal(np.bincount(cells,weights=d.Y_draft)[:16], ref.drafts)
for c,stat in [("minutes","median"),("roster","nunique"),("rp_shared","mean"),("perf","mean")]:
    ref[c+"_"+stat]=d.loc[inside].groupby("cell")[c].agg(stat).values
assert np.allclose(ref.perf_mean,ref.own_mean)
scores=np.array([(d.perf-a*d.rp_shared).to_numpy()/T for a in ARMS])
quantiles=d.bin.to_numpy(dtype=int)-1
quantile_n=np.bincount(quantiles)
rng=np.random.default_rng(SEED)
counts=np.zeros((REPS,len(ARMS),16),dtype=np.int16)
swapped=np.zeros((REPS,len(ARMS)),dtype=np.int16)
baseline=np.zeros((REPS,16),dtype=np.int16)
for rep in range(REPS):
    # One exponential clock per candidate. The K earliest clocks sample without replacement
    # with instantaneous rates exp(score/T). The same clocks couple all three arms.
    shock=-np.log(rng.standard_exponential(len(d)))
    winners=np.argpartition(scores+shock,-K,axis=1)[:,-K:]
    selected0=np.zeros(len(d),dtype=bool)
    selected0[winners[0]]=True
    baseline[rep]=np.bincount(quantiles[winners[0]],minlength=16)
    for arm,ids in enumerate(winners):
        counts[rep,arm]=np.bincount(cells[ids],minlength=17)[:16]
        swapped[rep,arm]=K-selected0[ids].sum()
    if rep==0:
        assert all(len(np.unique(ids))==K for ids in winners)
        assert np.array_equal(np.sort(winners[0]),np.sort(np.argpartition(scores[0]+shock,-K)[-K:]))
assert (baseline.sum(axis=1)==K).all() and not swapped[:,0].any()
# Independent historical stream, binwise validation on corrected JN-03's own-performance axis.
hist=pd.read_csv(files["historical"]).query("t_sel == 0.7").sort_values("bin")
old=hist.gibbs_mean_inclusion.to_numpy()
b=baseline/quantile_n
# Both runs have 12,000 independent selections, same generating distribution.
se=b.std(axis=0,ddof=1)*np.sqrt(2/REPS)
z=np.abs(b.mean(axis=0)-old)/se
assert z.max()<4.0, z
pd.DataFrame(dict(bin=hist.bin,JN03=old,rerun=b.mean(axis=0),difference=b.mean(axis=0)-old,combined_mc_se=se)).to_csv(OUT/"baseline_validation.csv",index=False)
rate=counts/n
def summary(x):
    mean=x.mean(axis=0)
    half=1.96*x.std(axis=0,ddof=1)/np.sqrt(REPS)
    return mean,mean-half,mean+half
bin_rows=[]; paired=[]
for arm,a in enumerate(ARMS):
    rows=ref.copy();rows["lambda"]=a
    for key,x in [("modeled",rate[:,arm]),("paired_change",rate[:,arm]-rate[:,0])]:
        rows[key],rows[key+"_mc_low"],rows[key+"_mc_high"]=summary(x)
    rows["avg_selected_count"]=counts[:,arm].mean(axis=0)
    bin_rows.append(rows)
    # How much the last-minus-penultimate bin difference changes in the upper band.
    gaps=rate[:,arm,15]-rate[:,arm,14]
    baseline_gap=rate[:,0,15]-rate[:,0,14]
    for name,x in [("upper_B8_minus_B7",gaps),("upper_gap_change_from_lambda0",gaps-baseline_gap),("places_replaced",swapped[:,arm])]:
        mean,lo,hi=summary(x);paired.append(dict(arm=a,measure=name,mean=mean,mc_low=lo,mc_high=hi))
pd.concat(bin_rows).to_csv(OUT/"bin_results.csv",index=False)
pd.DataFrame(paired).to_csv(OUT/"paired_results.csv",index=False)
d[KEYS+["perf","minutes","Y_draft","poolq_loo","rp_shared","roster_n","own_band","peer_bin"]].to_csv(OUT/"candidate_inputs.csv.gz",index=False)
settings=dict(theta=float(theta),gamma=2,temperature=T,lambda_values=ARMS,repetitions=REPS,seed=SEED,
              candidate_count=len(d),selection_capacity=K,roster_rows=len(full),roster_count=full.roster.nunique(),
              pressure_quantiles=d.rp_shared.quantile([0,.1,.5,.9,1]).to_dict(),
              baseline_max_abs_z=z.max(),baseline_max_abs_pp=100*np.max(np.abs(b.mean(axis=0)-old)),
              sources={str(p.relative_to(JAZZ.parent)):sha(p) for p in files.values()})
(OUT/"settings.json").write_text(json.dumps(settings,indent=2)+'\n')
print(json.dumps(settings,indent=1)[:790],flush=True)
