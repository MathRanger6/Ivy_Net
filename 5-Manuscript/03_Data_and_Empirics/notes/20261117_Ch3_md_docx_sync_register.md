# Ch3 section drafts — `.md` vs `.docx` sync register

## Current status — 18 November reconciliation through Microsoft Word

This update supersedes the status and merge instructions recorded below. The earlier material remains as a history of the fork and conversion, not a current instruction to regenerate the working documents.

- All four working Word documents were opened and read in Microsoft Word. Army, basketball, and tenure already contained the latest Markdown text after the earlier refresh; Romania differed only in Markdown emphasis notation.
- Army and Romania needed no content merge. The Army Word draft retains the detailed access, SQL, rating-standardization, career-history, and component-screening account alongside the newer canonical HERO material.
- Basketball and tenure required repairs after the earlier whole-body conversion: native Word evidence footnotes replaced literal Markdown reference tags and appended definitions. All 33 basketball and 20 tenure evidence notes were preserved. Basketball’s six original editable equations/symbols were restored, and each draft’s new beta expression was made editable math at 11 pt.
- Tenure’s previously verified corrections were restored from its pre-refresh Word backup: 2,560,018 source rows precede the collapse to 106,559 annual rows for the same 29,274 people; the first flow row covers all parsed ranks, while 2,331 is the ever-assistant population. The broader recorded-attrition definition was restored in the opening. The newer EW10/Q10 result descriptions remain.
- Basketball’s outcome description now distinguishes the next-to-highest bin’s approximately 4.0% peak from the highest bin’s approximately 2.9%, consistent with the figures already recorded in its evidence note. Its newer EW10 description remains.
- Edits were made through Word using Charles’s existing author profile and Track Changes. Existing November 18 pre-refresh backups were retained. No analysis was rerun and no scientific choices marked open were settled.

**Working-copy rule:** Continue editing the DOCX documents through Word. Do not run the whole-body Markdown conversion on these working files. The Markdown files were not changed in this reconciliation and still need the specific tenure corrections and basketball peak clarification if a later Markdown export/merge is requested. Do not treat those older sentences as newer merely because they are in Markdown.

## Draft-folder housekeeping — 18 November 2026

Backup and recovered files, together with the associated Army patch packet and text fragments, were moved unchanged into the existing `drafts/backups/` folder. Active DOCX and Markdown drafts, the existing PDF, and Word lock files were left in place. SHA-256 hashes were checked before and after each move. Archived filenames:

- `drafts/backups/20261113_Ch3_basketball_section_DRAFT_docx_backup_20261118.docx`
- `drafts/backups/20261113_Ch3_tenure_section_DRAFT_docx_backup_20261118.docx`
- `drafts/backups/20261115_Ch3_army_section_DRAFT_recovered.docx`
- `drafts/backups/ARMY_recovered_WORD_patch_packet.md`
- `drafts/backups/_patch_army_x7_delete.txt`
- `drafts/backups/_patch_army_x7_insert.txt`

The historical references below to these filenames now resolve inside `drafts/backups/`. The canonical Army working document remains `drafts/20261115_Ch3_army_section_DRAFT.docx`.

## Historical sync notes and fork map

**17 November 2026.** Both formats exist for Army, basketball, tenure, and Romania under `5-Manuscript/03_Data_and_Empirics/drafts/`. They are **not** two copies of the same document. Treat them as **forked lineages** until someone merges.

**Rule of thumb (corrects the “docx is stale” shorthand):**

| Source of truth for… | Prefer… |
|----------------------|---------|
| Canonical HERO (B2 · EW10 · slides · repro CLI) | **`.md`** (edited 17 Nov) |
| Charles / FOUNDY narrative prose (access story, SQL workflow, cleaning story, limitations) | **`.docx`** (15 Nov; Army especially) |
| Footnote-heavy FOUNDY builds (basketball, tenure from 13 Nov) | **`.docx`** still matches 13 Nov figure paths; **`.md`** updated for canonical figures |

**Authoring default:** edit **`.md`** in git/Cursor; regenerate **`.docx`** from `.md` only **after** a merge pass, or paste missing docx blocks into `.md` first.

---

## File mtimes (local)

| Section | `.md` modified | `.docx` modified | Sync audit (18 Nov 2026) |
|---------|----------------|------------------|---------------------------|
| Army `20261115_Ch3_army_section_DRAFT` | 2026-11-17 01:38 | 2026-11-17 01:39 | **In sync** (~4.2k words; token overlap ~1.0) |
| Basketball `20261113_Ch3_basketball_section_DRAFT` | 2026-11-17 01:15 | 2026-11-18 (refresh) | **In sync** — body regen from `.md` via `scripts/md_to_army_docx.py`; backup `*_docx_backup_20261118.docx` |
| Tenure `20261113_Ch3_tenure_section_DRAFT` | 2026-11-17 01:32 | 2026-11-18 (refresh) | **In sync** — same |
| Romania `20261113_Ch3_romania_section_DRAFT` | 2026-11-15 16:15 | 2026-11-15 18:40 | **In sync** (~2.15k words; overlap ~1.0) |

**Executive summary** `20261109_Ch3_executive_summary_DRAFT.md` — **`.md` only** (no `.docx` in drafts).

---

## Army — fork map

| Part | `.md` (17 Nov) | `.docx` (15 Nov) | Action |
|------|----------------|------------------|--------|
| **X.1** | Canonical B2/EW10 callout; watershed captain→major | Slightly different OPEN (component, peer measure not finalized) | Merge OPEN text; **keep** md canonical paragraph |
| **X.2 How the data were found** | **Stub:** PDE intro + `[OPEN: Add how the research team identified PDE…]` | **Full:** USMA appointment, PDE application, **Not Research Determination 22-015 (13 Sep 2021)**, PostgreSQL personnel + eval scale | **Port docx → md** (this is what Charles noticed) |
| **X.3 Sources & linking** | One paragraph + OPEN | **~6 pages:** Toad/psycopg2, four eval tables, snapshot vs period clock, srater peer groups | **Port docx → md**; trim OPEN overlap |
| **X.4 Cleaning** | Canonical HERO **spec table** only | Full gap screen, component (501 vs 502→520), CODA OPEN blocks, TK counts | **Merge:** narrative from docx + table from md |
| **X.5 Four concepts** | Short table; B2 canonical vars | Long prose; **historical B3 relative HERO** as main peer story; B2/B1 OPEN | Rewrite docx peer-context subsection using md table + lock |
| **X.6 Cannot give us** | Short + canonical `last_event` note | Long causal/limitations essay | **Port docx**; add one md sentence on matched construction |
| **X.7 Results** | **Slide2**, B2 EW10, n≈16,416, repro command | Multi-step OPEN plan (own perf, B1/B2, **reproduce B3 historical**); **no** canonical slide | Replace docx X.7 body with md X.7 |
| **Flags** | Vantage rerun, no same-shape claim | (embedded in OPENs) | Keep md flags |

**Word count order of magnitude:** docx ~16 pages narrative; md ~105 lines (~2 pages) with heavy tables/flags.

---

## Basketball — fork map

| Part | `.md` | `.docx` | Action |
|------|-------|---------|--------|
| X.2–X.6 | FOUNDY prose + verified footnotes (in md) | Same lineage; more Word footnote clutter | Diff section-by-section if editing narrative |
| **X.7** | **EW10 B2**, `Slide3`, poolq_loo z, last-ps | **`HERO_q16_allt_min20_mg10_9_21_last_ps.png`** Q16 copy | **Docx stale** on headline figure |
| Flags | Canonical flat/mild drift | Still discusses Q16 as canonical | Use md |

---

## Tenure — fork map

| Part | `.md` | `.docx` | Action |
|------|-------|---------|--------|
| X.2–X.6 | PEER/FOUNDY narrative (md has canonical peer sentence in X.5) | 13 Nov FOUNDY body | Align X.5 peer paragraph if docx edited |
| **X.7** | **EW10** + Q10 sensitivity + `Slide4_tenure` | **`HERO_tenure_q16_…`** sixteen bins | **Docx stale** on headline figure |
| Caption | Warns on footer | Same | md + canonical slide |

---

## Romania

Both from 15 Nov; no 17 Nov canonical pass. Reconcile when Romania HERO is locked.

---

## Suggested merge order (Army first)

1. **Paste X.2–X.3** from docx into `20261115_Ch3_army_section_DRAFT.md` (preserve md OPEN tags where still true).
2. **Paste X.4 narrative** above or below the canonical table; dedupe the one-line “520 pipeline” stub.
3. **Replace X.7 in docx** from md when exporting to Word — do not edit docx X.7 in isolation.
4. Run compare again: search docx extract for `Slide2`, `EW10`, `22-015` and md for same.

---

## Thread log

| Date | Entry |
|------|--------|
| 2026-11-17 | Register created after Charles caught X.2 asymmetry (docx full, md stub). |
| 2026-11-18 | Automated phrase/mtime audit: Army + Romania aligned; basketball + tenure docx stale on headline figure (X.7). |
| 2026-11-18 | Charles-approved refresh: basketball + tenure `.docx` regenerated from `.md` (`md_to_army_docx.py`); Nov 15 docx backed up. |