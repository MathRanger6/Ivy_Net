"""Update the one authoritative branch record after verified figure creation."""
from pathlib import Path
ROOT=next(p for p in Path(__file__).resolve().parents if (p/'sports').is_dir())
p=ROOT/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md'
s=p.read_text()
old='**Status:** Existing-figure inventory completed; top-7% naive companion not located. No new figure generated and no manuscript changed.'
new='**Status:** Matched top-7% naive/HERO pair created and checked; ready for Charles to review, not locked. The missing naive companion now exists. No manuscript changed.'
assert old in s
s=s.replace(old,new,1)
s=s.replace('### Decision, missing piece, and return point','### Initial inventory decision (before creating the companion)',1)
s=s.replace('**Current result of the inventory:**','**Result at the inventory stage:**',1)
s=s.replace('**Next bounded action:**','**Action proposed at that stage (now completed below):**',1)
s=s.replace('The current task was to find saved plots and check their compatibility, not conduct a new metric/filter sweep.','The first task was to find saved plots and check their compatibility. Charles then authorized the missing naive companion on the same 1,596 players. No metric/filter sweep was conducted.',1)
s+='''

### 10 December 2026 — missing naive companion created

**What we changed and why:** Added an own-performance plot inside the historical top-7% window. We chose eight quantile bins before examining their outcome rates, giving 199–200 players per bar. This resolves variation hidden inside the last bar of the full-population naive plot without relying on sparsely populated equal-width own-performance tails. It is a display choice, not an estimated band boundary.

![Matched top-7% naive and HERO comparison](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/top7_naive_Q8_and_HERO.png)

**What stayed the same:** PPM, eligibility filters, final observed season, top-7% cutoff, all 1,596 player identities, and all 246 positive draft labels. No own-performance clipping or winsorization was added. The peer measure remains leave-one-out teammate performance, not a fitted congestion term. Its historical 1st–99th percentile winsorization and 4+7 bin edges are retained. The new paired display redraws HERO with clearer labels and a common 0–40% vertical scale; all counts and rates reproduce the old figure. The original HERO PNG is untouched. Both plots include untruncated pointwise 95% Wilson intervals, using the historical z=1.96 convention; these are not adjusted for teammate clustering.

**Verification:** Matched the canonical membership file to the frozen final-season cache on player, team, and season; all 22,795 records and their own scores, minutes, and outcomes agree. Selecting the historical cutoff yields 1,596 unique players. Using those players' saved peer scores reproduces every historical HERO bin's player count, drafted count, and mean peer score, as well as the saved intervals. Source fingerprints and exact bin boundaries are in the accompanying provenance file. This verifies the saved-data comparison; it does not constitute a new audit of the source game records.

**Naive counts, lowest to highest own-performance bin:** 19/200, 19/199, 30/200, 21/199, 35/199, 37/200, 44/199, and 41/200. Corresponding draft rates: 9.5%, 9.5%, 15.0%, 10.6%, 17.6%, 18.5%, 22.1%, and 20.5%.

### What we learned from the completed pair

1. The high-performance zoom still contains a substantial own-performance gradient: draft rates are about 9.5% in the lowest two own-performance bins and 20–22% in the highest two. The rise is not monotonic, and the last-bin dip does not by itself establish a downturn. The new result should be shown as observed, without searching for bins that smooth it into the expected shape.
2. The existing HERO pattern is recovered exactly. Its final three peer bins contain 15/71, 7/39, and 3/31 drafted players (21.1%, 17.9%, and 9.7%). The last bin's interval is approximately 3.3–24.9%, so the visible decline is uncertain. No formal inverted-U or difference test was performed.
3. The two displays now describe the same players, but the top 7% remains a broad own-performance window (z approximately 1.647–6.114). Different own-performance mixtures across peer bins could contribute to the HERO pattern. This is the high-performance zoom in our story, not yet the same-performance/different-peers comparison and not causal evidence.
4. The top 7% cutoff is not the draft rate, theta, or an established band of excellence. The group's 15.4% draft rate is distinct from the full cohort's approximately 2.7% rate.

### Files and next step

- [Paired PNG](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/top7_naive_Q8_and_HERO.png) and [scalable SVG](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/top7_naive_Q8_and_HERO.svg).
- [Standalone naive PNG](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/top7_naive_Q8.png).
- [Naive counts and intervals](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/naive_Q8_counts.csv), [verified HERO counts](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/HERO_verified_counts.csv), and [paired player membership](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/paired_player_membership.csv.gz).
- [Settings, source fingerprints and validation](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/provenance.json); [reproduction script](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/build_pair.py).

**Return point:** Charles reviews this pair. Then select a declared narrower own-performance band for the next same-performance/different-peers comparison, using the existing band work where compatible. Do not choose the band by maximizing a downturn. No band boundary, model parameter, cross-domain standard, or manuscript figure has been locked by this run. PPM versus BPM remains parked.
'''
p.write_text(s)
assert new in p.read_text() and p.read_text().count('### 10 December 2026 — missing naive companion created')==1
print('Updated and verified:',p)
