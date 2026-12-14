"""Paired fixed-roster temperature experiment using the frozen lambda replay inputs."""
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
temperatures = [0.25, 0.7, 2.5]
k = settings["selection_capacity"]
input_hash = hashlib.sha256(inputs.read_bytes()).hexdigest()
capacity_dir = out.parent / "20261214_capacity"
assert input_hash == json.loads((capacity_dir / "settings.json").read_text())["input_sha256"]
reps = settings["repetitions"]
scores = np.stack([players.perf, players.perf - players.rp_shared])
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
counts = np.empty((reps, len(temperatures), 17, 4), dtype=np.int16)
rng = np.random.default_rng(settings["seed"])
for rep in range(reps):
    shocks = -np.log(rng.standard_exponential(len(players)))
    for j, temperature in enumerate(temperatures):
        keys = scores / temperature + shocks
        before, after = np.argpartition(keys, -k, axis=1)[:, -k:]
        membership = np.zeros(len(players), dtype=np.int8)
        membership[before] = 1
        membership[after] += 2
        exits = before[membership[before] == 1]
        entrants = after[membership[after] == 2]
        assert len(exits) == len(entrants)
        for m, ids in enumerate((before, after, exits, entrants)):
            counts[rep, j, :, m] = np.bincount(cell[ids], minlength=17)

assert np.array_equal(counts[..., 1] - counts[..., 0], counts[..., 3] - counts[..., 2])
assert np.all(counts[..., :2].sum(axis=2) == k)

def summarize(record, name, values):
    avg = values.mean()
    margin = 1.96 * values.std(ddof=1) / np.sqrt(reps)
    record.update({name: avg, name+"_lo": avg-margin, name+"_hi": avg+margin})

totals, rows = [], []
groups = [(row.own_band, int(row.bin), [i]) for i, row in enumerate(ref.itertuples())]
groups += [("1–2 SD", "all", range(8)), ("2–3 SD", "all", range(8,16)),
           ("Outside both bands", "all", [16]), ("All candidates", "all", range(17))]
for j, temperature in enumerate(temperatures):
    for band, peer_bin, indices in groups:
        n = pop[indices].sum()
        before, after, exits, entrants = counts[:, j][:, indices].sum(axis=1).T
        row = dict(temperature=temperature, K=k, band=band, peer_bin=peer_bin, n=n)
        for key, values in dict(no_pressure_pct=100*before/n, pressure_pct=100*after/n,
                                lost_places=exits, gained_places=entrants,
                                net_change_pp=100*(after-before)/n).items():
            summarize(row, key, values)
        if band == "All candidates":
            summarize(row, "pct_places_replaced", 100*exits/k)
        (totals if peer_bin == "all" else rows).append(row)
result = pd.DataFrame(rows)
summary = pd.DataFrame(totals)
middle = result[result.temperature == 0.7]
for arm, key in [(0, "no_pressure_pct"), (1, "pressure_pct")]:
    old = prior[prior["lambda"] == arm].sort_values(["own_band", "bin"])
    np.testing.assert_allclose(middle[key]/100, old.modeled, atol=1e-12, rtol=0)
    np.testing.assert_allclose(middle[key+"_lo"]/100, old.modeled_mc_low, atol=1e-12, rtol=0)
old_turnover = pd.read_csv(source / "paired_results.csv").query("arm == 1 and measure == 'places_replaced'").iloc[0]
middle_total = summary.query("temperature == 0.7 and band == 'All candidates'").iloc[0]
np.testing.assert_allclose(middle_total[["lost_places", "lost_places_lo", "lost_places_hi"]].astype(float),
                           old_turnover[["mean", "mc_low", "mc_high"]].astype(float), atol=1e-12, rtol=0)
# The previous capacity experiment used these same random draws. Verify every
# saved cell, including exits, entries, paired changes and simulation intervals.
capacity = pd.read_csv(capacity_dir / "peer_bins.csv").query("K == 615").reset_index(drop=True)
reference = middle.reset_index(drop=True)
assert reference[["band", "peer_bin"]].equals(capacity[["band", "peer_bin"]])
for column in capacity.select_dtypes("number"):
    np.testing.assert_allclose(reference[column], capacity[column], atol=1e-11, rtol=0)
result.to_csv(out/"peer_bins.csv", index=False)
summary.to_csv(out/"turnover.csv", index=False)
(out/"settings.json").write_text(json.dumps(dict(source="../20261214_lambda/candidate_inputs.csv.gz",
    input_sha256=hashlib.sha256(inputs.read_bytes()).hexdigest(), capacity=k,
    lambda_values=[0,1], theta=settings["theta"], gamma=settings["gamma"],
    temperatures=temperatures, seed=settings["seed"], repetitions=reps,
    pairing="Same candidate-specific shocks across both arms and all temperatures in a repetition",
    interval="Pointwise normal 95% Monte Carlo interval for the mean of paired replays",
    validation="At T=0.7 reproduced the capacity run at K=615 for all numeric bin statistics within 1e-11 and prior turnover mean and bounds within 1e-12"), indent=2)+"\n")
print(summary[["temperature","band","n","lost_places","gained_places","net_change_pp","pct_places_replaced"]].round(3).to_string(index=False))
print(result.pivot(index=["band","peer_bin"], columns="temperature",values=["lost_places","net_change_pp"]).round(3))
