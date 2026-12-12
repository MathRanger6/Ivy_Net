# MBB-PCA-01: initial specification — 11 December 2026

Question: Do performance, opportunity and peer environment organize players into interpretable dimensions before draft labels are revealed?

Use the complete existing centroid population, one row per player per view, without the preceding 0.45–0.50 band or top-7% restriction. Final eligible season is primary; all seasons is a separate comparison. Inputs are mean game PPM, mean minutes per game, and mean same-game LOO peer PPM. Each coordinate averages the same eligible positive-minute games. Existing eligibility remains; no new low-minute exclusion.

These three variables directly represent performance, opportunity, and realized peer production. Exclude raw point totals and additional PPM versions to avoid redundant representations; exclude game counts, career length and game variability initially to avoid mixing exposure/measurement coverage with the core profile. These may be examined later in explicit sensitivity branches. Exclude draft status, draft year/pick and IDs as features.

Standardize each input to zero mean and unit population variance separately in each view, then use deterministic full-SVD PCA, retaining all three components. No clipping, winsorization, imputation, logarithms or reweighting. Fix arbitrary component signs so the largest absolute coefficient is positive. Save the fit and unlabelled player scores before loading draft labels. The primary displayed projection is PC1 versus PC2, chosen by variance ordering, not outcomes; save all pair projections too.

This is exploratory visualization, not clustering, classification, causal identification or out-of-sample prediction. With three inputs, three components are a rotation of the standardized data and create no new information. LOO's algebraic dependence remains relevant. Do not force a number of clusters or name an inferred talent group from a visual cloud.
