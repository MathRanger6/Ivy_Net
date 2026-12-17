#!/usr/bin/env python3
"""Raise 10 pt Cambria Math formulas in a Word .docx to 11 pt.

From the repository root:
    python3 scripts/fix_math_size.py                 # preview Chapter 4
    python3 scripts/fix_math_size.py --apply         # close Word file first
    python3 scripts/fix_math_size.py "other.docx" --apply

An apply run backs up the original before replacing it. Existing Word revisions
are preserved. The formatting pass does not add new Track Changes entries.
"""
import argparse
from collections import Counter
from copy import deepcopy
from datetime import datetime
from io import BytesIO
import os
from pathlib import Path
import stat
import sys
from tempfile import NamedTemporaryFile
from zipfile import ZipFile, BadZipFile

try:
    from lxml import etree as ET
except ImportError:
    sys.exit("This script uses lxml. Try the sports_net Python environment.")

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = ROOT / "5-Manuscript/04_Model/drafts/Ch4_Model_Shared_Working_Draft.docx"
NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
      "m": "http://schemas.openxmlformats.org/officeDocument/2006/math"}
W, M = ("{" + NS[k] + "}" for k in ("w", "m"))
VAL = W + "val"
ACTIVE = ("[not(ancestor::w:del or ancestor::w:moveFrom or ancestor::w:rPrChange "
          "or ancestor::w:pPrChange or ancestor::w:tr[w:trPr/w:del])]")
# Word stores point sizes in half-points.
BEFORE, AFTER = "20", "22"
LATER = {W + n for n in ("highlight u effect bdr shd fitText vertAlign rtl cs em lang "
                           "eastAsianLayout specVanish oMath rPrChange").split()}


def val(parent, path):
    item = parent.find(path, NS) if parent is not None else None
    return item.get(VAL) if item is not None else None


def edit(doc, styles, math_font):
    by_id = {s.get(W + "styleId"): s for s in styles.findall("w:style", NS)}
    default = next((k for k, s in by_id.items() if s.get(W + "type") == "paragraph"
                    and s.get(W + "default") in ("1", "true", "on")), "Normal")
    base = val(styles, "w:docDefaults/w:rPrDefault/w:rPr/w:sz")

    def inherited(rpr, para):
        for sid in (val(rpr, "w:rStyle"), val(para, "w:pPr/w:pStyle") or default):
            seen = set()
            while sid in by_id and sid not in seen:
                seen.add(sid)
                style = by_id[sid]
                size = val(style, "w:rPr/w:sz")
                if size:
                    return size
                sid = val(style, "w:basedOn")
        return base

    counts, locations = Counter(), Counter()
    for formula in doc.xpath("//m:oMath" + ACTIVE, namespaces=NS):
        para = next(formula.iterancestors(W + "p"), None)
        changed = False
        sizes = set()
        for run in formula.xpath(".//m:r" + ACTIVE + " | .//m:ctrlPr" + ACTIVE, namespaces=NS):
            # Only the current properties of a math run or math object control.
            rpr = run.find(W + "rPr")
            fonts = rpr.find(W + "rFonts") if rpr is not None else None
            font = ((fonts.get(W + "ascii") or fonts.get(W + "hAnsi")) if fonts is not None else None)
            if (font or math_font).casefold() != "cambria math":
                sizes.add("other font")
                continue
            size = val(rpr, "w:sz") or inherited(rpr, para)
            sizes.add(size)
            if size != BEFORE:
                continue
            if rpr is None:
                rpr = ET.Element(W + "rPr")
                run.insert(1 if run.find(M + "rPr") is not None else 0, rpr)
            sz = rpr.find(W + "sz")
            if sz is None:
                sz = ET.Element(W + "sz")
                following = next((c for c in rpr if c.tag in LATER or c.tag == W + "szCs"), None)
                if following is None:
                    rpr.append(sz)
                else:
                    following.addprevious(sz)
            sz.set(VAL, AFTER)
            cs = rpr.find(W + "szCs")
            if cs is not None and cs.get(VAL) == BEFORE:
                cs.set(VAL, AFTER)
            changed = True
        if changed:
            counts["resize"] += 1
            locations[para] += 1
        else:
            counts["already" if sizes == {AFTER} else "other"] += 1
    return counts, locations


def parse(raw):
    return ET.fromstring(raw, parser=ET.XMLParser(resolve_entities=False, no_network=True))


def read_xml(archive, part):
    return parse(archive.read(part)) if part in archive.namelist() else ET.Element("empty")


def prepare(original):
    with ZipFile(BytesIO(original)) as src:
        if any(k.lower().startswith("_xmlsignatures/") for k in src.namelist()):
            raise ValueError("This file is digitally signed. Use an unsigned working copy.")
        if "word/document.xml" not in src.namelist():
            raise ValueError("No Word document found.")
        styles = read_xml(src, "word/styles.xml")
        mf = read_xml(src, "word/settings.xml").find(".//m:mathFont", NS)
        font = mf.get(M + "val", "Cambria Math") if mf is not None else "Cambria Math"
        changes = {}
        total = Counter()
        for part in src.namelist():
            if not (part in ("word/document.xml", "word/footnotes.xml", "word/endnotes.xml")
                    or part.startswith(("word/header", "word/footer")) and part.endswith(".xml")):
                continue
            doc = parse(src.read(part))
            counts, locations = edit(doc, styles, font)
            total.update(counts)
            if not counts["resize"]:
                continue
            for p, n in locations.items():
                text = "".join(p.xpath(".//w:t[not(ancestor::w:del or ancestor::w:moveFrom)]/text()",
                                       namespaces=NS)) if p is not None else ""
                print(f"  {n:3}  {part}  {' '.join(text.split())[:78] or '[display equation]'}")
            blob = ET.tostring(doc, encoding="UTF-8", xml_declaration=True, standalone=True)
            if edit(parse(blob), styles, font)[0]["resize"]:
                raise ValueError(f"Recheck failed for {part}")
            changes[part] = blob
        print(f"{sum(total.values())} Word formulas. {total['resize']} to resize from 10 to 11 pt, "
              f"{total['already']} already at 11 pt, {total['other']} other or unresolved.")
        return changes


def check_closed(path, original):
    # Mac Word often replaces the first two filename characters with ~$.
    for n in (0, 1, 2):
        if path.with_name("~$" + path.name[n:]).exists():
            raise ValueError("Word has a lock file here. Save and close the document, then rerun.")
    if path.read_bytes() != original:
        raise ValueError("The document changed while being checked. Rerun on the latest save.")


def apply(path, original, changes):
    check_closed(path, original)
    folder = path.parent
    backups = (folder.parent if folder.name.lower() == "drafts" else folder) / "backups"
    backups.mkdir(exist_ok=True)
    backup = backups / (datetime.now().strftime("%Y%m%d_%H%M%S_%f_") + path.stem + "_before_math11.docx")
    with backup.open("xb") as f:
        f.write(original)
    if backup.read_bytes() != original:
        raise ValueError("Backup verification failed.")
    print("Verified backup", backup)
    with NamedTemporaryFile(dir=folder, prefix=".math11-", suffix=".tmp", delete=False) as f:
        stage = Path(f.name)
    try:
        with ZipFile(BytesIO(original)) as src, ZipFile(stage, "w") as out:
            out.comment = src.comment
            for entry in src.infolist():
                name = entry.filename
                out.writestr(deepcopy(entry), changes[name] if name in changes else src.read(name))
        with ZipFile(BytesIO(original)) as src, ZipFile(stage) as out:
            if out.namelist() != src.namelist() or out.testzip() is not None:
                raise ValueError("Word package verification failed.")
            for name in src.namelist():
                expected = changes[name] if name in changes else src.read(name)
                if out.read(name) != expected:
                    raise ValueError(f"Verification failed for {name}")
        stage.chmod(stat.S_IMODE(path.stat().st_mode))
        check_closed(path, original)
        os.replace(stage, path)
    finally:
        stage.unlink(missing_ok=True)
    print("Updated", path)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("document", nargs="?", type=Path, default=DEFAULT)
    parser.add_argument("--apply", action="store_true", help="Back up and update the closed document")
    args = parser.parse_args()
    path = args.document.expanduser().resolve()
    if path.suffix.lower() != ".docx" or path.name.startswith("~$"):
        raise ValueError("Please select a Word .docx file.")
    original = path.read_bytes()
    print("Checking", path.name)
    changes = prepare(original)
    if not changes:
        print("No changes needed.")
    elif args.apply:
        apply(path, original, changes)
    else:
        print("Preview only. Save and close the document, then run again with --apply.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, BadZipFile, ET.XMLSyntaxError) as exc:
        sys.exit(f"Stopped before replacing the document. {exc}")
