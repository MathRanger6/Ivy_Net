#!/usr/bin/env python3
"""Surgical Army recovered.docx edits via word/document.xml (FOUNDY / intro pattern)."""

from __future__ import annotations

import copy
import io
import re
import sys
import zipfile
from pathlib import Path
from lxml import etree

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
XML_NS = "http://www.w3.org/XML/1998/namespace"


def para_text(p: etree._Element) -> str:
    return "".join(t.text or "" for t in p.findall(f".//{W}t"))


def find_para(body: etree._Element, startswith: str | None = None, contains: str | None = None) -> int:
    for i, ch in enumerate(body):
        if ch.tag != f"{W}p":
            continue
        t = para_text(ch)
        if startswith and t.startswith(startswith):
            return i
        if contains and contains in t:
            return i
    raise ValueError(f"paragraph not found: {startswith=} {contains=}")


def set_para_plain(p: etree._Element, text: str) -> None:
    pPr = p.find(f"{W}pPr")
    for child in list(p):
        if child is not pPr:
            p.remove(child)
    r = etree.SubElement(p, f"{W}r")
    t = etree.SubElement(r, f"{W}t")
    if text.startswith(" ") or text.endswith(" "):
        t.set(f"{{{XML_NS}}}space", "preserve")
    t.text = text


def clone_para(body_text_para: etree._Element, text: str) -> etree._Element:
    p = etree.Element(f"{W}p")
    pPr = body_text_para.find(f"{W}pPr")
    if pPr is not None:
        p.append(copy.deepcopy(pPr))
    set_para_plain(p, text)  # re-use set on empty p
    return p


def patch(docx: Path) -> None:
    repo = docx.parents[3]
    x7_path = repo / "5-Manuscript/03_Data_and_Empirics/drafts/_patch_army_x7_insert.txt"
    x7_lines = [ln.strip() for ln in x7_path.read_text(encoding="utf-8").splitlines() if ln.strip()]

    with zipfile.ZipFile(docx, "r") as zin:
        names = zin.namelist()
        document_xml = zin.read("word/document.xml")
        other = {n: zin.read(n) for n in names if n != "word/document.xml"}

    root = etree.fromstring(document_xml)
    body = root.find(f"{W}body")
    if body is None:
        raise RuntimeError("no w:body")

  # style template
    body_text_idx = find_para(body, contains="The descriptive comparisons begin")
    body_template = body[body_text_idx]
    heading_idx = find_para(body, startswith="X.7 Descriptive")
    heading_template = body[heading_idx]

    # X.1 peer OPEN
    idx = find_para(
        body,
        contains="[OPEN: Finalize the peer-membership and timing rules, and identify which peer-context measure",
    )
    set_para_plain(
        body[idx],
        "Peer standardization (17 November 2026). For the cross-domain headline figure, peer pressure is B2: "
        "leave-one-out mean of peers' evaluation signal, z-scored, equal-width ten bins, on one row per officer "
        "(last snapshot). B1 (full-pool mean with self) and B3 (own minus LOO) are sensitivity axes only. B4 "
        "(smooth peer transform) is deferred. The March placeholder figure that plots own-minus-peer must not be "
        "cited as the canonical peer-environment display.",
    )
    body.insert(
        idx + 1,
        clone_para(
            body_template,
            "[OPEN: Finalize peer-membership and timing rules for the chapter group definition. Final sample counts "
            "for the canonical display are fixed at the Slide2 export; broader cohort OPENs in X.4 remain.]",
        ),
    )

    # X.5 peer context + OPEN pair
    idx = find_para(body, startswith="Peer context.")
    peer1 = (
        "Peer context. The performance of the surrounding officers can be summarized in several distinct ways. "
        "The full-group mean (B1) includes the focal officer’s own performance. The leave-one-out peer mean (B2) "
        "averages only the other members’ performance, describing the environment surrounding that particular officer. "
        "Subtracting this peer mean from the officer’s own performance produces a third quantity (B3): relative "
        "performance within the group. A standardized version of B3 underlies an older Army display (March placeholder); "
        "its horizontal axis combines own performance with peer performance and must not be cited as the chapter’s "
        "canonical peer-environment measure."
    )
    set_para_plain(body[idx], peer1)
    idx2 = find_para(
        body,
        contains="[OPEN: Select the primary peer-context measure after comparing the full-group mean",
    )
    set_para_plain(
        body[idx2],
        "Canonical Chapter 3 figure: B2 only — pool_loo_snr_fwd, z-scored as z_pool_loo_snr_fwd, equal-width ten "
        "bins, one last-snapshot row per officer. B1 and B3 appear in the Army binning comparison deck "
        "(5-Manuscript/Ship_Shape/b13_Plots_Army/). B4 (smooth peer transform) is not yet computed for Army.",
    )

    # X.4 canonical block before TK
    tk_idx = find_para(body, contains="[TK: Insert the final sample-flow counts")
    canon_paras = [
        "Canonical HERO display (cross-domain pair with basketball)",
        "Row grain: one row per officer, last snapshot (Cell 11 export grain).",
        "Peer axis: B2 — z_pool_loo_snr_fwd (LOO pool mean forward SNR, z-scored).",
        "Pool floor: min_pool = 3. Bin floor: min_group = 3 per displayed bin.",
        "Band: full sample (not Band of Excellence dropout).",
        "Outcome: last_event — promotion (event = 1) on that last snapshot.",
        "Feather of record for z-columns: df_pipeline_10_5_cox_zscored.feather (or Cell 11 with include_z_cols when configured).",
        "Lock: 5-Manuscript/Ship_Shape/CANONICAL_HERO_LOCK.md.",
    ]
    for j, line in enumerate(canon_paras):
        body.insert(tk_idx + j, clone_para(body_template, line))

    # X.6 matched construction after quantify OPEN
    q_idx = find_para(
        body,
        contains="[OPEN: Quantify unresolved outcomes, uncertain exits, and uneven evaluation coverage",
    )
    body.insert(
        q_idx + 1,
        clone_para(
            body_template,
            "The canonical HERO outcome last_event codes promotion on the last observed snapshot, not the same "
            "estimand as basketball’s ever-drafted flag on a final season row. The cross-domain claim is matched "
            "construction on the display contract, not identical advancement definitions (see CANONICAL_HERO_LOCK.md).",
        ),
    )

    # X.7: retitle and replace body
    h_idx = find_para(body, startswith="X.7 Descriptive")
    set_para_plain(body[h_idx], "X.7 The descriptive result")

    # delete old X.7 body until sectPr
    start = h_idx + 1
    while start < len(body):
        ch = body[start]
        if ch.tag == f"{W}sectPr":
            break
        if ch.tag == f"{W}p":
            body.remove(ch)
            continue
        start += 1

    insert_at = h_idx + 1
    for line in x7_lines:
        body.insert(insert_at, clone_para(body_template, line))
        insert_at += 1

    new_xml = etree.tostring(
        root,
        encoding="UTF-8",
        xml_declaration=True,
        standalone=True,
    )
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zout:
        for name, data in other.items():
            zout.writestr(name, data)
        zout.writestr("word/document.xml", new_xml)
    docx.write_bytes(buf.getvalue())


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: patch_army_recovered_docx_xml.py <recovered.docx>", file=sys.stderr)
        return 1
    path = Path(sys.argv[1]).resolve()
    patch(path)
    print(f"Patched (document.xml surgery): {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())