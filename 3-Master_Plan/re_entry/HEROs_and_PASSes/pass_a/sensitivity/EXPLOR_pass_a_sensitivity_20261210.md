# Pass A sensitivity exploration — archive memo

**First written:** 10 December 2026 · **Last synced:** 10 December 2026 (+DFT `min5`/`min200` all-ps)  
**Folder:** [`pass_a/sensitivity/`](.)  
**Status:** Exploratory archive — not manuscript-final.

## YOU ARE HERE

| Need | Go to |
|------|--------|
| Best inverted-U (+DFT PPM) | [§D](#d--dft--ppm--ew10--mg10--last-ps-season-windows) · `HERO_ew10_dft_min20_mg10_15_21_last_ps.png` |
| +DFT minutes ladder (**all-ps** sensitivity) | [§B](#b--wrong-grain--all-ps-allt-and-dft-minutes-ladder) |
| Points vs PPM | [§E](#e--season-points-z--allt--dft) |
| Regenerate | [§Reproduce](#reproduce) |

*(21 modern HERO PNGs + 18 naïve + 7 legacy in this folder.)*

---

## A — PPM · ALLT · 2009–2021 · last-ps · mg10 (minutes ladder)

| Figure | perf | panel | min | n PS | β₂ | peak rate | Read |
|--------|------|-------|-----|------|-----|-----------|------|
| `HERO_ew10_allt_min20_mg10_9_21_last_ps.png` | ppm | last-ps | 20.0 | 22,795 | +0.0017 | 4.05% | LPM ~flat · rises→high pool-Q |
| `HERO_ew10_allt_min40_mg10_9_21_last_ps.png` | ppm | last-ps | 40.0 | 21,487 | +0.0393 | 5.98% | LPM convex · rises→high pool-Q |
| `HERO_ew10_allt_min100_mg10_9_21_last_ps.png` | ppm | last-ps | 100.0 | 19,723 | +0.0443 | 6.34% | LPM convex · rises→high pool-Q |
| `HERO_ew10_allt_min200_mg10_9_21_last_ps.png` | ppm | last-ps | 200.0 | 17,912 | +0.0438 | 7.16% | LPM convex · rises→high pool-Q |

![HERO_ew10_allt_min20_mg10_9_21_last_ps.png](HERO_ew10_allt_min20_mg10_9_21_last_ps.png)

*Naïve:* `PASS_A_naive_ability_ew10_allt_min20_mg10_9_21_last_ps.png`

![HERO_ew10_allt_min200_mg10_9_21_last_ps.png](HERO_ew10_allt_min200_mg10_9_21_last_ps.png)

*Naïve:* `PASS_A_naive_ability_ew10_allt_min200_mg10_9_21_last_ps.png`

### Takeaways

- **min20 last-ps:** β₂ ≈ **+0.002**; bars rise toward high pool-Q.
- **min40–200:** β₂ **≈ +0.04** — monotone / rotation subsample.

---

## B — Wrong grain — `all-ps` (ALLT and +DFT minutes ladder)

| Figure | perf | panel | min | n PS | β₂ | peak rate | Read |
|--------|------|-------|-----|------|-----|-----------|------|
| `HERO_ew10_dft_min5_mg10_9_21.png` | ppm | all-ps | 5.0 | 24,527 | +0.0119 | 7.67% | LPM convex · peak low pool-Q |
| `HERO_ew10_allt_min20_mg10_9_21.png` | ppm | all-ps | 20.0 | 54,582 | +0.0110 | 3.76% | LPM convex · rises→high pool-Q |
| `HERO_ew10_dft_min20_mg10_9_21.png` | ppm | all-ps | 20.0 | 22,083 | +0.0326 | 8.73% | LPM convex · rises→high pool-Q |
| `HERO_ew10_dft_min200_mg10_9_21.png` | ppm | all-ps | 200.0 | 17,087 | +0.0917 | 11.02% | LPM convex · rises→high pool-Q |

![HERO_ew10_dft_min5_mg10_9_21.png](HERO_ew10_dft_min5_mg10_9_21.png)

*Naïve:* `PASS_A_naive_ability_ew10_dft_min5_mg10_9_21.png`

![HERO_ew10_dft_min20_mg10_9_21.png](HERO_ew10_dft_min20_mg10_9_21.png)

*Naïve:* `PASS_A_naive_ability_ew10_dft_min20_mg10_9_21.png`

![HERO_ew10_dft_min200_mg10_9_21.png](HERO_ew10_dft_min200_mg10_9_21.png)

*Naïve:* `PASS_A_naive_ability_ew10_dft_min200_mg10_9_21.png`

### Takeaways

- Prefer **`last_ps`** for draft-rate cross-sections.
- **+DFT all-ps 9–21:** `min5` → `min20` → `min200` raises peak draft (~7.7% → 8.7% → **11%**) and β₂ (**+0.012 → +0.033 → +0.092**).
- ALLT all-ps reference: `HERO_ew10_allt_min20_mg10_9_21.png` (54,582 PS).

---

## C — PPM · ALLT · 2011–2021 · last-ps (min / mg sensitivity)

| Figure | perf | panel | min | n PS | β₂ | peak rate | Read |
|--------|------|-------|-----|------|-----|-----------|------|
| `HERO_ew10_allt_min5_mg10_11_21_last_ps.png` | ppm | last-ps | 5.0 | 21,831 | +0.0040 | 3.88% | LPM ~flat · peak low pool-Q |
| `HERO_ew10_allt_min5_mg5_11_21_last_ps.png` | ppm | last-ps | 5.0 | 22,104 | +0.0006 | 3.41% | LPM ~flat · peak low pool-Q |
| `HERO_ew10_allt_min20_mg10_11_21_last_ps.png` | ppm | last-ps | 20.0 | 19,803 | -0.0091 | 3.45% | LPM concave · rises→high pool-Q |
| `HERO_ew10_allt_min20_mg2_11_21_last_ps.png` | ppm | last-ps | 20.0 | 22,294 | -0.0254 | 3.02% | LPM concave · rises→high pool-Q |
| `HERO_ew10_allt_min20_mg5_11_21_last_ps.png` | ppm | last-ps | 20.0 | 20,043 | -0.0122 | 3.35% | LPM concave · rises→high pool-Q |

![HERO_ew10_allt_min20_mg10_11_21_last_ps.png](HERO_ew10_allt_min20_mg10_11_21_last_ps.png)

*Naïve:* `PASS_A_naive_ability_ew10_allt_min20_mg10_11_21_last_ps.png`

### Takeaways

- **11–21** window: concavity at mg10 min20 (β₂ ≈ **−0.009**).
- Looser **mg (2, 5)** → more negative β₂.

---

## D — +DFT · PPM · EW10 · mg10 · **last-ps** (season windows)

| Figure | perf | panel | min | n PS | β₂ | peak rate | Read |
|--------|------|-------|-----|------|-----|-----------|------|
| `HERO_ew10_dft_min20_mg10_9_21_last_ps.png` | ppm | last-ps | 20.0 | 9,483 | +0.0316 | 10.61% | LPM convex · peak low pool-Q |
| `HERO_ew10_dft_min20_mg10_15_21_last_ps.png` | ppm | last-ps | 20.0 | 4,475 | -0.0229 | 11.30% | LPM concave · peak bin 2 |

![HERO_ew10_dft_min20_mg10_15_21_last_ps.png](HERO_ew10_dft_min20_mg10_15_21_last_ps.png)

![HERO_ew10_dft_min20_mg10_9_21_last_ps.png](HERO_ew10_dft_min20_mg10_9_21_last_ps.png)

*Naïve:* `PASS_A_naive_ability_ew10_dft_min20_mg10_9_21_last_ps.png`

### Takeaways

- **2015–2021 last-ps:** inverted-U (β₂ ≈ **−0.023**).
- **2009–2021 last-ps min20:** β₂ **+0.032** — longer window flattens concavity on +DFT.

---

## E — Season points z · ALLT & +DFT

| Figure | perf | panel | min | n PS | β₂ | peak rate | Read |
|--------|------|-------|-----|------|-----|-----------|------|
| `HERO_points_ew10_allt_min20_mg10_9_21_last_ps.png` | points | last-ps | 20.0 | 22,795 | -0.0134 | 5.40% | LPM concave · rises→high pool-Q |
| `HERO_points_ew16_allt_min20_mg10_9_21_last_ps.png` | points | last-ps | 20.0 | 22,795 | -0.0134 | 5.71% | LPM concave · rises→high pool-Q |
| `HERO_points_q16_allt_min20_mg10_9_21_last_ps.png` | points | last-ps | 20.0 | 22,795 | -0.0134 | 4.85% | LPM concave · rises→high pool-Q |
| `HERO_points_ew10_dft_min20_mg10_15_21_last_ps.png` | points | last-ps | 20.0 | 4,475 | -0.1399 | 9.79% | LPM concave · peak bin 3 |
| `HERO_points_ew16_dft_min20_mg10_15_21_last_ps.png` | points | last-ps | 20.0 | 4,475 | -0.1399 | 10.50% | LPM concave · peak bin 4 |
| `HERO_points_ew8_dft_min20_mg10_15_21_last_ps.png` | points | last-ps | 20.0 | 4,475 | -0.1399 | 9.37% | LPM concave · peak bin 5 |

![HERO_points_ew10_allt_min20_mg10_9_21_last_ps.png](HERO_points_ew10_allt_min20_mg10_9_21_last_ps.png)

*Naïve:* `PASS_A_naive_ability_points_ew10_allt_min20_mg10_9_21_last_ps.png`

![HERO_points_ew10_dft_min20_mg10_15_21_last_ps.png](HERO_points_ew10_dft_min20_mg10_15_21_last_ps.png)

*Naïve:* `PASS_A_naive_ability_points_ew10_dft_min20_mg10_15_21_last_ps.png`

### Takeaways

- ALLT: β₂ ≈ **−0.013** but bars often rise to top pool-Q bins.
- +DFT 2015–21 points: β₂ ≈ **−0.14** (EW8/10/16 identical LPM).

---

## Naïve ability panels

**18** files.

- `PASS_A_naive_ability_ew10_allt_min100_mg10_9_21_last_ps.png` (vent↔rate r=+0.81)
- `PASS_A_naive_ability_ew10_allt_min200_mg10_9_21_last_ps.png` (vent↔rate r=+0.83)
- `PASS_A_naive_ability_ew10_allt_min20_mg10_11_21_last_ps.png` (vent↔rate r=+0.81)
- `PASS_A_naive_ability_ew10_allt_min20_mg10_9_21.png` (vent↔rate r=+0.85)
- `PASS_A_naive_ability_ew10_allt_min20_mg10_9_21_last_ps.png` (vent↔rate r=+0.80)
- `PASS_A_naive_ability_ew10_allt_min20_mg2_11_21_last_ps.png` (vent↔rate r=+0.81)
- `PASS_A_naive_ability_ew10_allt_min20_mg5_11_21_last_ps.png` (vent↔rate r=+0.81)
- `PASS_A_naive_ability_ew10_allt_min40_mg10_9_21_last_ps.png` (vent↔rate r=+0.80)
- `PASS_A_naive_ability_ew10_allt_min5_mg10_11_21_last_ps.png` (vent↔rate r=+0.82)
- `PASS_A_naive_ability_ew10_allt_min5_mg5_11_21_last_ps.png` (vent↔rate r=+0.83)
- `PASS_A_naive_ability_ew10_dft_min200_mg10_9_21.png` (vent↔rate r=+0.88)
- `PASS_A_naive_ability_ew10_dft_min20_mg10_9_21.png` (vent↔rate r=+0.87)
- `PASS_A_naive_ability_ew10_dft_min20_mg10_9_21_last_ps.png` (vent↔rate r=+0.83)
- `PASS_A_naive_ability_ew10_dft_min5_mg10_9_21.png` (vent↔rate r=+0.89)
- `PASS_A_naive_ability_points_ew10_allt_min20_mg10_9_21_last_ps.png` (vent↔rate r=+0.69)
- `PASS_A_naive_ability_points_ew10_dft_min20_mg10_15_21_last_ps.png` (vent↔rate r=+0.78)
- `PASS_A_naive_ability_points_ew16_allt_min20_mg10_9_21_last_ps.png` (vent↔rate r=+0.65)
- `PASS_A_naive_ability_points_q16_allt_min20_mg10_9_21_last_ps.png` (vent↔rate r=+0.65)

---

## Legacy `HERO_inverted_u_empirical_*`

- `HERO_inverted_u_empirical_bpm_poolq_loo_16quantile_winsor0199_min20_2011_2021.png`
- `HERO_inverted_u_empirical_obpm_poolq_loo_16quantile_winsor0199_min20_2011_2021.png`
- `HERO_inverted_u_empirical_ppm_poolq_loo_16quantile_winsor0199_min0_2011_2021.png`
- `HERO_inverted_u_empirical_ppm_poolq_loo_16quantile_winsor0199_min1_2011_2021.png`
- `HERO_inverted_u_empirical_ppm_poolq_loo_16quantile_winsor0199_min20_2011_2021_dft.png`
- `HERO_inverted_u_empirical_ppm_poolq_loo_16quantile_winsor0595_min0_2011_2021.png`
- `HERO_inverted_u_empirical_ppm_poolq_loo_16quantile_winsor0595_min20_2011_2021.png`

---

## Synthesis

1. **`last-ps`** for ever-Y figures.
2. **+DFT + 2015–2021** = strongest inverted-U.
3. **High `min_minutes`** → convex LPM (ALLT and +DFT).
4. **`all-ps` +DFT min ladder** documents same minutes confound at team-draftee scale.

## Reproduce

```bash
python sports/scripts/pass_a_empirical_bundle.py --season-min 2015 --season-max 2021 \
  --panel-rows last-ps --poolq-binning equal_width --n-bins 10 --perf-metric ppm --dft --naive-panel
```

## PDF — `pdf_styles_figures.css` via `./scripts/convert_single_md_to_pdf.sh` on this path.

### Thread log

| Date | Change |
|------|--------|
| 2026-12-10 | Initial archive |
| 2026-12-10 | +DFT `min5`/`min20`/`min200` all-ps 9–21; naïve pairs; §B/D split |
