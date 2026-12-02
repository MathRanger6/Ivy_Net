#!/usr/bin/env python3
"""Sync Ch3 section docx body from markdown (preserves existing Word styles in the .docx)."""

from __future__ import annotations

import re
import sys
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn
from docx.table import Table
from docx.text.paragraph import Paragraph


def clear_body(doc: Document) -> None:
    body = doc.element.body
    for child in list(body):
        if child.tag in (qn("w:p"), qn("w:tbl")):
            body.remove(child)


def add_runs_with_bold(paragraph: Paragraph, text: str) -> None:
    parts = re.split(r"(\*\*[^*]+\*\*)", text)
    for part in parts:
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            run = paragraph.add_run(part[2:-2])
            run.bold = True
        else:
            # strip single backticks to plain for Word
            part = part.replace("`", "")
            paragraph.add_run(part)


def add_paragraph(doc: Document, text: str, style: str) -> Paragraph:
    p = doc.add_paragraph(style=style)
    add_runs_with_bold(p, text)
    return p


def parse_table_row(line: str) -> list[str] | None:
    line = line.strip()
    if not line.startswith("|"):
        return None
    cells = [c.strip() for c in line.strip("|").split("|")]
    return cells


def is_separator_row(cells: list[str]) -> bool:
    return all(re.match(r"^:?-+:?$", c.replace(" ", "")) for c in cells)


def md_to_docx(md_path: Path, docx_path: Path) -> None:
    lines = md_path.read_text(encoding="utf-8").splitlines()
    doc = Document(str(docx_path))
    clear_body(doc)

    i = 0
    while i < len(lines):
        line = lines[i]

        if line.strip() == "---":
            i += 1
            continue

        if line.startswith("```"):
            i += 1
            code_lines: list[str] = []
            while i < len(lines) and not lines[i].startswith("```"):
                code_lines.append(lines[i])
                i += 1
            if i < len(lines):
                i += 1
            block = "\n".join(code_lines)
            p = doc.add_paragraph(style="Normal")
            run = p.add_run(block)
            run.font.name = "Menlo"
            continue

        if line.startswith("# ") and not line.startswith("## "):
            add_paragraph(doc, line[2:].strip(), "Title")
            i += 1
            continue

        if line.startswith("## "):
            add_paragraph(doc, line[3:].strip(), "Heading 2")
            i += 1
            continue

        if line.startswith("### "):
            add_paragraph(doc, line[4:].strip(), "Heading 2")
            i += 1
            continue

        if line.startswith("#### "):
            add_paragraph(doc, line[5:].strip(), "Heading 2")
            i += 1
            continue

        if line.strip().startswith("|"):
            rows: list[list[str]] = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = parse_table_row(lines[i])
                if cells is not None and not is_separator_row(cells):
                    rows.append(cells)
                i += 1
            if rows:
                table: Table = doc.add_table(rows=len(rows), cols=len(rows[0]))
                table.style = "Table Grid"
                for ri, row in enumerate(rows):
                    for ci, cell in enumerate(row):
                        table.cell(ri, ci).text = cell.replace("`", "")
            continue

        if re.match(r"^\d+\.\s", line.strip()):
            add_paragraph(doc, line.strip(), "Normal")
            i += 1
            continue

        if not line.strip():
            i += 1
            continue

        add_paragraph(doc, line.strip(), "Normal")
        i += 1

    doc.save(str(docx_path))


def main() -> int:
    import argparse
    import shutil
    from datetime import date

    root = Path(__file__).resolve().parents[1]
    drafts = root / "5-Manuscript/03_Data_and_Empirics/drafts"
    parser = argparse.ArgumentParser(description="Refresh Ch3 .docx body from .md (keeps Word styles).")
    parser.add_argument(
        "stem",
        nargs="?",
        default="20261115_Ch3_army_section_DRAFT",
        help="Draft basename without extension (under drafts/)",
    )
    parser.add_argument("--no-backup", action="store_true", help="Skip backup copy before overwrite")
    args = parser.parse_args()
    md = drafts / f"{args.stem}.md"
    docx = drafts / f"{args.stem}.docx"
    if not md.is_file():
        print(f"Missing {md}", file=sys.stderr)
        return 1
    if not docx.is_file():
        print(f"Missing {docx}", file=sys.stderr)
        return 1
    if not args.no_backup:
        backup = drafts / f"{args.stem}_docx_backup_{date.today().strftime('%Y%m%d')}.docx"
        shutil.copy2(docx, backup)
        print(f"Backup → {backup.name}")
    md_to_docx(md, docx)
    print(f"Updated {docx.name} from {md.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())