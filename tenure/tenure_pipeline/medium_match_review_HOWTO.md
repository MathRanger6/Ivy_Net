# Hand check: medium OpenAlex matches

**Date:** 3 December 2026

The sheet is `medium_match_review.csv` in this same folder. It has **95** people. These are every medium match in the 391 resolved tenure cases. **94** are in the 389-person peer figure. One is not: Shaowei Wang at Mississippi State, already outside that figure because the department had no peer rate.

A medium match means the roster name and the university agreed with one OpenAlex author. The years on that author's affiliation did not overlap the years the name appears on the department pages. This career file stored no works for medium matches, so these 95 have no own career rate. They were found. The year check is what failed.

## What you do

Open the CSV. Fill only two columns.

| Column | What to put |
|---|---|
| `your_call` | `same_person`, `different_person`, or `unsure` |
| `notes` | Anything you want to remember. Leave blank if the call is enough. |

Leave `your_call` blank until you have looked. A blank row is not yet checked. Stop whenever you want. The sheet is the record.

The public author page does not list years next to each institution. Those years are in `affiliations_with_years`, taken from the saved author record. The full record is the file in `openalex_json`, under `tenure/OpenAlexData/`. That folder is not in git.

Compare `affiliations_with_years` with `years_on_department_pages`. Also compare `openalex_name` with `name_on_roster`, and look at `last_known_institution`. `openalex_url` is still there if you want the public page.

- **same_person** — this OpenAlex author is the person on the department page.
- **different_person** — the author is someone else.
- **unsure** — you cannot tell from the page.

`n_search_candidates` is how many OpenAlex authors the search returned. Medium means exactly one of them matched the name and the university. The others, if any, did not.

## What this pass does not do

Do not edit the other columns. Do not fetch works, rebuild the panel, or change a figure while you are checking. A `same_person` mark does not by itself add a career rate.

When you want the checked rows used, say so. The next step would be a works fetch for every row you marked `same_person` in this full list of 95, then a new career rate. That is one rule for the whole queue, not a fix for a few chosen names. Rows you mark `different_person` stay without an own rate.

## Screenshots

Biography and LinkedIn screenshots go in `medium_match_evidence/screenshots/`. The notes from those pages go in `medium_match_evidence/LOG.md`. `pattern_split.csv` in that same folder marks which of the 95 look like a matcher problem and which still need a human timeline. A `same_person` call answers identity only. It does not say the person was employed there in the decision year.
