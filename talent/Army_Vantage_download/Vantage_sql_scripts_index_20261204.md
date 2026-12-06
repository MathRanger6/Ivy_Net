# SQL scripts index — Vantage `scripts/sql_scripts/`

**Source:** `TALNET_Down_20261204.zip` → extract at `_sync_work_20261204_TALNET_down/inner/scripts/sql_scripts/`.

**Relation to 502:** `502_working.ipynb` inlines the **PID cull + snap window + `b_502_base`** logic; these `.sql` files are the **standalone VDI versions** named in 502 comments (`build_pids_o.sql`, etc.). **Not synced to git** as of this manifest (see [`Vantage_download_manifest_20261204.md`](Vantage_download_manifest_20261204.md)).

**MV name drift:** Several scripts (e.g. `build_pids_o.sql`, `pipeline.sql`) read `study_talent_net.mv_fouo_uz_master_ad_army_v3a`; synced **502** uses `mv_master_ad_army_qtr_v3a`. Treat SQL as provenance / legacy VDI naming — reconcile to the MV used for the November run, not assume equivalence without DBA confirmation.

**Count:** 30 files.

## Index

| File | ~bytes | One-line purpose |
|------|--------|------------------|
| `2_create_oema_oer_master_culld.sql` | 191 | Cull/filter step on OEM A OER master after combined eval build. |
| `TESTY.sql` | 27 | Smoke-test query (trivial). |
| `build_lkup_hier_master.sql` | 270 | Build hierarchy master lookup (UIC parent/child rollups). |
| `build_pids_o.sql` | 1313 | Build `pids_o`: distinct commissioned officer PIDs from master MV (rank_grp OJ/OS, exclude BAD% PIDs). |
| `build_pids_o_culld.sql` | 681 | Build `pids_o_culld` = `pids_o` minus `ref_cull_pids` (officers kept for 502 base). |
| `build_ref_cull_mos.sql` | 433 | Load bad MOS codes into `ref_cull_mos` (companion to MOSCULL.csv / 502 CELL 0.5). |
| `build_ref_cull_pids.sql` | 1446 | Build `ref_cull_pids`: officer PIDs whose `pri_svc_occ_cd` matches a culled MOS. |
| `create_good_ees_evals_from_pids_o.sql` | 595 | Restrict ‘good’ EES eval rows to officers in `pids_o`. |
| `create_good_eval_os_er.sql` | 271 | Filter good eval records for officer snapshot / ER linkage. |
| `create_lkup_drrs_merged.sql` | 118 | Merge/build DRRS lookup used for organizational or rating metadata joins. |
| `create_oema_er_combined_evals.sql` | 4611 | Combine OEM A enlisted/officer evaluation sources into unified eval staging table. |
| `create_oema_er_combined_evals_new.sql` | 480 | Revised combined eval build (successor rules to `create_oema_er_combined_evals.sql`). |
| `create_oema_os_only.sql` | 858 | Officer-snapshot (OS) subset extract from OEM A paths. |
| `create_pids_o.sql` | 448 | Alternate/simpler `create_pids_o` table DDL (same officer-PID filter family as build_pids_o). |
| `create_pids_o_all.sql` | 340 | Broader `pids_o_all` PID list (less restrictive than commissioned-only pids_o). |
| `create_pids_o_culld.sql` | 553 | SQL-native `pids_o_culld` creation (EXCEPT culled PIDs). |
| `create_ref_cull_pids.sql` | 826 | DDL/CTAS variant for `ref_cull_pids` from master + MOS cull list. |
| `create_snapshots.sql` | 223 | Distinct snapshot dates table from master MV (502 snap-window precursor). |
| `create_throw_me_away.sql` | 78 | Disposable test table DDL (safe to ignore). |
| `create_uics_master_d_pde.sql` | 122 | UIC master dimension table for PDE assignment fields. |
| `drop_ref_cull.sql` | 105 | Drop ref_cull / MOS cull helper tables (cleanup script). |
| `get_snpsht_duplicates.sql` | 290 | QA: find duplicate snapshot dates or duplicate snapshot keys in master. |
| `hier_master_1.sql` | 160 | Hierarchy master build — stage 1 (exploratory / partial UIC tree). |
| `hier_master_2.sql` | 229 | Hierarchy master build — stage 2 (depends on stage 1 outputs). |
| `hierarchy_lkup_exploration.sql` | 287 | Ad hoc hierarchy lookup probes (not production pipeline). |
| `pipeline.sql` | 9988 | Legacy end-to-end SQL pipeline orchestration (multi-step CTAS chain; pre-notebook era). |
| `suffix_exploration.sql` | 287 | Explore UIC or unit suffix conventions in hierarchy data. |
| `trashy_steps.sql` | 475 | Scratch SQL steps (deprecated experiments; do not treat as authoritative). |
| `uicky.sql` | 478 | UIC key / assignment anomaly exploration. |
| `uni.sql` | 190 | Union/combine utility for reconciling two hierarchy or eval extracts. |

## Suggested clusters (CODA B1)

| Cluster | Files |
|---------|-------|
| **502 PID gate (officer sample)** | `build_pids_o.sql`, `build_ref_cull_mos.sql`, `build_ref_cull_pids.sql`, `build_pids_o_culld.sql`, `create_pids_o*.sql`, `create_ref_cull_pids.sql`, `create_snapshots.sql`, `drop_ref_cull.sql` |
| **OER / eval linkage (501–512 era)** | `pipeline.sql`, `create_oema_er_combined_evals*.sql`, `2_create_oema_oer_master_culld.sql`, `create_oema_os_only.sql`, `create_good_ees_evals_from_pids_o.sql`, `create_good_eval_os_er.sql` |
| **UIC / hierarchy (503)** | `build_lkup_hier_master.sql`, `create_uics_master_d_pde.sql`, `hier_master_1.sql`, `hier_master_2.sql`, `create_lkup_drrs_merged.sql` |
| **Exploration / scratch** | `hierarchy_lkup_exploration.sql`, `uicky.sql`, `suffix_exploration.sql`, `uni.sql`, `trashy_steps.sql`, `get_snpsht_duplicates.sql`, `TESTY.sql`, `create_throw_me_away.sql` |

