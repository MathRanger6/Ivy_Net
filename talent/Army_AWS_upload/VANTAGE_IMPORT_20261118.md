# Vantage import — cumulative peer + reload fix (18 Nov 2026)

**Zip:** `VANTAGE_CUM_PEER_20261118.zip`  
**Submit to queue tonight; deploy tomorrow on 520 workspace root.**

---

## 1. Unzip

Unzip to a **staging folder** on VDI (keep it; do not delete after deploy).

---

## 2. Overwrite at **520 workspace root** (flat, next to `520_pipeline_cox_working.ipynb`)

| File | Purpose |
|------|---------|
| `pipeline_config.py` | Cumulative column names; **§1b** `reload_pipeline_config_profile()` + chains |
| `pipeline_config_div_name.py` | Profile chain (unchanged logic; ship with zip) |
| `pipeline_config_b13_plots.py` | Profile chain |
| `pipeline_config_b13_cum_peer.py` | Campaign: cum on, z cols, `HERO_TAG`; optional Cell 11 CR plot list |
| `army_cumulative_peer.py` | Cell 5 cumulative metrics |
| `add_cum_oer_metrics_mod_working.py` | **Cell 5 pools** — ship **724-line** `talent_pipeline` copy, not peer-scrub download |
| `army_pool_membership_audit.py` | Read-only pool troubleshoot: `python army_pool_membership_audit.py` |
| `cum_peer_sanity_check.py` | Optional: `python cum_peer_sanity_check.py` |
| `cum_peer_loo_path_plot.py` | Optional: path diagnostic PNG |
| `520_pipeline_cox_working.ipynb` | Cell 0 reload chain; Cell 5 hook |

---

## 3. HERO axis helper (not flat root)

| From zip | On Vantage |
|----------|------------|
| `talent/re_entry/army_hero_axes.py` | Same relative path under repo/520 tree (`talent/re_entry/army_hero_axes.py`) |

Needed for future `cum_b1` / `cum_b2` / `cum_b3` in `army_hero_grid_runner.py`. HERO tonight can still use `--plot-var z_cum_*`.

---

## 4. After copy

0. **Morning pool check** (read-only, after Cell 5 feather exists):  
   `python army_pool_membership_audit.py`  
   → stdout + `army_pool_membership_audit_YYYYMMDD_HHMMSS.txt` in 520 root. Look for **`MATCH True`** on focal row.

1. **Kernel restart** → run **Cell 0** with `pip_config_file = 'pipeline_config_b13_cum_peer'`.
2. Remove Vantage-only hacks if present: `refresh_profile_chain()` paired with every `reload_pipeline_config()` (zip makes that unnecessary).
3. Run `python army_cumulative_peer.py` → `SYN001 cumulative peer self-test OK`.

---

## 5. What this zip does **not** replace

- Your **Vantage notebook edits** (profile string, CELL flags) — still manual.
- `functionsG.py`, helpers, feathers, data — must already exist.

---

## 6. HERO (official B1–B3 cumulative panels)

From 520 root, after feathers have `z_cum_*`:

```bash
python talent/re_entry/army_hero_slide_plot.py \
  --input big_dfs/df_pipeline_11_cox_analysis.feather \
  --n-bins 8 --axis b2 --direction fwd --scale z --band full \
  --bin-method equal_width --plot-var z_cum_pool_loo_snr_fwd \
  --min-pool-size 3 --min-group-size 3 --outcome last_event \
  --tag b13_cum_peer
```

(B1/B3: change `--axis` and `--plot-var` to `z_cum_pool_mean_snr_fwd` / `z_cum_pool_minus_loo_snr_fwd`.)

Cell 11 **competing-risks** plots (`./cox/cox_plots/`) are separate from HERO; controlled only if `PLOT_CONFIG['plots']` block in `pipeline_config_b13_cum_peer.py` is present (see COMPASS note).

---

## 7. Local reference (not in zip)

`5-Manuscript/03_Data_and_Empirics/notes/20261117_COMPASS_Army_B4_and_cumulative_peer.md` — YOU ARE HERE after 17 Nov run.