

## Dotted OLS fits for peer–own centroids — 11 December 2026

Charles asked to add orange and blue dotted ordinary least squares (OLS) lines to the peer-performance versus own-performance overlay, for both season views.

Each of four regressions fits **mean game PPM = intercept + slope × mean same-game peer PPM**, separately by season view and recorded draft status. Every player contributes one equally weighted observation; number of games does not weight the regression. Intercepts are estimated, not constrained to zero. All existing observations remain. Lines are drawn only between the minimum and maximum observed peer PPM in their respective groups. No confidence bands or significance claims are included.

| View | Group | Players | Intercept | Slope | R² |
|---|---|---:|---:|---:|---:|
| All seasons | No recorded draft by 2025 | 27,560 | 0.378336 | −0.302778 | 0.008112 |
| All seasons | Recorded drafted by 2025 | 795 | 0.719497 | −0.868917 | 0.065083 |
| Final eligible season | No recorded draft by 2025 | 27,560 | 0.416089 | −0.382850 | 0.012429 |
| Final eligible season | Recorded drafted by 2025 | 795 | 0.776121 | −0.917866 | 0.085404 |

[Both season views with dotted fits](centroids_overlay_peer_own_ppm_OLS_all_and_final.png) · [Exact coefficients and observed x-ranges](peer_own_OLS_coefficients.csv) · [Settings and preservation fingerprints](peer_own_OLS_provenance.json).

All four slopes are negative, and the orange slope is more negative in both views. The fitted linear relationships explain relatively little of within-group own-performance variation (approximately 0.8–1.2% for the blue group, 6.5–8.5% for the orange group). No test of differences between slopes was conducted.

These are unadjusted descriptive trends **within outcome groups**, not regressions of selection on peer performance. Minutes, team context and other differences remain uncontrolled. Conditioning on draft outcome and constructing peer measures from shared games matter to interpretation; the slopes do not establish peer suppression or a causal congestion effect.

The preceding figures without fits are preserved, along with a pre-fit browser snapshot. A checkbox in the current explorer toggles the lines in both overlaid and separate peer–own views. Other projections retain their previous meaning. The data are unchanged. OLS coefficients were checked against the centered covariance/variance identity; mean residuals were checked near zero. Static layout and browser controls were verified.

