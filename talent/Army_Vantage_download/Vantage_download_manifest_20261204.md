# Vantage download manifest — 4 December 2026

**Scope:** Everything extracted under `talent/Army_Vantage_download/` from today's zips. **No feather blobs** (sensitive; not exported).

**Zip sources:**

| Archive | Contents |
|---------|----------|
| `02_DEC_26_Down_synch.zip` | 50 flat `Network_1P_shell/` files |
| `TALNET_Down_20261204.zip` | `scripts/` + `sql_scripts/` |
| `TALNET_Down_20261204_2.zip` | `talent/re_entry/`, `assorted_scripts/`, `sports/` |
| `TALNET_Down_20261204_3.zip` | `cox/` plot PNGs |

**Synced column:** `yes` = byte-identical to a tracked repo path; `partial` = counterpart exists but differs; `no` = not in repo; `n/a` = intentionally not promoted (logs, archives).

Morning shell merge details: [`Vantage_synch_20261204_143141.md`](Vantage_synch_20261204_143141.md).

SQL one-line index (30 files): [`Vantage_sql_scripts_index_20261204.md`](Vantage_sql_scripts_index_20261204.md).

**Row count:** 218 files across extracts (excludes `trash_me/`, zip wrappers, `.DS_Store`).

| Synced to repo? | Count |
|-----------------|------:|
| yes (hash match) | 100 |
| partial | 36 |
| no | 77 |
| n/a (logs / archive only) | 5 |

Most **`no`** rows are TALNET part 3 Cox PNGs, HERO `output/hero/*` artifacts, and the 30 standalone SQL files not yet copied into git.

## File manifest

| Package | Path (in export) | Size | Role | Synced to repo? | Repo / notes |
|---------|------------------|------|------|-----------------|--------------|
| 02_DEC shell | `501_working.ipynb` | 110.6 KB | Jupyter notebook | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `502_working.ipynb` | 77.7 KB | Jupyter notebook | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `503_hierarchies.ipynb` | 23.5 KB | Jupyter notebook | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `509_uic_tools.ipynb` | 60.8 KB | Jupyter notebook | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `512_oer_int_working.ipynb` | 98.5 KB | Jupyter notebook | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `520_pipeline_cox_working.ipynb` | 1.90 MB | Jupyter notebook | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `NATO_lvl.py` | 7.0 KB | Python module/script | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `add_cum_oer_metrics_mod_working.py` | 28.1 KB | Python module/script | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `army_cumulative_peer.py` | 5.8 KB | Python module/script | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `army_pool_inflation_diagnostics.py` | 15.4 KB | Python module/script | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `army_pool_inflation_diagnostics_20261119_221710.txt` | 357 B | Audit log or scratch | n/a | audit log; workdir only |
| 02_DEC shell | `army_pool_inflation_diagnostics_20261119_225308.txt` | 1.6 KB | Audit log or scratch | n/a | audit log; workdir only |
| 02_DEC shell | `army_pool_inflation_diagnostics_20261119_225629.txt` | 1.8 KB | Audit log or scratch | n/a | audit log; workdir only |
| 02_DEC shell | `army_pool_membership_audit.py` | 11.3 KB | Python module/script | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `army_pool_membership_audit_20261119_220119.txt` | 3.5 KB | Audit log or scratch | n/a | audit log; workdir only |
| 02_DEC shell | `army_prom_mid_oer_vignette.py` | 7.7 KB | Python module/script | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `b13_cum_peer.py` | 944 B | Python module/script | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `build_df_masters.py` | 1.8 KB | Python module/script | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `build_yg_dict_501.py` | 9.1 KB | Python module/script | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `check_table_catalog_status.ipynb` | 9.7 KB | Jupyter notebook | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `composite_cif_curve_snippet.py` | 1.7 KB | Python module/script | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `cox_lifelines_significance.py` | 5.8 KB | Python module/script | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `cox_plot_helpers.py` | 51.8 KB | Python module/script | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `cox_plt_chnge.py` | 29.2 KB | Python module/script | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `cr_tb_stratify.py` | 10.0 KB | Python module/script | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `cum_peer_loo_path_plot.py` | 2.5 KB | Python module/script | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `cum_peer_sanity_check.py` | 4.2 KB | Python module/script | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `feather_move.ipynb` | 11.5 KB | Jupyter notebook | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `functionsG.py` | 55.3 KB | Python module/script | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `functionsG_pre_dfs.py` | 56.1 KB | Python module/script | n/a | archive; not promoted |
| 02_DEC shell | `init_ray_cluster_working.py` | 1.8 KB | Python module/script | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `join_oer_to_snapshots_working.py` | 32.9 KB | Python module/script | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `more_functions.py` | 3.8 KB | Python module/script | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `naive_plots_CLI.py` | 2.3 KB | Python module/script | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `pdf_styles.css` | 3.3 KB | PDF export styling | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `pdf_styles_briefing.css` | 3.3 KB | PDF export styling | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `pdf_styles_manuscript.css` | 3.9 KB | PDF export styling | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `pdf_styles_narrow.css` | 3.7 KB | PDF export styling | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `pdf_styles_notebook.css` | 24.2 KB | PDF export styling | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `pdf_styles_one_page.css` | 1.1 KB | PDF export styling | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `pipeline_config.py` | 69.8 KB | Python module/script | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `pipeline_config_17_1.py` | 7.1 KB | Python module/script | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `pipeline_config_19_1.py` | 6.0 KB | Python module/script | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `pipeline_config_b13_cum_peer.py` | 1.7 KB | Python module/script | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `pipeline_config_b13_plots.py` | 1.3 KB | Python module/script | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `pipeline_config_div_name.py` | 9.3 KB | Python module/script | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `py_503_hierarchies.py` | 15.5 KB | Python module/script | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `ray_tmp_clean_working.sh` | 642 B | Shell script | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `reassemble_legacy_tables.ipynb` | 19.3 KB | Jupyter notebook | yes | talent/talent_pipeline/ (hash match) |
| 02_DEC shell | `second.ipynb` | 29.6 KB | Jupyter notebook | yes | talent/talent_pipeline/ (hash match) |
| TALNET scripts | `scripts/b13_sports_heroes_clean.sh` | 94 B | Shell script | yes | scripts/ |
| TALNET scripts | `scripts/build_characterization_slides.sh` | 5.4 KB | Shell script | yes | scripts/ |
| TALNET scripts | `scripts/build_flipbook_figure_deck.py` | 46.0 KB | Python module/script | yes | scripts/ |
| TALNET scripts | `scripts/build_three_leg_hero_composite.py` | 2.5 KB | Python module/script | yes | scripts/ |
| TALNET scripts | `scripts/convert_manuscript_md_to_pdf.sh` | 539 B | Shell script | yes | scripts/ |
| TALNET scripts | `scripts/convert_multiple_md_to_pdf.sh` | 7.1 KB | Shell script | yes | scripts/ |
| TALNET scripts | `scripts/convert_py_to_pdf.sh` | 11.1 KB | Shell script | yes | scripts/ |
| TALNET scripts | `scripts/convert_single_md_to_pdf.sh` | 3.8 KB | Shell script | yes | scripts/ |
| TALNET scripts | `scripts/dump_hero_cli_help.sh` | 1.2 KB | Shell script | yes | scripts/ |
| TALNET scripts | `scripts/empty_hero.sh` | 80 B | Shell script | yes | scripts/ |
| TALNET scripts | `scripts/extract_army_figures_from_520_notebook.py` | 15.5 KB | Python module/script | yes | scripts/ |
| TALNET scripts | `scripts/generate_pdf.sh` | 5.4 KB | Shell script | yes | scripts/ |
| TALNET scripts | `scripts/generate_pdf_pandoc.sh` | 5.2 KB | Shell script | yes | scripts/ |
| TALNET scripts | `scripts/generate_pdf_playwright.sh` | 27.7 KB | Shell script | partial | scripts/ duplicate tree TBD |
| TALNET scripts | `scripts/name_notebook_cells.py` | 4.7 KB | Python module/script | yes | scripts/ |
| TALNET scripts | `scripts/rebuild_hero_gallery.sh` | 6.5 KB | Shell script | yes | scripts/ |
| TALNET scripts | `scripts/sql_scripts/2_create_oema_oer_master_culld.sql` | 191 B | Standalone SQL (VDI scripts/sql_scripts) | no | not in repo (no scripts/sql_scripts/) |
| TALNET scripts | `scripts/sql_scripts/TESTY.sql` | 27 B | Standalone SQL (VDI scripts/sql_scripts) | no | not in repo (no scripts/sql_scripts/) |
| TALNET scripts | `scripts/sql_scripts/build_lkup_hier_master.sql` | 270 B | Standalone SQL (VDI scripts/sql_scripts) | no | not in repo (no scripts/sql_scripts/) |
| TALNET scripts | `scripts/sql_scripts/build_pids_o.sql` | 1.3 KB | Standalone SQL (VDI scripts/sql_scripts) | no | not in repo (no scripts/sql_scripts/) |
| TALNET scripts | `scripts/sql_scripts/build_pids_o_culld.sql` | 681 B | Standalone SQL (VDI scripts/sql_scripts) | no | not in repo (no scripts/sql_scripts/) |
| TALNET scripts | `scripts/sql_scripts/build_ref_cull_mos.sql` | 433 B | Standalone SQL (VDI scripts/sql_scripts) | no | not in repo (no scripts/sql_scripts/) |
| TALNET scripts | `scripts/sql_scripts/build_ref_cull_pids.sql` | 1.4 KB | Standalone SQL (VDI scripts/sql_scripts) | no | not in repo (no scripts/sql_scripts/) |
| TALNET scripts | `scripts/sql_scripts/create_good_ees_evals_from_pids_o.sql` | 607 B | Standalone SQL (VDI scripts/sql_scripts) | no | not in repo (no scripts/sql_scripts/) |
| TALNET scripts | `scripts/sql_scripts/create_good_eval_os_er.sql` | 271 B | Standalone SQL (VDI scripts/sql_scripts) | no | not in repo (no scripts/sql_scripts/) |
| TALNET scripts | `scripts/sql_scripts/create_lkup_drrs_merged.sql` | 118 B | Standalone SQL (VDI scripts/sql_scripts) | no | not in repo (no scripts/sql_scripts/) |
| TALNET scripts | `scripts/sql_scripts/create_oema_er_combined_evals.sql` | 4.5 KB | Standalone SQL (VDI scripts/sql_scripts) | no | not in repo (no scripts/sql_scripts/) |
| TALNET scripts | `scripts/sql_scripts/create_oema_er_combined_evals_new.sql` | 480 B | Standalone SQL (VDI scripts/sql_scripts) | no | not in repo (no scripts/sql_scripts/) |
| TALNET scripts | `scripts/sql_scripts/create_oema_os_only.sql` | 858 B | Standalone SQL (VDI scripts/sql_scripts) | no | not in repo (no scripts/sql_scripts/) |
| TALNET scripts | `scripts/sql_scripts/create_pids_o.sql` | 448 B | Standalone SQL (VDI scripts/sql_scripts) | no | not in repo (no scripts/sql_scripts/) |
| TALNET scripts | `scripts/sql_scripts/create_pids_o_all.sql` | 340 B | Standalone SQL (VDI scripts/sql_scripts) | no | not in repo (no scripts/sql_scripts/) |
| TALNET scripts | `scripts/sql_scripts/create_pids_o_culld.sql` | 553 B | Standalone SQL (VDI scripts/sql_scripts) | no | not in repo (no scripts/sql_scripts/) |
| TALNET scripts | `scripts/sql_scripts/create_ref_cull_pids.sql` | 826 B | Standalone SQL (VDI scripts/sql_scripts) | no | not in repo (no scripts/sql_scripts/) |
| TALNET scripts | `scripts/sql_scripts/create_snapshots.sql` | 223 B | Standalone SQL (VDI scripts/sql_scripts) | no | not in repo (no scripts/sql_scripts/) |
| TALNET scripts | `scripts/sql_scripts/create_throw_me_away.sql` | 78 B | Standalone SQL (VDI scripts/sql_scripts) | no | not in repo (no scripts/sql_scripts/) |
| TALNET scripts | `scripts/sql_scripts/create_uics_master_d_pde.sql` | 122 B | Standalone SQL (VDI scripts/sql_scripts) | no | not in repo (no scripts/sql_scripts/) |
| TALNET scripts | `scripts/sql_scripts/drop_ref_cull.sql` | 105 B | Standalone SQL (VDI scripts/sql_scripts) | no | not in repo (no scripts/sql_scripts/) |
| TALNET scripts | `scripts/sql_scripts/get_snpsht_duplicates.sql` | 290 B | Standalone SQL (VDI scripts/sql_scripts) | no | not in repo (no scripts/sql_scripts/) |
| TALNET scripts | `scripts/sql_scripts/hier_master_1.sql` | 160 B | Standalone SQL (VDI scripts/sql_scripts) | no | not in repo (no scripts/sql_scripts/) |
| TALNET scripts | `scripts/sql_scripts/hier_master_2.sql` | 229 B | Standalone SQL (VDI scripts/sql_scripts) | no | not in repo (no scripts/sql_scripts/) |
| TALNET scripts | `scripts/sql_scripts/hierarchy_lkup_exploration.sql` | 287 B | Standalone SQL (VDI scripts/sql_scripts) | no | not in repo (no scripts/sql_scripts/) |
| TALNET scripts | `scripts/sql_scripts/pipeline.sql` | 9.8 KB | Standalone SQL (VDI scripts/sql_scripts) | no | not in repo (no scripts/sql_scripts/) |
| TALNET scripts | `scripts/sql_scripts/suffix_exploration.sql` | 287 B | Standalone SQL (VDI scripts/sql_scripts) | no | not in repo (no scripts/sql_scripts/) |
| TALNET scripts | `scripts/sql_scripts/trashy_steps.sql` | 475 B | Standalone SQL (VDI scripts/sql_scripts) | no | not in repo (no scripts/sql_scripts/) |
| TALNET scripts | `scripts/sql_scripts/uicky.sql` | 478 B | Standalone SQL (VDI scripts/sql_scripts) | no | not in repo (no scripts/sql_scripts/) |
| TALNET scripts | `scripts/sql_scripts/uni.sql` | 190 B | Standalone SQL (VDI scripts/sql_scripts) | no | not in repo (no scripts/sql_scripts/) |
| TALNET p2 re_entry | `talent/re_entry/.run_army_b13_polt_campaign.sh.swp` | 12.0 KB | Other | no | diff vs Cursor re_entry likely |
| TALNET p2 re_entry | `talent/re_entry/12NOV26_archive/README.md` | 3.6 KB | Frozen Nov 12 archive copy | partial | diff vs Cursor re_entry likely |
| TALNET p2 re_entry | `talent/re_entry/12NOV26_archive/army_act2_probes.py` | 25.1 KB | Frozen Nov 12 archive copy | partial | diff vs Cursor re_entry likely |
| TALNET p2 re_entry | `talent/re_entry/12NOV26_archive/army_basic_plots.py` | 18.5 KB | Frozen Nov 12 archive copy | partial | diff vs Cursor re_entry likely |
| TALNET p2 re_entry | `talent/re_entry/12NOV26_archive/army_gallery_paths.py` | 3.1 KB | Frozen Nov 12 archive copy | partial | diff vs Cursor re_entry likely |
| TALNET p2 re_entry | `talent/re_entry/12NOV26_archive/army_hero_slide_plot.py` | 9.2 KB | Frozen Nov 12 archive copy | partial | diff vs Cursor re_entry likely |
| TALNET p2 re_entry | `talent/re_entry/12NOV26_archive/build_army_data_story.py` | 3.3 KB | Frozen Nov 12 archive copy | partial | diff vs Cursor re_entry likely |
| TALNET p2 re_entry | `talent/re_entry/12NOV26_archive/run_army_bdp_pipeline.sh` | 1.1 KB | Frozen Nov 12 archive copy | partial | diff vs Cursor re_entry likely |
| TALNET p2 re_entry | `talent/re_entry/ARMY_RUN_MATRIX_CHECKLIST.md` | 37.8 KB | Documentation / notes | yes | talent/re_entry/ |
| TALNET p2 re_entry | `talent/re_entry/AWS_UPLOAD_CHECKLIST.md` | 3.6 KB | Documentation / notes | yes | talent/re_entry/ |
| TALNET p2 re_entry | `talent/re_entry/BAND_OF_EXCELLENCE_ARMY_PORCH.md` | 8.2 KB | Documentation / notes | yes | talent/re_entry/ |
| TALNET p2 re_entry | `talent/re_entry/README.md` | 3.7 KB | Documentation / notes | partial | diff vs Cursor re_entry likely |
| TALNET p2 re_entry | `talent/re_entry/STRAIGHT_LOO_MOSAIC_AWS_GUIDE.md` | 11.3 KB | Documentation / notes | yes | talent/re_entry/ |
| TALNET p2 re_entry | `talent/re_entry/army_act2_probes.py` | 25.1 KB | Python module/script | yes | talent/re_entry/ |
| TALNET p2 re_entry | `talent/re_entry/army_basic_plots.py` | 30.0 KB | Python module/script | yes | talent/re_entry/ |
| TALNET p2 re_entry | `talent/re_entry/army_gallery_paths.py` | 4.0 KB | Python module/script | yes | talent/re_entry/ |
| TALNET p2 re_entry | `talent/re_entry/army_hero_axes.py` | 2.1 KB | Python module/script | partial | diff vs Cursor re_entry likely |
| TALNET p2 re_entry | `talent/re_entry/army_hero_grid_runner.py` | 4.1 KB | Python module/script | yes | talent/re_entry/ |
| TALNET p2 re_entry | `talent/re_entry/army_hero_slide_plot.py` | 12.8 KB | Python module/script | yes | talent/re_entry/ |
| TALNET p2 re_entry | `talent/re_entry/army_pool_size_probe.py` | 12.8 KB | Python module/script | partial | diff vs Cursor re_entry likely |
| TALNET p2 re_entry | `talent/re_entry/build_army_data_story.py` | 3.3 KB | Python module/script | yes | talent/re_entry/ |
| TALNET p2 re_entry | `talent/re_entry/diag_mosaic_panel_paths.py` | 4.0 KB | Python module/script | yes | talent/re_entry/ |
| TALNET p2 re_entry | `talent/re_entry/manifests/12NOV26_archive/army_run1_3x3_manifest.json` | 3.1 KB | Frozen Nov 12 archive copy | no | diff vs Cursor re_entry likely |
| TALNET p2 re_entry | `talent/re_entry/manifests/army_run1_3x3_manifest.json` | 3.1 KB | Run manifest or HERO sidecar JSON | yes | talent/re_entry/ |
| TALNET p2 re_entry | `talent/re_entry/output/act2/.gitkeep` | 0 B | Other | yes | talent/re_entry/ |
| TALNET p2 re_entry | `talent/re_entry/output/basic_data_plots/.gitkeep` | 0 B | Other | yes | talent/re_entry/ |
| TALNET p2 re_entry | `talent/re_entry/output/data_story/.gitkeep` | 0 B | Other | yes | talent/re_entry/ |
| TALNET p2 re_entry | `talent/re_entry/output/hero/ARMY_HERO_ai_fwd_z_ew10_full_run1_naive_ai.json` | 622 B | HERO plot artifact (PNG/JSON metadata) | no | outputs not tracked (sensitive run artifacts) |
| TALNET p2 re_entry | `talent/re_entry/output/hero/ARMY_HERO_ai_fwd_z_ew10_full_run1_naive_ai.png` | 123.6 KB | HERO plot artifact (PNG/JSON metadata) | no | outputs not tracked (sensitive run artifacts) |
| TALNET p2 re_entry | `talent/re_entry/output/hero/ARMY_HERO_ai_fwd_z_ew14_full_run1_naive_ai.json` | 622 B | HERO plot artifact (PNG/JSON metadata) | no | outputs not tracked (sensitive run artifacts) |
| TALNET p2 re_entry | `talent/re_entry/output/hero/ARMY_HERO_ai_fwd_z_ew14_full_run1_naive_ai.png` | 130.8 KB | HERO plot artifact (PNG/JSON metadata) | no | outputs not tracked (sensitive run artifacts) |
| TALNET p2 re_entry | `talent/re_entry/output/hero/ARMY_HERO_b1_fwd_z_ew20_full_b13_peer.json` | 617 B | HERO plot artifact (PNG/JSON metadata) | no | outputs not tracked (sensitive run artifacts) |
| TALNET p2 re_entry | `talent/re_entry/output/hero/ARMY_HERO_b1_fwd_z_ew20_full_b13_peer.png` | 135.8 KB | HERO plot artifact (PNG/JSON metadata) | no | outputs not tracked (sensitive run artifacts) |
| TALNET p2 re_entry | `talent/re_entry/output/hero/ARMY_HERO_b2_fwd_z_ew20_full_b13_peer.json` | 616 B | HERO plot artifact (PNG/JSON metadata) | no | outputs not tracked (sensitive run artifacts) |
| TALNET p2 re_entry | `talent/re_entry/output/hero/ARMY_HERO_b2_fwd_z_ew20_full_b13_peer.png` | 136.8 KB | HERO plot artifact (PNG/JSON metadata) | no | outputs not tracked (sensitive run artifacts) |
| TALNET p2 re_entry | `talent/re_entry/output/hero/ARMY_HERO_b3_fwd_z_ew20_full_b13_peer.json` | 622 B | HERO plot artifact (PNG/JSON metadata) | no | outputs not tracked (sensitive run artifacts) |
| TALNET p2 re_entry | `talent/re_entry/output/hero/ARMY_HERO_b3_fwd_z_ew20_full_b13_peer.png` | 142.8 KB | HERO plot artifact (PNG/JSON metadata) | no | outputs not tracked (sensitive run artifacts) |
| TALNET p2 re_entry | `talent/re_entry/rating_window_mode_explanation.md` | 8.4 KB | Documentation / notes | yes | talent/re_entry/ |
| TALNET p2 re_entry | `talent/re_entry/run_army_b123_hero.py` | 12.8 KB | Python module/script | partial | diff vs Cursor re_entry likely |
| TALNET p2 re_entry | `talent/re_entry/run_army_b13_polt_campaign.sh` | 3.0 KB | Shell script | no | diff vs Cursor re_entry likely |
| TALNET p2 re_entry | `talent/re_entry/run_army_bdp_pipeline.sh` | 1.1 KB | Shell script | yes | talent/re_entry/ |
| TALNET p2 re_entry | `talent/re_entry/run_army_hero_naive.py` | 2.6 KB | Python module/script | no | diff vs Cursor re_entry likely |
| TALNET p2 re_entry | `talent/re_entry/untitled.md` | 2.3 KB | Documentation / notes | no | diff vs Cursor re_entry likely |
| TALNET p2 re_entry | `talent/re_entry/untitled.txt` | 0 B | Audit log or scratch | no | diff vs Cursor re_entry likely |
| TALNET p2 assorted | `assorted_scripts/Cursor_PDE.ipynb` | 37.2 KB | Jupyter notebook | no | VDI assorted_scripts bundle |
| TALNET p2 assorted | `assorted_scripts/NATO_lvl.py` | 7.0 KB | Python module/script | yes | talent/talent_pipeline/ |
| TALNET p2 assorted | `assorted_scripts/add_dor_col.py` | 3.8 KB | Python module/script | yes | talent/talent_pipeline/ |
| TALNET p2 assorted | `assorted_scripts/army_act2_probes.py` | 25.1 KB | Python module/script | partial | VDI assorted_scripts bundle |
| TALNET p2 assorted | `assorted_scripts/army_basic_plots.py` | 29.1 KB | Python module/script | partial | VDI assorted_scripts bundle |
| TALNET p2 assorted | `assorted_scripts/army_gallery_paths.py` | 3.1 KB | Python module/script | partial | VDI assorted_scripts bundle |
| TALNET p2 assorted | `assorted_scripts/army_hero_axes.py` | 1.8 KB | Python module/script | partial | VDI assorted_scripts bundle |
| TALNET p2 assorted | `assorted_scripts/army_hero_grid_runner.py` | 4.1 KB | Python module/script | yes | talent/re_entry/ |
| TALNET p2 assorted | `assorted_scripts/army_hero_slide_plot.py` | 12.7 KB | Python module/script | partial | VDI assorted_scripts bundle |
| TALNET p2 assorted | `assorted_scripts/army_pool_size_probe.py` | 7.0 KB | Python module/script | partial | VDI assorted_scripts bundle |
| TALNET p2 assorted | `assorted_scripts/army_run1_3x3_manifest.json` | 3.1 KB | Run manifest or HERO sidecar JSON | no | VDI assorted_scripts bundle |
| TALNET p2 assorted | `assorted_scripts/build_army_data_story.py` | 3.3 KB | Python module/script | yes | talent/re_entry/ |
| TALNET p2 assorted | `assorted_scripts/build_data_story_mosaic.py` | 7.1 KB | Python module/script | no | VDI assorted_scripts bundle |
| TALNET p2 assorted | `assorted_scripts/build_df_masters.py` | 1.8 KB | Python module/script | yes | talent/talent_pipeline/ |
| TALNET p2 assorted | `assorted_scripts/build_yg_dict_501.py` | 9.1 KB | Python module/script | yes | talent/talent_pipeline/ |
| TALNET p2 assorted | `assorted_scripts/catn.sh` | 724 B | Shell script | no | VDI assorted_scripts bundle |
| TALNET p2 assorted | `assorted_scripts/cmd_lvl_from_rank.py` | 11.0 KB | Python module/script | yes | talent/talent_pipeline/ |
| TALNET p2 assorted | `assorted_scripts/composite_cif_curve_snippet.py` | 1.7 KB | Python module/script | yes | talent/talent_pipeline/ |
| TALNET p2 assorted | `assorted_scripts/corrected_merge.py` | 1.2 KB | Python module/script | yes | talent/talent_pipeline/ |
| TALNET p2 assorted | `assorted_scripts/cox_lifelines_significance.py` | 5.8 KB | Python module/script | yes | talent/talent_pipeline/ |
| TALNET p2 assorted | `assorted_scripts/cox_plot_helpers.py` | 51.8 KB | Python module/script | yes | talent/talent_pipeline/ |
| TALNET p2 assorted | `assorted_scripts/cox_plt_chnge.py` | 29.2 KB | Python module/script | yes | talent/talent_pipeline/ |
| TALNET p2 assorted | `assorted_scripts/cr_tb_stratify.py` | 10.0 KB | Python module/script | yes | talent/talent_pipeline/ |
| TALNET p2 assorted | `assorted_scripts/data_synthetic.py` | 7.0 KB | Python module/script | yes | talent/talent_pipeline/ |
| TALNET p2 assorted | `assorted_scripts/df_log_remove.sh` | 95 B | Shell script | no | VDI assorted_scripts bundle |
| TALNET p2 assorted | `assorted_scripts/diag_mosaic_panel_paths.py` | 4.0 KB | Python module/script | yes | talent/re_entry/ |
| TALNET p2 assorted | `assorted_scripts/division_colors.py` | 542 B | Python module/script | yes | talent/talent_pipeline/ |
| TALNET p2 assorted | `assorted_scripts/empirical_team_interval_overlap.py` | 12.9 KB | Python module/script | no | VDI assorted_scripts bundle |
| TALNET p2 assorted | `assorted_scripts/functionsG.py` | 46.3 KB | Python module/script | partial | VDI assorted_scripts bundle |
| TALNET p2 assorted | `assorted_scripts/gallery_mathtext.py` | 8.7 KB | Python module/script | no | VDI assorted_scripts bundle |
| TALNET p2 assorted | `assorted_scripts/hero_gallery_paths.py` | 5.4 KB | Python module/script | no | VDI assorted_scripts bundle |
| TALNET p2 assorted | `assorted_scripts/hero_plot_style.py` | 4.9 KB | Python module/script | no | VDI assorted_scripts bundle |
| TALNET p2 assorted | `assorted_scripts/init_ray_cluster_working.py` | 1.8 KB | Python module/script | yes | talent/talent_pipeline/ |
| TALNET p2 assorted | `assorted_scripts/interval_overlap_paths.py` | 2.9 KB | Python module/script | no | VDI assorted_scripts bundle |
| TALNET p2 assorted | `assorted_scripts/join_oer_to_snapshots_working.py` | 32.9 KB | Python module/script | yes | talent/talent_pipeline/ |
| TALNET p2 assorted | `assorted_scripts/more_functions.py` | 3.8 KB | Python module/script | yes | talent/talent_pipeline/ |
| TALNET p2 assorted | `assorted_scripts/plot_provenance.py` | 6.3 KB | Python module/script | no | VDI assorted_scripts bundle |
| TALNET p2 assorted | `assorted_scripts/py_503_hierarchies.py` | 15.5 KB | Python module/script | yes | talent/talent_pipeline/ |
| TALNET p2 assorted | `assorted_scripts/ray_tmp_clean_working.sh` | 642 B | Shell script | yes | talent/talent_pipeline/ |
| TALNET p2 assorted | `assorted_scripts/run_army_bdp_pipeline.sh` | 1.1 KB | Shell script | partial | VDI assorted_scripts bundle |
| TALNET p2 assorted | `assorted_scripts/story_page_layout.py` | 7.9 KB | Python module/script | no | VDI assorted_scripts bundle |
| TALNET p2 assorted | `assorted_scripts/uic_division_sandbox.py` | 2.5 KB | Python module/script | yes | talent/talent_pipeline/ |
| TALNET p2 assorted | `assorted_scripts/uic_hierarchy_live_sandbox.py` | 5.9 KB | Python module/script | yes | talent/talent_pipeline/ |
| TALNET p2 sports | `sports/12NOV26_archive/541_grandchild_homophily_assign.py` | 17.0 KB | Frozen Nov 12 archive copy | partial | overlap with repo sports/ — not fully diffed |
| TALNET p2 sports | `sports/541_grandchild_homophily_assign.py` | 17.0 KB | Python module/script | partial | overlap with repo sports/ — not fully diffed |
| TALNET p2 sports | `sports/scripts/12NOV26_archive/build_data_story_mosaic.py` | 7.1 KB | Frozen Nov 12 archive copy | partial | overlap with repo sports/ — not fully diffed |
| TALNET p2 sports | `sports/scripts/12NOV26_archive/empirical_team_interval_overlap.py` | 12.5 KB | Frozen Nov 12 archive copy | partial | overlap with repo sports/ — not fully diffed |
| TALNET p2 sports | `sports/scripts/12NOV26_archive/gallery_mathtext.py` | 8.7 KB | Frozen Nov 12 archive copy | partial | overlap with repo sports/ — not fully diffed |
| TALNET p2 sports | `sports/scripts/12NOV26_archive/hero_plot_style.py` | 4.7 KB | Frozen Nov 12 archive copy | partial | overlap with repo sports/ — not fully diffed |
| TALNET p2 sports | `sports/scripts/12NOV26_archive/plot_provenance.py` | 6.3 KB | Frozen Nov 12 archive copy | partial | overlap with repo sports/ — not fully diffed |
| TALNET p2 sports | `sports/scripts/12NOV26_archive/story_page_layout.py` | 7.9 KB | Frozen Nov 12 archive copy | partial | overlap with repo sports/ — not fully diffed |
| TALNET p2 sports | `sports/scripts/build_data_story_mosaic.py` | 7.1 KB | Python module/script | partial | overlap with repo sports/ — not fully diffed |
| TALNET p2 sports | `sports/scripts/empirical_team_interval_overlap.py` | 12.9 KB | Python module/script | partial | overlap with repo sports/ — not fully diffed |
| TALNET p2 sports | `sports/scripts/gallery_mathtext.py` | 8.7 KB | Python module/script | partial | overlap with repo sports/ — not fully diffed |
| TALNET p2 sports | `sports/scripts/hero_gallery_paths.py` | 5.4 KB | Python module/script | partial | overlap with repo sports/ — not fully diffed |
| TALNET p2 sports | `sports/scripts/hero_plot_style.py` | 4.9 KB | Python module/script | partial | overlap with repo sports/ — not fully diffed |
| TALNET p2 sports | `sports/scripts/interval_overlap_paths.py` | 2.9 KB | Python module/script | partial | overlap with repo sports/ — not fully diffed |
| TALNET p2 sports | `sports/scripts/plot_provenance.py` | 6.3 KB | Python module/script | partial | overlap with repo sports/ — not fully diffed |
| TALNET p2 sports | `sports/scripts/story_page_layout.py` | 7.9 KB | Python module/script | partial | overlap with repo sports/ — not fully diffed |
| TALNET p3 cox | `cox/cox/cox_plots/cr_star_pool_interactio_none_b8_ew_noOER_2002-2022.png` | 681.1 KB | Cox or HERO figure output | no | download-only; Cox PNG archive |
| TALNET p3 cox | `cox/cox/cox_plots/cr_star_pool_interactio_none_b8_ew_noOER_2002-2022_cif_bars.png` | 102.5 KB | Cox or HERO figure output | no | download-only; Cox PNG archive |
| TALNET p3 cox | `cox/cox/cox_plots/cr_star_pool_interactio_none_b8_ew_noOER_2002-2022_metadata_card.png` | 187.5 KB | Cox or HERO figure output | no | download-only; Cox PNG archive |
| TALNET p3 cox | `cox/cox/cox_plots/cr_z_pool_loo_fwd_none_b8_ew_noOER_2002-2022.png` | 665.8 KB | Cox or HERO figure output | no | download-only; Cox PNG archive |
| TALNET p3 cox | `cox/cox/cox_plots/cr_z_pool_loo_fwd_none_b8_ew_noOER_2002-2022_cif_bars.png` | 100.2 KB | Cox or HERO figure output | no | download-only; Cox PNG archive |
| TALNET p3 cox | `cox/cox/cox_plots/cr_z_pool_loo_fwd_none_b8_ew_noOER_2002-2022_metadata_card.png` | 190.0 KB | Cox or HERO figure output | no | download-only; Cox PNG archive |
| TALNET p3 cox | `cox/cox/cox_plots/cr_z_pool_mean_fwd_none_b8_ew_noOER_2002-2022.png` | 679.6 KB | Cox or HERO figure output | no | download-only; Cox PNG archive |
| TALNET p3 cox | `cox/cox/cox_plots/cr_z_pool_mean_fwd_none_b8_ew_noOER_2002-2022_cif_bars.png` | 108.0 KB | Cox or HERO figure output | no | download-only; Cox PNG archive |
| TALNET p3 cox | `cox/cox/cox_plots/cr_z_pool_mean_fwd_none_b8_ew_noOER_2002-2022_metadata_card.png` | 189.0 KB | Cox or HERO figure output | no | download-only; Cox PNG archive |
| TALNET p3 cox | `cox/cox/cox_plots/cr_z_pool_minus_loo_fwd_none_b8_ew_noOER_2002-2022.png` | 682.6 KB | Cox or HERO figure output | no | download-only; Cox PNG archive |
| TALNET p3 cox | `cox/cox/cox_plots/cr_z_pool_minus_loo_fwd_none_b8_ew_noOER_2002-2022_cif_bars.png` | 108.0 KB | Cox or HERO figure output | no | download-only; Cox PNG archive |
| TALNET p3 cox | `cox/cox/cox_plots/cr_z_pool_minus_loo_fwd_none_b8_ew_noOER_2002-2022_metadata_card.png` | 189.8 KB | Cox or HERO figure output | no | download-only; Cox PNG archive |
| TALNET p3 cox | `cox/cox/cox_plots/cr_z_tb_r_fwd_divname_cat_na_noOER_2002-2022.png` | 863.6 KB | Cox or HERO figure output | no | download-only; Cox PNG archive |
| TALNET p3 cox | `cox/cox/cox_plots/cr_z_tb_r_fwd_divname_cat_na_noOER_2002-2022_cif_bars.png` | 157.5 KB | Cox or HERO figure output | no | download-only; Cox PNG archive |
| TALNET p3 cox | `cox/cox/cox_plots/cr_z_tb_r_fwd_divname_cat_na_noOER_2002-2022_metadata_card.png` | 182.4 KB | Cox or HERO figure output | no | download-only; Cox PNG archive |
| TALNET p3 cox | `cox/cox/cox_plots/cr_z_tb_r_fwd_none_b8_ew_noOER_2002-2022.png` | 665.3 KB | Cox or HERO figure output | no | download-only; Cox PNG archive |
| TALNET p3 cox | `cox/cox/cox_plots/cr_z_tb_r_fwd_none_b8_ew_noOER_2002-2022_cif_bars.png` | 107.8 KB | Cox or HERO figure output | no | download-only; Cox PNG archive |
| TALNET p3 cox | `cox/cox/cox_plots/cr_z_tb_r_fwd_none_b8_ew_noOER_2002-2022_metadata_card.png` | 188.2 KB | Cox or HERO figure output | no | download-only; Cox PNG archive |
| TALNET p3 cox | `cox/cox/cox_results/distribution_pool_size_snr_fwd.png` | 90.9 KB | Cox or HERO figure output | no | download-only; Cox PNG archive |
