Full naïve Â (Figure A) HERO call — every flag spelled out, same contract as canonical B2 except --axis ai (own z_tb_ratio_fwd_snr, not LOO).

From 520 root (Network_1P_shell)

python talent/re_entry/army_hero_slide_plot.py \
  --input big_dfs/df_pipeline_11_cox_analysis.feather \
  --axis ai \
  --direction fwd \
  --scale z \
  --band full \
  --bin-method equal_width \
  --n-bins 10 \
  --min-pool-size 3 \
  --min-group-size 3 \
  --outcome last_event \
  --tag run1_naive_ai
From talent/re_entry (your Jupyter pwd)

python army_hero_slide_plot.py \
  --input ../../big_dfs/df_pipeline_11_cox_analysis.feather \
  --axis ai \
  --direction fwd \
  --scale z \
  --band full \
  --bin-method equal_width \
  --n-bins 10 \
  --min-pool-size 3 \
  --min-group-size 3 \
  --outcome last_event \
  --tag run1_naive_ai
Jupyter (%run)

%cd ~/repo/Network_1P_shell/talent/re_entry
%run army_hero_slide_plot.py \
  --input ../../big_dfs/df_pipeline_11_cox_analysis.feather \
  --axis ai \
  --direction fwd \
  --scale z \
  --band full \
  --bin-method equal_width \
  --n-bins 10 \
  --min-pool-size 3 \
  --min-group-size 3 \
  --outcome last_event \
  --tag run1_naive_ai
Optional flags (defaults = don’t pass):

--no-filter-zero-oer — keep officers with no OER check columns
--no-filter-nan-x — keep rows with NaN on x
--plot-var z_tb_ratio_fwd_snr — only if you skip --axis ai (same x-axis either way if you use ai + fwd + z)
Output:
talent/re_entry/output/hero/ARMY_HERO_ai_fwd_z_ew10_full_run1_naive_ai.png

Shortcut script (prints the same line; set RUN_PLOTS = True at bottom):


python talent/re_entry/run_army_hero_naive_ai.py





python talent/re_entry/army_hero_slide_plot.py \
  --input /home/user/data/active_pipeline/df_pipeline_11_cox_analysis.feather \
  --axis ai \
  --direction fwd \
  --scale z \
  --band full \
  --bin-method equal_width \
  --n-bins 10 \
  --min-pool-size 3 \
  --min-group-size 3 \
  --outcome last_event \
  --tag run1_naive_ai







  python talent/re_entry/army_hero_slide_plot.py \
  --input /home/user/data/active_pipeline/df_pipeline_11_cox_analysis.feather \
  --axis ai \
  --plot-var z_tb_ratio_fwd_snr \
  --direction fwd \
  --scale z \
  --band full \
  --bin-method equal_width \
  --n-bins 10 \
  --min-pool-size 3 \
  --min-group-size 3 \
  --outcome last_event \
  --tag run1_naive_ai