# Starting own-performance band for centroid draft-rate comparisons — 11 December 2026

## Charles's question and the decision

Charles asked to use player centroids to compare draft rates across peer environments while holding own performance in a narrow band, and asked which band to start with. This follows the LOO construction audit: the own-versus-peer regression slopes are not themselves evidence of congestion, so the next question concerns recorded selection among players with similar measured scoring performance.

**Recommended starting interval: 0.45 ≤ mean game PPM < 0.50.** Use final eligible season as the primary descriptive view and the same numerical interval in all seasons as a comparison. This is an exploratory starting interval, not an estimated threshold, a newly established “band of excellence,” or a change to manuscript figures.

## Why this interval

The measure is now each player's arithmetic average of individual game PPM. It is different from total season points divided by total season minutes. The older season-PPM standard-deviation bands therefore cannot be transferred to these centroids without recalculating and reconsidering their meaning.

The final-season median among recorded draftees is approximately 0.4834 mean game PPM. A simple rounded 0.45–0.50 interval contains that value, has a width of 0.05 PPM, and retains substantial numbers of both outcome groups. It corresponds to approximately the 84.9th–91.7th percentiles of the full final-season centroid population: high observed scoring performance, without restricting attention to the extreme upper tail.

A width of 0.05 reduces own-performance variation relative to a 0.10 interval, but does not make performance exactly constant. Minutes, roles, opponent quality, measurement precision and underlying ability are not held equal by this restriction.

The marginal distribution of own performance among recorded draftees informed the recommendation. This is transparent exploratory outcome-informed band choice, not preregistration or independent confirmation. **No draft-rate-versus-peer curve was calculated or viewed to select this band.** Candidate inspection used overall band counts and marginal peer headcounts, so there was no selection based on a desirable downturn.

## Available sample

| View | Players in band | Recorded draftees | Recorded draft share | Share of all 795 draftees |
|---|---:|---:|---:|---:|
| Final eligible season | 1,929 | 164 | 8.50% | 20.63% |
| All seasons | 1,298 | 137 | 10.55% | 17.23% |

Every selected player contributes one observation. No minimum game count, new minutes requirement or low-minute exclusion was introduced.

The same numerical band does **not** select the same people in both views. Only 582 players lie in this band in both views; 716 appear only in the all-season band and 1,347 only in the final-season band. The all-season comparison therefore combines a change in averaging period with a change in band membership. It is not a matched-player estimate of the effect of using final season. All-season own PPM of 0.45–0.50 also occupies a higher percentile range, approximately 91.5th–96.1st, than the same values in final season.

## Nearby candidates inspected before peer-rate plotting

| Own mean game PPM interval | All-season players / draftees | Final-season players / draftees |
|---|---:|---:|
| 0.40–<0.45 | 2,357 / 189 | 2,568 / 156 |
| **0.45–<0.50** | **1,298 / 137** | **1,929 / 164** |
| 0.50–<0.55 | 638 / 113 | 1,153 / 121 |
| 0.40–<0.50 | 3,655 / 326 | 4,497 / 320 |
| 0.45–<0.55 | 1,936 / 250 | 3,082 / 285 |

The wider bands increase counts at the cost of allowing more own-performance variation. The neighboring narrow bands are natural later sensitivity comparisons and should be retained regardless of whether their curves agree with a desired story. No candidate's peer-specific draft-rate shape was inspected here.

## Peer support and remaining opportunity differences

For the recommended final-season band, the central 90% of mean same-game LOO peer PPM lies between approximately 0.245 and 0.368; all-season values are approximately 0.251–0.355. These are descriptions of coverage, not trimming rules.

Coarse peer headcounts, without draft outcomes by bin:

| Peer PPM interval | All seasons | Final eligible season |
|---|---:|---:|
| <0.25 | 62 | 122 |
| 0.25–<0.28 | 219 | 333 |
| 0.28–<0.31 | 508 | 660 |
| 0.31–<0.34 | 354 | 532 |
| 0.34–<0.37 | 112 | 192 |
| ≥0.37 | 43 | 90 |

These uneven counts mean tail estimates may remain imprecise. They are not the chosen plotting bins and do not justify dropping tails.

Opportunity still varies materially. Within the final-season band, the 10th–90th percentiles of player mean minutes are approximately 14.8–35.0; in all seasons they are approximately 12.9–33.4. Low-minute players remain. The next display should report own-PPM and minutes summaries across peer bins so that apparent peer patterns are not silently treated as comparisons of identical opportunity.

## Proposed next display

Plot the share with a recorded draft by 2025 across LOO peer environments within this band, with player counts, draftee counts and uncertainty shown. Retain both season views; give final season interpretive priority, and label their different band memberships. Equal-width bins remain a reasonable initial display preference, but their support must be visible and sparse bins must not be read as stable effects.

Keep the peer measure explicitly as mean same-game LOO teammate performance. The recent construction audit remains relevant; restricting own performance changes the question but does not make the peer score exogenous or establish causation. The outcome is recorded draft through 2025, not verified lifetime nonselection for everyone else. Recent players with incomplete follow-up remain subject to the inherited cohort caveat.

Do not infer an inverted U or choose a model threshold from this accounting. This step recommends a starting comparison; it does not yet report a peer-specific selection result.

## Files and checks

- [All candidate counts, overall draft shares and peer ranges](candidate_band_accounting.csv).
- [Candidate peer headcounts](candidate_peer_headcounts.csv).
- [Own-performance quantiles by view and outcome](own_performance_quantiles.csv).
- [Recommended interval and cross-view membership overlap](recommended_band.json).
- [Source fingerprint and inspection scope](provenance.json).

The existing centroid file was verified unchanged. All preceding figures, fits and audit results remain preserved. No manuscript was edited.

