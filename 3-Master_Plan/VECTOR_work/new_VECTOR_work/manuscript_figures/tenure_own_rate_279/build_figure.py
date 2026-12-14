"""Reproduce the Chapter 3 tenure baseline using the intersection of own and peer rates."""
import argparse
import csv
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

parser = argparse.ArgumentParser()
parser.add_argument("repo", type=Path)
args = parser.parse_args()
pipeline = args.repo / "tenure/tenure_pipeline"
sys.path.insert(0, str(pipeline))
from decision_hero_prep import prepare_decision_hero_persons
from stage9_analysis import _aggregate_bins, _bin_rows

out = Path(__file__).resolve().parent
rows, _ = prepare_decision_hero_persons(
    pipeline / "faculty_panel_with_pools.jsonl",
    pipeline / "author_year_career_master.jsonl",
    x_metric="decision_loo",
)
assert len(rows) == len({r["faculty_id"] for r in rows}) == 389
assert sum(r["tenure"] for r in rows) == 191
common = [dict(r, loo_mean=r["own_career_rate"]) for r in rows if r["own_career_rate"] is not None]
assert len(common) == 279 and sum(r["tenure"] for r in common) == 146
assert len({r["uni_slug"] for r in common}) == 41
bins = _aggregate_bins(_bin_rows(common, 10, bin_method="quantile"), 10, exclude_censored=True)
fields = ["group", "n", "advanced", "own_rate_median", "share", "ci_low", "ci_high"]
values = [[b[k] for k in ["bin","n_resolved","n_tenure","loo_median","tenure_rate","tenure_ci_lo","tenure_ci_hi"]] for b in bins]
with (out/"tenure_own_rate_279_counts.csv").open("w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(fields)
    writer.writerows(values)

fig, ax = plt.subplots(figsize=(6.35, 3.25))
fig.subplots_adjust(left=.13,right=.985,top=.93,bottom=.23)
ax.spines[["right","top"]].set_visible(False)
ax.set_axisbelow(True)
ax.grid(axis="y",color="#e4e6e7",lw=.6)
for g,n,k,med,share,lo,hi in values:
    ax.bar(g,share,color="#419563",width=.72,zorder=2)
    ax.errorbar(g,share,yerr=[[share-lo],[hi-share]],fmt="none",ecolor="#263a32",lw=1.0,capsize=3,zorder=3)
    ax.text(g,.035,f"{k}/{n}",ha="center",va="bottom",fontsize=8.1,color="white",weight="bold")
ax.set(xlim=(.45,10.55),ylim=(0,1),xticks=list(range(1,11)),yticks=[0,.2,.4,.6,.8,1])
ax.set_xticklabels([f"{row[3]:.1f}" for row in values],fontsize=8.7)
ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
ax.set_xlabel("Own career publication rate\nMedian works per year in each group",fontsize=9)
ax.set_ylabel("Share with recorded advancement",fontsize=9)
fig.savefig(out/"tenure_own_rate_279.png",dpi=320,facecolor="white")
plt.close(fig)
for row in values: print(row[:4])
