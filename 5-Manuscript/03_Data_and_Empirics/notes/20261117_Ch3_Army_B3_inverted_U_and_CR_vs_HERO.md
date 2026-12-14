**File:** `5-Manuscript/03_Data_and_Empirics/notes/20261117_Ch3_Army_B3_inverted_U_and_CR_vs_HERO.md`

# Army B3 — why the inverted U on relative standing, and CR vs HERO

**For:** Charles (defense framing, Army Ch.3)  
**Date:** 17 November 2026  
**Status:** Expository note — not a causal claim  
**Pairs with:** `20261117_Ch3_CODA_Army_cumulative_peer_B123_DEFINITION_DRAFT.md`, `CANONICAL_HERO_LOCK.md`, CR composite on `z_pool_minus_mean_snr_fwd` (B3)

---

## Part 1 — Plain English: why we might see an inverted U on relative standing (B3)

**What B3 is.** Each officer gets a number that says how far **their own** senior-rater top-box record sits **above or below the average of their peers** in the same senior-rater pool, with themselves left out of that average. High B3 means “I looked strong **compared to the officers I was rated with.”** Low B3 means “I looked weak compared to that group.”

**What the inverted U says.** Officers in the **middle–upper** part of that relative-standing scale are most likely to **end up promoted** in the cumulative sense (and, in your CR figure, least likely to **exit**). Officers who are **far below** peers promote less — that is easy. The punch is the **tails**: promotion is **not** highest in the extreme “most above peers” bin; it **falls off** again at the top, while **attrition** can **rise** again at the bottom and the top. That is the “upside-down U” that started the project.

**Why that pattern is plausible (working hypotheses, not proven by the figure alone):**

1. **Promotion is about “strong in context,” not “largest gap on paper.”** Boards and packets are built from senior-rater pools. Relative standing matters, but the officers who actually get selected often look like **clear winners in a plausible cohort** — not odd outliers whose entire record is a extreme gap score. The **upper-middle** of B3 can be “obviously above the pool” without being the thin extreme tail.

2. **Extreme B3 mixes different kinds of careers.** A very high bin can blend officers who are **genuinely stellar** with officers who are **one of a few strong people in a weak pool** (gap looks huge but the organization does not treat that as the same as sustaining excellence in a **hard** pool). It can also blend **late** sorting: terminal snapshot B3 may look extreme after a move. Promotion and attrition can both behave differently in that mixture than in the thick upper-middle.

3. **Competing outcomes share the same axis.** Your CR panels show **attrition** rising again at low and high B3 while promotion peaks in the middle. That is not “high relative standing hurts promotion” in isolation; it is “**tails of the relative-standing distribution are harder places to finish the CPT→MAJ race**” — whether you exit or you never accumulate promotion. The inverted U on **promotion** is easier to read when **attrition** is **U-shaped** in the opposite direction.

4. **Hard peers vs relative rank (why B3 bends when B2 may not).** B2 asks “how strong was the pond?” Better ponds can line up with more promotion in a **roughly increasing** way. B3 asks “where did **you** sit in the pond?” That folds **your** performance and **peer level** together. Sorting, reassignment, and pool difficulty can produce a **sweet spot** (clearly above peers) and **weaker tails** (below peers; or extremely above peers in thin, selected subgroups) **without** requiring the same shape on B2.

5. **What would weaken the story (honest limits).** Last-snapshot binning ignores **years** in hard units before a late transfer (**cumulative peer** is meant to test that). Quantile vs equal-width bins, thin far tails, and open cases at the end of follow-up still matter. A weaker U after sensitivity is **evidence**, not failure.

**What we do *not* claim from the U alone.** We do not claim a formal congestion theorem, a causal “peers harm you at the top,” or that every domain must show the same shape. We claim the **Army**, on **B3 relative standing**, shows a **non-monotone** link between that construct and **competing** promotion and attrition accumulation — which justified building the rest of the empirical program.

---

## Part 2 — CR final CIF histograms vs HERO promotion bars (same B3, different estimand)

### Shared ingredients

| Ingredient | Typical setting (Run 1 / B13 campaign) |
|------------|----------------------------------------|
| **Peer axis** | B3: `pool_minus_loo_snr_fwd` or z-scored `z_pool_minus_loo_snr_fwd` (same construct; column naming may say `pool_minus_mean` in older labels when LOO is active) |
| **Who is in the figure** | Officers who pass campaign filters (`min_pool`, zero-OER rule, etc.) |
| **How bins are assigned** | From each officer’s **last kept row** in the Cox/survival panel (Cell 11 collapse rule for HERO; same last-row bin for CR bar panels when configured that way) |
| **Time origin** | Days from **CPT date of rank** for CR curves |

### Competing-risks figure (your impetus composite)

**Top panels — curves over time**

- Officers are grouped into B3 bins **once** (e.g. Q1–Q10 on z-scored relative standing).
- For each bin, the **promotion** curve plots the **cumulative share** of that bin who have **promoted by day t**, using a fixed denominator (officers originally in the bin).
- **Attrition** is the parallel cumulative exit curve.
- Curves can **plateau below 1** because some officers are still **open** (neither promoted nor exited by study end) or because the competing-risk bookkeeping keeps them in the denominator without a promotion step.

**Bottom panels — “Final CIF” bar charts**

- **Y-axis:** **Final cumulative incidence** for promotion (left) or attrition (right) at the end of the plotted horizon — the **height the step function reaches**, not a new re-binning each year.
- **X-axis:** Same B3 bins as the curves.
- **Interpretation in English:** “Among officers who looked **this** far above or below their LOO peers **at the terminal bin assignment**, what **fraction eventually** hit promotion (or attrition) by the end of follow-up?”

This is the figure that showed **promotion inverted-U** and **attrition U-shaped** together — the intellectual spark.

### HERO bar chart (e.g. `b13_Plots_Army` B3, EW8/EW10)

**Single outcome panel**

- **One row per officer** — last snapshot by `stop_time` (Cell 11 grain).
- **Y-axis:** **Promotion rate** = fraction of officers in the bin with **`event == 1` on that last row** (`outcome = last_event` in plot config).
- **Not** the same as “ever promoted on any row” unless you explicitly switch HERO to `ever_promoted`.

**Interpretation in English:** “Among officers whose **last observed** survival row falls in this B3 bin, what **share have promotion coded on that last row**?”

### Side-by-side comparison (defense-safe wording)

| Question | CR final CIF (promotion bar) | HERO B3 (`last_event`) |
|----------|-------------------------------|-------------------------|
| **Outcome** | Cumulative promotion incidence to horizon | Promotion indicator on **last** panel row |
| **Timing** | Uses **when** promotions occur over the CPT spell | **Does not** put time on the x-axis; collapses to yes/no on last row |
| **Attrition / open** | Modelled as **competing** curve; promotion bars net of that story in the **pair** of panels | Officers with `event ≠ 1` on last row count as **not promoted** in that bin’s rate (includes exit and still-open unless last row is coded otherwise) |
| **Denominator** | Fixed bin membership for CR construction | Officers in bin after HERO filters |
| **Shape** | Your CR promotion final CIF: **inverted U** on B3 quantiles | Your HERO B3 EW plots: **same qualitative inverted U** on promotion rate, with binning/filters slightly different |

**One sentence for the committee:** The **CR composite** shows **whether** relative standing lines up with **how much** of each bin **eventually** promotes or exits over time; the **HERO bars** show the **same B3 ordering** in a **simpler** cross-domain graphic — **share promoted on the last snapshot** — used for comparison with basketball and tenure.

**What not to say:** Do not call HERO bars “CIF at time T” or call CR final bars “last_event promotion rate.” They can **agree in shape** when the cohort and bin definitions match; they answer **related** but **not identical** questions.

### Suggested sentence pair for Ch.3 Army text

**CR (mechanism / impetus):** “Figure X stratifies officers by relative standing vis-à-vis the senior-rater pool (B3). Cumulative promotion incidence rises through the upper-middle of that scale and falls in the tails; attrition is elevated when relative standing is very low or very high.”

**HERO (display / appendix or Army supplement):** “Figure Y uses the same B3 construct at the last captain snapshot and reports the share of officers with a recorded promotion event on that row; the non-monotone pattern is consistent with the competing-risks summary.”

### Cross-domain lock (unchanged)

Canonical **Army/MBB slide pair** uses **B2**, not B3 (`CANONICAL_HERO_LOCK.md`). **B3 + CR** remain the **Army depth** story — including the inverted U — without forcing MBB or tenure to match that shape.

---

## Part 3 — Thread log

| Date | Note |
|------|------|
| 2026-11-17 | Charles: CR B3 histograms were primary impetus; request English U intuition + CR vs HERO doc. |