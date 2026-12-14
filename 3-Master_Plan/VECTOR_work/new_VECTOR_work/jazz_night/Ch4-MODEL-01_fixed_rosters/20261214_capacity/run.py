"""Paired fixed-roster capacity experiment using the frozen lambda replay inputs."""
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd

out = Path(__file__).resolve().parent
source = out.parent / "20261214_lambda"
settings = json.loads((source / "settings.json").read_text())
inputs = source / "candidate_inputs.csv.gz"
players = pd.read_csv(inputs, float_precision="round_trip")
prior = pd.read_csv(source / "bin_results.csv")
ref = prior[prior["lambda"] == 0].sort_values(["own_band", "bin"])
capacities = [308, 615, 1230]
reps = settings["repetitions"]
scores = np.stack([players.perf, players.perf - players.rp_shared]) / settings["temperature"]
assert np.isfinite(scores).all()
assert len(players) == players.athlete_id.nunique() == 22795
assert players.Y_draft.sum() == 615
cell = np.full(len(players), 16)
inside = players.perf.between(1, 3, inclusive="left")
assert np.array_equal(inside, players.peer_bin.notna())
cell[inside] = ((players.loc[inside, "perf"] >= 2) * 8 + players.loc[inside, "peer_bin"] - 1).astype(int)
pop = np.bincount(cell)
assert np.array_equal(pop[:16], ref.n)
assert np.array_equal(np.bincount(cell, weights=players.Y_draft)[:16], ref.drafts)
# Last axis records no-pressure winners, pressure winners, exits and entrants.
counts = np.empty((reps, len(capacities), 17, 4), dtype=np.int16)
rng = np.random.default_rng(settings["seed"])
for rep in range(reps):
    keys = scores - np.log(rng.standard_exponential(len(players)))
    top = np.argpartition(keys, -max(capacities), axis=1)[:, -max(capacities):]
    order = np.argsort(np.take_along_axis(keys, top, axis=1), axis=1)[:, ::-1]
    ranked = np.take_along_axis(top, order, axis=1)
    for j, k in enumerate(capacities):
        before, after = ranked[:, :k]
        membership = np.zeros(len(players), dtype=np.int8)
        membership[before] = 1
        membership[after] += 2
        exits = before[membership[before] == 1]
        entrants = after[membership[after] == 2]
        assert len(exits) == len(entrants)
        for m, ids in enumerate((before, after, exits, entrants)):
            counts[rep, j, :, m] = np.bincount(cell[ids], minlength=17)

assert np.array_equal(counts[..., 1] - counts[..., 0], counts[..., 3] - counts[..., 2])
assert np.all(counts[..., :2].sum(axis=2) == np.array(capacities)[None, :, None])

def summarize(record, name, values):
    avg = values.mean()
    margin = 1.96 * values.std(ddof=1) / np.sqrt(reps)
    record.update({name: avg, name+"_lo": avg-margin, name+"_hi": avg+margin})

totals, rows = [], []
groups = [(row.own_band, int(row.bin), [i]) for i, row in enumerate(ref.itertuples())]
groups += [("1–2 SD", "all", range(8)), ("2–3 SD", "all", range(8,16)),
           ("Outside both bands", "all", [16]), ("All candidates", "all", range(17))]
for j, k in enumerate(capacities):
    for band, peer_bin, indices in groups:
        n = pop[indices].sum()
        before, after, exits, entrants = counts[:, j][:, indices].sum(axis=1).T
        row = dict(K=k, band=band, peer_bin=peer_bin, n=n)
        for key, values in dict(no_pressure_pct=100*before/n, pressure_pct=100*after/n,
                                lost_places=exits, gained_places=entrants,
                                net_change_pp=100*(after-before)/n).items():
            summarize(row, key, values)
        if band == "All candidates":
            summarize(row, "pct_places_replaced", 100*exits/k)
        (totals if peer_bin == "all" else rows).append(row)
result = pd.DataFrame(rows)
summary = pd.DataFrame(totals)
middle = result[result.K == 615]
for arm, key in [(0, "no_pressure_pct"), (1, "pressure_pct")]:
    old = prior[prior["lambda"] == arm].sort_values(["own_band", "bin"])
    np.testing.assert_allclose(middle[key]/100, old.modeled, atol=1e-12, rtol=0)
    np.testing.assert_allclose(middle[key+"_lo"]/100, old.modeled_mc_low, atol=1e-12, rtol=0)
old_turnover = pd.read_csv(source / "paired_results.csv").query("arm == 1 and measure == 'places_replaced'").iloc[0]
middle_total = summary.query("K == 615 and band == 'All candidates'").iloc[0]
np.testing.assert_allclose(middle_total[["lost_places", "lost_places_lo", "lost_places_hi"]].astype(float),
                           old_turnover[["mean", "mc_low", "mc_high"]].astype(float), atol=1e-12, rtol=0)
result.to_csv(out/"peer_bins.csv", index=False)
summary.to_csv(out/"turnover.csv", index=False)
(out/"settings.json").write_text(json.dumps(dict(source="../20261214_lambda/candidate_inputs.csv.gz",
    input_sha256=hashlib.sha256(inputs.read_bytes()).hexdigest(), capacities=capacities,
    lambda_values=[0,1], theta=settings["theta"], gamma=settings["gamma"],
    temperature=settings["temperature"], seed=settings["seed"], repetitions=reps,
    pairing="Same candidate-specific shocks across both arms and all capacities in a repetition",
    interval="Pointwise normal 95% Monte Carlo interval for the mean of paired replays",
    validation="Reproduced 615-place bin means, lower MC bounds, and turnover mean and bounds to 1e-12"), indent=2)+"\n")
print(summary[["K","band","n","lost_places","gained_places","net_change_pp","pct_places_replaced"]].round(3).to_string(index=False))
print(result.pivot(index=["band","peer_bin"], columns="K",values=["lost_places","net_change_pp"]).round(3))
