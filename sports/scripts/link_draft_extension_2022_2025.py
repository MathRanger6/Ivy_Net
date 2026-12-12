#!/usr/bin/env python3
"""Link 2022–2025 NBA draft rows to ESPN college athlete_id (side files only).

Does **not** overwrite:
  datasets/mbb/DO_NOT_ERASE/nbaplayersdraft.csv
  datasets/mbb/athlete_id_draft_lookup.csv
  canonical membership, panels, or figures.

  python sports/scripts/link_draft_extension_2022_2025.py --run
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import unicodedata
from datetime import datetime, timezone
from difflib import SequenceMatcher
from pathlib import Path

import numpy as np
import pandas as pd
from unidecode import unidecode

REPO = Path(__file__).resolve().parents[2]
DIM_DRAFT = (
    REPO
    / "datasets/mbb/DO_NOT_ERASE/new_kaggle/NBA_Data_1946-2026/csv/public.dim_draft_history.csv"
)
DIM_PLAYERS = (
    REPO
    / "datasets/mbb/DO_NOT_ERASE/new_kaggle/NBA_Data_1946-2026/csv/public.dim_players.csv"
)
BOX = REPO / "datasets/mbb/mbb_df_player_box.csv"
ALIASES = REPO / "datasets/mbb/DO_NOT_ERASE/college_aliases.csv"
LOOKUP = REPO / "datasets/mbb/athlete_id_draft_lookup.csv"
MEMBERSHIP = (
    REPO
    / "3-Master_Plan/VECTOR_work/new_VECTOR_work/jazz_night/04_canonical_naive"
    / "canonical_player_membership.csv.gz"
)
OUT = REPO / "datasets/mbb/draft_extension_2022_2025"
YEARS = (2022, 2023, 2024, 2025)
PRIMARY_MAX_LAG = 1  # last ESPN season in [draft_year-1, draft_year]
SECONDARY_MAX_LAG = 3
FUZZY_FULL = 0.92
FUZZY_FIRST = 0.85
FUZZY_SCHOOL = 0.88

NICK_TO_ESPN = {
    "pitt": "pittsburgh",
    "uconn": "uconn",
    "connecticut": "uconn",
    "usc": "usc",
    "unc": "north carolina",
    "north carolina": "north carolina",
    "central florida": "ucf",
    "ucf": "ucf",
    "lsu": "lsu",
    "vcu": "vcu",
    "byu": "byu",
    "ohio state": "ohio state",
    "penn state": "penn state",
    "saint josephs": "saint josephs",
    "st josephs": "saint josephs",
    "university of akron": "akron",
    "akron": "akron",
    "furman university": "furman",
    "miami fl": "miami",
    "cal": "california",
    "uc riverside": "uc riverside",
    "university of california riverside": "uc riverside",
    "california riverside": "uc riverside",
    "pittsburgh": "pittsburgh",
    "weber state": "weber st",
    "weber st": "weber st",
    "iowa state": "iowa state",
    "wake forest": "wake forest",
    "washington state": "washington state",
    "florida state": "florida state",
    "michigan state": "michigan state",
    "colorado state": "colorado state",
    "boston college": "boston college",
    "san francisco": "san francisco",
    "santa clara": "santa clara",
    "weber state": "weber state",
    "uc santa barbara": "uc santa barbara",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fold_ascii(s: str) -> str:
    # Cyrillic ё (U+0451) must not go through unidecode (it becomes "io" → Diomin).
    t = str(s).replace("ё", "e").replace("Ё", "E")
    return unidecode(t)

# Verified non-links: BR bio college or same-name ESPN rows that are a different person.
MANUAL_OVERRIDES: dict[tuple[int, int], tuple[str, str]] = {
    (2023, 31): (
        "no_ncaa_in_espn_population",
        "James Nnaji: Arizona on BR bio is not an ESPN college stint; last-name hit is Zeke Nnaji (id 4431690, 2020), different person.",
    ),
    (2024, 23): (
        "no_ncaa_in_espn_population",
        "AJ Johnson (2024 intl/G-League path): ESPN Aj Johnson id 4403631 last season 2020 is a different person.",
    ),
    (2024, 33): (
        "no_ncaa_in_espn_population",
        "Tyler Smith (2024, G League Ignite): overlapping-window ESPN Tyler Smith rows are Reinhardt and Crown, different people.",
    ),
    (2025, 58): (
        "no_ncaa_in_espn_population",
        "Saliou Niang: Iowa State on BR bio; last-name school hit is Georges Niang (id 61212, 2016), different person.",
    ),
}


def normalize_person(name: object) -> str:
    if pd.isna(name) or str(name).strip() == "":
        return ""
    s = fold_ascii(str(name)).lower()
    s = re.sub(r"[^a-z0-9\s]", " ", s)
    s = re.sub(r"\s+(jr|sr|ii|iii|iv|v)\s*$", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def split_first_last(norm: str) -> tuple[str, str]:
    parts = [p for p in norm.split() if p]
    if not parts:
        return "", ""
    if len(parts) == 1:
        return "", parts[0]
    return " ".join(parts[:-1]), parts[-1]


def school_norm(s: object) -> str:
    if pd.isna(s) or str(s).strip() == "":
        return ""
    t = fold_ascii(str(s)).lower().replace("&", "and")
    t = re.sub(r"\([^)]*\)", " ", t)
    t = re.sub(r"[^a-z0-9\s]", " ", t)
    for w in ("university", "univ", "college", "the"):
        t = re.sub(rf"\b{w}\b", " ", t)
    t = re.sub(r"\bof\b", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    t = t.replace(" state", " st")  # ESPN short names use St for State
    return NICK_TO_ESPN.get(t, t)


def ratio(a: str, b: str) -> float:
    if not a or not b:
        return 0.0
    return SequenceMatcher(None, a, b).ratio()


def load_espn_spine() -> tuple[pd.DataFrame, dict[str, set[str]]]:
    rows: dict[int, dict] = {}
    school_index: dict[str, set[str]] = {}
    usecols = [
        "athlete_id",
        "athlete_display_name",
        "season",
        "team_id",
        "team_short_display_name",
        "team_display_name",
        "minutes",
    ]
    for ch in pd.read_csv(BOX, usecols=usecols, chunksize=400_000, low_memory=False):
        ch["athlete_id"] = pd.to_numeric(ch["athlete_id"], errors="coerce")
        ch["season"] = pd.to_numeric(ch["season"], errors="coerce")
        ch["minutes"] = pd.to_numeric(ch["minutes"], errors="coerce").fillna(0)
        ch = ch.dropna(subset=["athlete_id", "season"])
        ch["athlete_id"] = ch["athlete_id"].astype(int)
        ch["season"] = ch["season"].astype(int)
        for r in ch.itertuples(index=False):
            aid = int(r.athlete_id)
            name = str(r.athlete_display_name) if pd.notna(r.athlete_display_name) else ""
            team = (
                str(r.team_short_display_name)
                if pd.notna(r.team_short_display_name)
                else ""
            )
            team_disp = str(r.team_display_name) if pd.notna(r.team_display_name) else ""
            rec = rows.get(aid)
            if rec is None:
                rec = {
                    "athlete_id": aid,
                    "names": set(),
                    "teams": set(),
                    "team_norms": set(),
                    "season_min": r.season,
                    "season_max": r.season,
                    "minutes": 0.0,
                    "last_name": name,
                    "last_team": team,
                }
                rows[aid] = rec
            rec["names"].add(name)
            if team:
                rec["teams"].add(team)
                rec["team_norms"].add(school_norm(team))
                school_index.setdefault(school_norm(team), set()).add(team)
            if team_disp:
                school_index.setdefault(school_norm(team_disp), set()).add(team or team_disp)
            rec["season_min"] = min(rec["season_min"], r.season)
            if r.season >= rec["season_max"]:
                rec["season_max"] = r.season
                rec["last_name"] = name or rec["last_name"]
                rec["last_team"] = team or rec["last_team"]
            rec["minutes"] += float(r.minutes)
    spine_rows = []
    for rec in rows.values():
        names = sorted(n for n in rec["names"] if n and n != "-")
        norms = [normalize_person(n) for n in names]
        last_keys: set[str] = set()
        for nn in norms:
            _, ln = split_first_last(nn)
            if ln:
                last_keys.add(ln)
                parts = nn.split()
                if len(parts) >= 2:
                    last_keys.add(parts[-2] + parts[-1])
        spine_rows.append(
            {
                "athlete_id": rec["athlete_id"],
                "display_name": rec["last_name"],
                "all_display_names": " | ".join(names),
                "name_norm": normalize_person(rec["last_name"]),
                "name_norms": " | ".join(sorted(set(norms))),
                "last_keys": "|".join(sorted(last_keys)),
                "season_min": rec["season_min"],
                "season_max": rec["season_max"],
                "teams": " | ".join(sorted(rec["teams"])),
                "team_norms": "|".join(sorted(x for x in rec["team_norms"] if x)),
                "last_team": rec["last_team"],
                "minutes": rec["minutes"],
            }
        )
    spine = pd.DataFrame(spine_rows)
    return spine, school_index


def map_college_to_norms(
    college: str,
    aliases: pd.DataFrame,
    school_index: dict[str, set[str]],
) -> list[str]:
    if not college:
        return []
    hits: set[str] = set()
    raw = str(college).strip()
    # alias table (draft long name → ESPN short)
    al = aliases[aliases["draft_college"].astype(str).str.strip() == raw]
    for espn in al["espn_team_short_display_name"].astype(str):
        hits.add(school_norm(espn))
    sn = school_norm(raw)
    if sn:
        hits.add(sn)
        if sn in school_index:
            hits.add(sn)
        else:
            best = ""
            best_sc = 0.0
            for k in school_index:
                sc = ratio(sn, k)
                if sc > best_sc:
                    best_sc, best = sc, k
            if best_sc >= FUZZY_SCHOOL:
                hits.add(best)
    return [h for h in hits if h]


def year_band(season_min: int, season_max: int, draft_year: int) -> str:
    """Primary = college seasons overlap [draft_year-1, draft_year] (post-draft box rows OK)."""
    if season_min <= draft_year and season_max >= draft_year - PRIMARY_MAX_LAG:
        return "primary"
    if season_max >= draft_year - SECONDARY_MAX_LAG and season_min <= draft_year + 1:
        return "secondary"
    return "outside"


def score_candidate(pick: dict, cand: pd.Series, school_norms: list[str]) -> dict:
    nn_pick = pick["name_norm"]
    first, last = split_first_last(nn_pick)
    cand_norms = [x for x in str(cand["name_norms"]).split(" | ") if x]
    if cand["name_norm"] and cand["name_norm"] not in cand_norms:
        cand_norms.append(cand["name_norm"])
    best_full = max((ratio(nn_pick, cn) for cn in cand_norms), default=0.0)
    cand_firsts = [split_first_last(cn)[0] for cn in cand_norms]
    first_sc = max((ratio(first, cf) for cf in cand_firsts), default=0.0)
    last_exact = last in set(str(cand["last_keys"]).split("|"))
    cand_schools = set(str(cand["team_norms"]).split("|")) - {""}
    school_hit = bool(school_norms) and bool(set(school_norms) & cand_schools)
    band = year_band(int(cand["season_min"]), int(cand["season_max"]), int(pick["season"]))
    return {
        "athlete_id": int(cand["athlete_id"]),
        "espn_display_name": cand["display_name"],
        "espn_season_min": int(cand["season_min"]),
        "espn_season_max": int(cand["season_max"]),
        "espn_teams": cand["teams"],
        "espn_minutes": float(cand["minutes"]),
        "full_name_score": round(best_full, 4),
        "first_name_score": round(first_sc, 4),
        "last_name_exact": bool(last_exact),
        "school_match": bool(school_hit),
        "year_band": band,
    }


def _unique(cands: list[dict]) -> dict | None:
    ids = {c["athlete_id"] for c in cands}
    if len(ids) == 1:
        return sorted(cands, key=lambda c: -c["espn_minutes"])[0]
    return None


def decide(cands: list[dict], pick: dict) -> tuple[str, str, dict | None]:
    """Return (decision, reason, chosen_or_none). Conservative; school-unique names win."""
    if not cands:
        return "no_espn_candidate", "no last-name block in ESPN box", None

    has_college = bool(str(pick.get("college_for_match") or "").strip())
    primary = [c for c in cands if c["year_band"] == "primary" and c["last_name_exact"]]
    strong_p = [c for c in primary if c["full_name_score"] >= 0.97]
    school_p = [c for c in primary if c["school_match"]]

    # 1) Unique school match in overlapping window (disambiguates Jalen Williams etc.)
    u = _unique([c for c in school_p if c["full_name_score"] >= FUZZY_FULL])
    if u:
        return "accepted", "unique school + name in overlapping college window", u
    u = _unique(school_p)
    if u and u["full_name_score"] >= 0.65:
        return "accepted", "unique last name at mapped school in overlapping window (nickname OK)", u
    if len({c["athlete_id"] for c in school_p}) > 1:
        return "ambiguous", "multiple last-name hits at mapped school in window", None

    # 2) Exact full name, overlapping window, unique among those exact names
    exact_p = [c for c in strong_p if c["full_name_score"] >= 0.99]
    u = _unique(exact_p)
    if u:
        if has_college and not u["school_match"]:
            return "review", "unique exact name in window but school does not match draft college", u
        if not has_college:
            # Common names (Tyler Smith): refuse auto-link without a college string
            same_last = [c for c in primary if c["full_name_score"] >= 0.99]
            if len({c["athlete_id"] for c in same_last}) > 1:
                return "ambiguous", "blank draft college; multiple same-name ESPN rows in window", None
            return "review", "blank draft college; unique ESPN name in window — confirm NCAA stint", u
        return "accepted", "unique exact name in overlapping window", u
    if len({c["athlete_id"] for c in exact_p}) > 1:
        return "ambiguous", "multiple exact-name ESPN rows in overlapping window", None

    # 3) Unique exact name + school in secondary window (e.g. gap year after college)
    sec = [
        c
        for c in cands
        if c["year_band"] == "secondary"
        and c["last_name_exact"]
        and c["full_name_score"] >= 0.99
        and (c["school_match"] or not has_college)
    ]
    u = _unique(sec)
    if u and (u["school_match"] or has_college is False and u["full_name_score"] >= 0.99):
        if u["school_match"]:
            return "accepted", "unique exact name+school; last college season before primary window", u
        return "review_year_window", "unique name but last season outside primary window", u

    schoolish = [c for c in cands if c["school_match"] and c["last_name_exact"]]
    u = _unique(schoolish)
    if u:
        if u["year_band"] == "outside":
            return "review_year_window", "school+last unique but college years far from draft", u
        return "review", "school+last unique; first/full name or year below auto-accept", u

    exact_any = [c for c in cands if c["full_name_score"] >= 0.99]
    if exact_any:
        return "review", "exact name on ESPN spine; timing/school not clean", exact_any[0]
    return "no_espn_candidate", "last-name hits only weak/unrelated", None


def load_picks() -> pd.DataFrame:
    dh = pd.read_csv(DIM_DRAFT)
    pl = pd.read_csv(DIM_PLAYERS, usecols=["player_id", "college", "high_school"]).rename(
        columns={"college": "bio_college"}
    )
    sub = dh[dh["season"].between(YEARS[0], YEARS[-1])].copy()
    sub["pick_overall"] = pd.to_numeric(sub["pick_overall"], errors="coerce")
    sub["season"] = pd.to_numeric(sub["season"], errors="coerce").astype(int)
    sub = sub.sort_values(["season", "pick_overall", "player_id"])
    sub["dup_pick_slot"] = sub.duplicated(["season", "pick_overall"], keep=False)
    sub = sub.merge(pl, on="player_id", how="left")
    college_d = sub["college"].where(
        sub["college"].notna() & (sub["college"].astype(str).str.strip() != ""),
        "",
    )
    bio = sub["bio_college"].where(
        sub["bio_college"].notna() & (sub["bio_college"].astype(str).str.strip() != ""),
        "",
    )
    sub["college_draft"] = college_d.astype(str)
    sub["college_bio"] = bio.astype(str)
    sub["college_for_match"] = np.where(sub["college_draft"] != "", sub["college_draft"], sub["college_bio"])
    sub["vacant_slot"] = sub["player_name"].isna() | (sub["player_name"].astype(str).str.strip() == "")
    sub["name_norm"] = sub["player_name"].map(normalize_person)
    fn, ln = zip(*(split_first_last(x) for x in sub["name_norm"]))
    sub["draft_name_first"] = fn
    sub["draft_name_last"] = ln
    return sub


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", action="store_true")
    args = parser.parse_args()
    if not args.run:
        parser.error("pass --run")

    OUT.mkdir(parents=True, exist_ok=True)
    picks = load_picks()
    aliases = pd.read_csv(ALIASES)
    lookup = pd.read_csv(LOOKUP)
    membership = pd.read_csv(MEMBERSHIP)
    existing_ids = set(
        pd.to_numeric(lookup["athlete_id"], errors="coerce").dropna().astype(int)
    )
    mem_y = membership[["athlete_id", "season", "athlete_display_name", "Y_draft"]].copy()
    mem_y["athlete_id"] = pd.to_numeric(mem_y["athlete_id"], errors="coerce")

    spine, school_index = load_espn_spine()
    by_last: dict[str, list[int]] = {}
    for i, row in spine.iterrows():
        for k in str(row["last_keys"]).split("|"):
            if k:
                by_last.setdefault(k, []).append(int(i))

    audit_rows: list[dict] = []
    for rec in picks.itertuples(index=False):
        base = {
            "season": int(rec.season),
            "pick_overall": rec.pick_overall,
            "round": rec.round,
            "team_abbr": rec.team_abbr,
            "player_name": rec.player_name,
            "player_id": rec.player_id,
            "college_draft": rec.college_draft,
            "college_bio": rec.college_bio,
            "college_for_match": rec.college_for_match,
            "high_school": rec.high_school if pd.notna(rec.high_school) else "",
            "vacant_slot": bool(rec.vacant_slot),
            "dup_pick_slot": bool(rec.dup_pick_slot),
            "name_norm": rec.name_norm,
            "source_url": rec.source_url,
        }
        if rec.vacant_slot:
            base.update(
                decision="vacant_pick",
                decision_reason="no player name on this pick slot",
                athlete_id=np.nan,
            )
            audit_rows.append(base)
            continue
        school_norms = map_college_to_norms(str(rec.college_for_match), aliases, school_index)
        last_keys = set()
        _, last = split_first_last(rec.name_norm)
        if last:
            last_keys.add(last)
        parts = rec.name_norm.split()
        if len(parts) >= 2:
            last_keys.add(parts[-2] + parts[-1])
            last_keys.add(parts[-2])
        idxs: set[int] = set()
        for k in last_keys:
            idxs.update(by_last.get(k, []))
        pick_d = {
            "name_norm": rec.name_norm,
            "season": int(rec.season),
            "college_for_match": rec.college_for_match,
        }
        scored = [
            score_candidate(pick_d, spine.loc[i], school_norms) for i in idxs
        ]
        scored = [c for c in scored if c["last_name_exact"] or c["full_name_score"] >= 0.9]
        scored.sort(key=lambda c: (-c["full_name_score"], -c["espn_minutes"]))
        decision, reason, chosen = decide(scored, pick_d)
        ov = MANUAL_OVERRIDES.get((int(rec.season), int(rec.pick_overall) if pd.notna(rec.pick_overall) else -1))
        if ov:
            decision, reason = ov
            chosen = None
        # NCAA participation anywhere (even if unmatched)
        ncaa_any = any(c["full_name_score"] >= 0.97 for c in scored)
        base.update(
            school_norms="|".join(school_norms),
            n_candidates=len(scored),
            decision=decision,
            decision_reason=reason,
            ncaa_name_on_espn_spine=bool(ncaa_any),
            top_candidates=json.dumps(scored[:5]),
        )
        if chosen:
            base.update(chosen)
        else:
            base["athlete_id"] = np.nan
        audit_rows.append(base)

    audit = pd.DataFrame(audit_rows)
    accepted = audit[audit["decision"] == "accepted"].copy()
    accepted["athlete_id"] = pd.to_numeric(accepted["athlete_id"], errors="coerce")

    # lookup-shaped addendum
    addendum = pd.DataFrame(
        {
            "nbaplayersdraft_player": accepted["player_name"],
            "draft_name_first": accepted["player_name"].map(
                lambda s: split_first_last(normalize_person(s))[0]
            ),
            "draft_name_last": accepted["player_name"].map(
                lambda s: split_first_last(normalize_person(s))[1]
            ),
            "espn_player_box_athlete_display_name": accepted["espn_display_name"],
            "matched_name_first": accepted["espn_display_name"].map(
                lambda s: split_first_last(normalize_person(s))[0]
            ),
            "matched_name_last": accepted["espn_display_name"].map(
                lambda s: split_first_last(normalize_person(s))[1]
            ),
            "athlete_id": accepted["athlete_id"],
            "draft_row_id": (
                accepted["season"].astype(int) * 1000
                + pd.to_numeric(accepted["pick_overall"], errors="coerce").fillna(0).astype(int)
            ),
            "draft_year": accepted["season"].astype(int),
            "overall_pick": accepted["pick_overall"],
            "player": accepted["player_name"],
            "college": accepted["college_for_match"],
            "matched_display_name": accepted["espn_display_name"],
            "match_score": accepted["full_name_score"] * 100,
            "match_last_name_score": np.where(accepted["last_name_exact"], 100.0, np.nan),
            "match_first_name_score": accepted["first_name_score"] * 100,
            "match_full_name_score": accepted["full_name_score"] * 100,
            "match_tier": "extension_2022_2025_auto",
            "br_player_id": accepted["player_id"],
            "source_file": str(DIM_DRAFT.relative_to(REPO)),
            "decision_reason": accepted["decision_reason"],
        }
    )

    frozen = lookup.copy()
    frozen["source_register"] = "nbaplayersdraft_1989_2021_frozen"
    addendum["source_register"] = "dim_draft_history_2022_2025"
    proposed = pd.concat([frozen, addendum], ignore_index=True, sort=False)

    # cohort impact
    mem = mem_y.copy()
    mem["athlete_id"] = mem["athlete_id"].astype(int)
    new_pos = accepted.merge(
        mem,
        on="athlete_id",
        how="inner",
        suffixes=("", "_mem"),
    )
    flipped = new_pos[new_pos["Y_draft"] == 0].copy()
    already_pos = new_pos[new_pos["Y_draft"] == 1].copy()
    linked_not_in_cohort = accepted[
        ~accepted["athlete_id"].isin(set(mem["athlete_id"]))
    ].copy()

    # contradictions: existing lookup id also in 2022-25 accepted (same person drafted twice?)
    collide = accepted[accepted["athlete_id"].isin(existing_ids)].copy()

    # year accounting
    acct = []
    for y in YEARS:
        a = audit[audit["season"] == y]
        named = a[~a["vacant_slot"]]
        n_flip_y = int((flipped["season"] == y).sum()) if len(flipped) else 0
        n_link_out = int((linked_not_in_cohort["season"] == y).sum()) if len(linked_not_in_cohort) else 0
        acct.append(
            {
                "draft_year": y,
                "table_rows": int(len(a)),
                "vacant_slots": int(a["vacant_slot"].sum()),
                "named_selections": int(len(named)),
                "college_listed_on_draft": int((named["college_draft"] != "").sum()),
                "blank_draft_college": int((named["college_draft"] == "").sum()),
                "blank_college_but_bio_college": int(
                    ((named["college_draft"] == "") & (named["college_bio"] != "")).sum()
                ),
                "accepted_espn_links": int((named["decision"] == "accepted").sum()),
                "ambiguous": int((named["decision"] == "ambiguous").sum()),
                "review_queue": int(
                    named["decision"].isin(["review", "review_year_window"]).sum()
                ),
                "no_espn_candidate": int((named["decision"] == "no_espn_candidate").sum()),
                "no_ncaa_in_espn_population": int(
                    (named["decision"] == "no_ncaa_in_espn_population").sum()
                ),
                "accepted_in_canonical_cohort_was_Y0": n_flip_y,
                "accepted_link_not_in_canonical_cohort": n_link_out,
            }
        )
    accounting = pd.DataFrame(acct)

    # write
    picks.to_csv(OUT / "dim_draft_history_2022_2025_extracted.csv", index=False)
    audit.to_csv(OUT / "match_audit_2022_2025.csv", index=False)
    addendum.to_csv(OUT / "athlete_id_draft_lookup_addendum_2022_2025.csv", index=False)
    proposed.to_csv(OUT / "athlete_id_draft_lookup_proposed_through_2025.csv", index=False)
    accounting.to_csv(OUT / "year_accounting_2022_2025.csv", index=False)
    review = audit[
        audit["decision"].isin(
            ["ambiguous", "review", "review_year_window", "no_ncaa_in_espn_population"]
        )
    ]
    review.to_csv(OUT / "manual_review_queue.csv", index=False)
    flipped_cols = [
        c
        for c in [
            "athlete_id",
            "player_name",
            "espn_display_name",
            "athlete_display_name",
            "season_max" if "espn_season_max" in flipped.columns else "espn_season_max",
            "espn_season_max",
            "season",
            "pick_overall",
            "college_for_match",
            "espn_teams",
            "full_name_score",
            "school_match",
            "year_band",
            "decision_reason",
            "Y_draft",
        ]
        if c in flipped.columns
    ]
    flipped_out = flipped.rename(
        columns={
            "season": "draft_year",
            "season_mem": "final_observed_college_season_in_2009_2021_window",
            "athlete_display_name": "canonical_membership_display_name",
        }
    )
    flipped_out.to_csv(OUT / "cohort_2009_2021_new_positives_through_2025.csv", index=False)
    collide.to_csv(OUT / "contradictions_existing_positive_labels.csv", index=False)
    linked_not_in_cohort.to_csv(
        OUT / "accepted_links_outside_canonical_cohort.csv", index=False
    )
    spine.to_csv(OUT / "espn_athlete_spine_cache.csv", index=False)

    n_flip = int(len(flipped))
    provenance = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "reproduce_command": "python sports/scripts/link_draft_extension_2022_2025.py --run",
        "source": {
            "path": str(DIM_DRAFT.relative_to(REPO)),
            "sha256": sha256_file(DIM_DRAFT),
            "snapshot_note": "deocheng NBA_Data_1946-2026 Kaggle dump; csv/_manifest.txt export 2026-08-18",
        },
        "preserved_baseline": {
            "lookup": str(LOOKUP.relative_to(REPO)),
            "lookup_sha256": sha256_file(LOOKUP),
            "lookup_rows": int(len(lookup)),
            "membership": str(MEMBERSHIP.relative_to(REPO)),
            "membership_n": int(len(membership)),
            "membership_Y_through_2021": int(membership["Y_draft"].sum()),
        },
        "outputs_dir": str(OUT.relative_to(REPO)),
        "counts": {
            "named_selections_2022_2025": int((~picks["vacant_slot"]).sum()),
            "vacant_slots": int(picks["vacant_slot"].sum()),
            "accepted": int((audit["decision"] == "accepted").sum()),
            "ambiguous": int((audit["decision"] == "ambiguous").sum()),
            "review": int(audit["decision"].isin(["review", "review_year_window"]).sum()),
            "no_espn_candidate": int((audit["decision"] == "no_espn_candidate").sum()),
            "no_ncaa_in_espn_population": int(
                (audit["decision"] == "no_ncaa_in_espn_population").sum()
            ),
            "canonical_cohort_new_positives": n_flip,
            "canonical_Y_through_2021": int(membership["Y_draft"].sum()),
            "canonical_Y_through_2025_if_addendum_applied": int(
                membership["Y_draft"].sum() + n_flip
            ),
            "accepted_outside_cohort": int(len(linked_not_in_cohort)),
            "existing_lookup_id_collisions": int(len(collide)),
        },
        "labels": {
            "Y_draft_through_2021": "existing frozen lookup (unchanged file)",
            "Y_draft_through_2025": "frozen lookup athlete_ids UNION addendum accepted athlete_ids",
            "zero_through_2025_is_not_lifetime_nonselection": True,
        },
        "year_accounting": accounting.to_dict(orient="records"),
    }
    (OUT / "provenance.json").write_text(json.dumps(provenance, indent=2) + "\n")
    print(json.dumps(provenance["counts"], indent=2))
    print("Wrote", OUT)


if __name__ == "__main__":
    main()
