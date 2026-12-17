"""Post-fit descriptive check for the Alex brief, using only existing forecasts and training cutpoints."""
from pathlib import Path
import numpy as np
import pandas as pd
import json
here=Path(__file__).resolve().parent
d=pd.read_csv(here/"heldout_predictions.csv.gz",float_precision="round_trip").query("season<=2020").copy()
assert d.athlete_id.nunique()==len(d)==4961 and d.outcome.sum()==150
assert (d.p_own==d.p_full).all() and (d.p_loo==d.p_own).all()
q=235/7423
d["base_error"]=(q-d.outcome)**2
d["own_error"]=(d.p_own-d.outcome)**2
d["gain"]=d.base_error-d.own_error
# Resample school IDs together across seasons, conditional on the fitted forecasts.
k=len(d.team_id.unique())
assert k==354
idx=np.unique(d.team_id,return_inverse=True)[1]
counts=np.bincount(idx)
reps=np.random.default_rng(12386).multinomial(k,np.repeat(1/k,k),size=6000)
gain=reps@np.bincount(idx,weights=d.gain)/(reps@counts)
src=pd.read_csv(here.parent/"20261214_lambda/candidate_inputs.csv.gz",float_precision="round_trip")
cut=src.loc[src.season.between(2009,2013),"perf"].quantile(.8)
upper=d.loc[d.perf>=cut]
assert len(upper)==932 and upper.outcome.sum()==107
check=dict(purpose="Descriptive follow-up on the fixed forecasts. No coefficient changes or new validation sample.",
           n=len(d),drafted=int(d.outcome.sum()),training_rate=q,training_rate_brier=d.base_error.mean(),own_brier=d.own_error.mean(),
           gain_over_constant=d.gain.mean(),school_bootstrap_95=np.quantile(gain,[.025,.975]).tolist(),
           gain_by_season=d.groupby("season").gain.mean().to_dict(),schools=k,seed=12386,draws=len(gain),
           own_score_training_p80=cut,above_cutoff=dict(n=len(upper),drafted=int(upper.outcome.sum()),observed=upper.outcome.mean(),
           mean_forecast=upper.p_own.mean(),sum_forecast=upper.p_own.sum()))
t=json.dumps(check,indent=2)
print(t)
(here/"baseline_check.json").write_text(t+"\n")

