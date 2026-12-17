"""Verify published inputs, holdout identity and the numerical example. Optional replay of the 14 December analysis."""
from pathlib import Path
import hashlib, json, gzip, sys
import pandas as pd
import numpy as np
out=Path(__file__).resolve().parent
old=out.parent/'20261214_observed_holdout'
def csv(p):return pd.read_csv(p,float_precision="round_trip")
settings=json.loads((out/"settings.json").read_text())
for k,h in settings["files"].items():
    assert hashlib.sha256((out.parents[5]/k).read_bytes()).hexdigest()==h,k
r=csv(old/"heldout_predictions.csv.gz")
d=csv(out/"heldout_predictions.csv.gz")
keys=["athlete_id","team_id","season"]
assert not d.duplicated(["athlete_id"]).any()
assert d[keys+["outcome","perf","pressure","p_own"]].equals(r[keys+["outcome","perf","pressure","p_own"]])
assert np.array_equal(r.p_penalty,d.p_full) and np.array_equal(d.p_own,d.p_full) and np.array_equal(d.p_full,d.p_loo)
assert (d.loo_pressure-d.pressure).abs().min()>1e-12
assert np.max(abs((d.pressure*d.roster_n-d.competitive_relevance)/(d.roster_n-1)-d.loo_pressure))<1e-12
assert (len(d),int(d.outcome.sum()))==(9233,273)
primary=d[d.season.between(2018,2020)]
assert (len(primary),int(primary.outcome.sum()),primary.team_id.nunique())==(4961,150,354)
c=primary.loc[(primary.roster_n==12)&(primary.perf>=1)&(primary.perf<2)].sort_values("perf")
assert len(c)==189
example=c.iloc[len(c)//2]
assert example.perf==c.perf.median() and (c.perf==example.perf).sum()==1
ex=dict(season=int(example.season),roster_size=int(example.roster_n),reference_n=len(c),
        selection_rule="Median standardized performance among players on 12-player teams in [1,2) SD in 2018–2020",
        **{k:float(example[k]) for k in ['perf','competitive_relevance','pressure','loo_pressure','p_own','p_full','p_loo']})
assert round(100*ex["p_loo"],2)==6.81
for scope,g in [("primary",primary),("endpoint",d[d.season==2021])]:
    scores=csv(out/"heldout_scores.csv").query("scope==@scope").set_index("model")
    for k in scores.index:
        assert abs(np.mean((g["p_"+k]-g.outcome)**2)-scores.loc[k,"brier"])<1e-14
(out/"worked_example.json").write_text(json.dumps(ex,indent=2))
print("Verified saved inputs, held-out rows and prediction errors.",json.dumps(ex,indent=2))
if len(sys.argv)>1:
    scratch=Path(sys.argv[1]).resolve()
    assert scratch!=old
    for path in old.glob("*.csv*"):
        def read(p): return gzip.decompress(p.read_bytes()) if p.suffix==".gz" else p.read_bytes()
        assert read(path)==read(scratch/path.name),path.name
        print("Earlier replay reproduced",path.name)

