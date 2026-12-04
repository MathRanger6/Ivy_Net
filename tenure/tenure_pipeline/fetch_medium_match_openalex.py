"""Download OpenAlex author records for the medium-match hand check.

Same idea as the ICOR notebook ``ASAP_Team_Analysis.ipynb`` ("Part 1: Fetch
AUTHOR jsons"): one JSON file per author, skip a file that is already on disk,
polite ``mailto`` on each request.

Writes ``tenure/OpenAlexData/<OpenAlex id>.json`` and fills three columns on
``medium_match_review.csv`` from those files:

- openalex_json
- last_known_institution
- affiliations_with_years

``your_call`` and ``notes`` are left as they are.
"""

from __future__ import annotations

import csv
import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
TENURE = HERE.parent
REVIEW_CSV = HERE / "medium_match_review.csv"
OUT_DIR = TENURE / "OpenAlexData"

# Same polite address the ICOR fetch uses. Override with OPENALEX_MAILTO.
MAILTO = (os.environ.get("OPENALEX_MAILTO") or "dzk3ja@virginia.edu").strip()
DELAY_S = 0.2
TIMEOUT_S = 30


def author_short_id(openalex_id: str) -> str:
    return (openalex_id or "").rstrip("/").rsplit("/", 1)[-1]


def fetch_author(short_id: str) -> dict:
    url = f"https://api.openalex.org/authors/{short_id}?mailto={MAILTO}"
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": (
                "UVA dissertation tenure hand check "
                f"(mailto:{MAILTO})"
            )
        },
    )
    with urllib.request.urlopen(req, timeout=TIMEOUT_S) as resp:
        return json.loads(resp.read().decode("utf-8"))


def save_author(short_id: str) -> Path:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUT_DIR / f"{short_id}.json"
    if path.exists() and path.stat().st_size > 0:
        return path
    data = fetch_author(short_id)
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    time.sleep(DELAY_S)
    return path


def affiliations_text(record: dict) -> str:
    parts = []
    for aff in record.get("affiliations") or []:
        inst = (aff.get("institution") or {}).get("display_name") or ""
        years = sorted(int(y) for y in (aff.get("years") or []))
        year_txt = ", ".join(str(y) for y in years) if years else "no years"
        if inst:
            parts.append(f"{inst} [{year_txt}]")
    return " | ".join(parts)


def last_known(record: dict) -> str:
    names = []
    for inst in record.get("last_known_institutions") or []:
        name = inst.get("display_name")
        if name:
            names.append(name)
    return "; ".join(names)


def main() -> None:
    with REVIEW_CSV.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
        fieldnames = list(rows[0].keys()) if rows else []

    for col in ("openalex_json", "last_known_institution", "affiliations_with_years"):
        if col not in fieldnames:
            fieldnames.append(col)

    n_downloaded = 0
    n_already = 0
    for i, row in enumerate(rows, 1):
        short_id = author_short_id(row.get("openalex_id", ""))
        if not short_id:
            row["openalex_json"] = ""
            row["last_known_institution"] = ""
            row["affiliations_with_years"] = ""
            continue
        path = OUT_DIR / f"{short_id}.json"
        already = path.exists() and path.stat().st_size > 0
        try:
            path = save_author(short_id)
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            print(f"  {i}/{len(rows)} {short_id} FAILED {exc}")
            row["openalex_json"] = ""
            continue
        if already:
            n_already += 1
        else:
            n_downloaded += 1
        record = json.loads(path.read_text(encoding="utf-8"))
        row["openalex_json"] = f"tenure/OpenAlexData/{short_id}.json"
        row["last_known_institution"] = last_known(record)
        row["affiliations_with_years"] = affiliations_text(record)
        if i % 10 == 0 or i == len(rows):
            print(f"  {i}/{len(rows)} {row.get('name_on_roster', '')}")

    with REVIEW_CSV.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)

    print(f"Downloaded {n_downloaded}. Already on disk {n_already}.")
    print(f"JSON directory: {OUT_DIR}")
    print(f"Worksheet: {REVIEW_CSV}")


if __name__ == "__main__":
    main()
