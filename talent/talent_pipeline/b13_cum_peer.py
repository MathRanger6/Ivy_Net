python talent/re_entry/army_hero_slide_plot.py \
--input big_dfs/df_pipeline_10_5_cox_zscored.feather \
--n-bins 20 \
--axis b1 \
--direction fwd \
--scale z \
--band full \
--bin-method equal_width \
--plot-var z_pool_mean_snr_fwd \
--min-pool-size 5 \
--min-group-size 5 \
--outcome last_event \
--tag b13_peer

python talent/re_entry/army_hero_slide_plot.py \
--input big_dfs/df_pipeline_10_5_cox_zscored.feather \
--n-bins 20 \
--axis b2 \
--direction fwd \
--scale z \
--band full \
--bin-method equal_width \
--plot-var z_pool_loo_snr_fwd \
--min-pool-size 5 \
--min-group-size 5 \
--outcome last_event \
--tag b13_peer

python talent/re_entry/army_hero_slide_plot.py \
--input big_dfs/df_pipeline_10_5_cox_zscored.feather \
--n-bins 20 \
--axis b3 \
--direction fwd \
--scale z \
--band full \
--bin-method equal_width \
--plot-var z_pool_minus_loo_snr_fwd \
--min-pool-size 5 \
--min-group-size 5 \
--outcome last_event \
--tag b13_peer