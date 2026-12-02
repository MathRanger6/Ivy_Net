# Chapter 3 Word editing workflow

Charles’s instruction, 15 November 2026: Edit the Word drafts through Microsoft Word under his existing Word author profile so he can keep documents open while we work.

- The four domain DOCX files in the drafts folder are the working copies after this conversion. Read the live Word document before proposing or applying changes; do not assume the Markdown snapshot is current.
- Use the connected Word session when available, or direct Microsoft Word automation on this Mac. **Never** replace a whole DOCX by regenerating from Markdown or `python-docx` (destroys open-document workflow).
- **FOUNDY bulk pattern (intro lit):** when the file is **closed** (or Charles uses a `_recovered` copy), surgical edits to `word/document.xml` via **lxml**, cloning `BodyText` / `Heading2` paragraphs — see `scripts/patch_army_recovered_docx_xml.py` (17 Nov Army canonical). **Do not** run XML surgery on the copy Word has open; reload after patch.
- Word’s current author profile is Charles Levine (CL). Preserve that profile and use Track Changes for subsequent edits. The initial conversion is clean, with tracking enabled afterward; do not accept existing revisions or remove comments without Charles’s instruction.
- The saved literature-review chapter is the formatting authority: Verdana 10 pt body, double spacing, 6 pt after paragraphs; title and major headings 14 pt bold; subsection headings 11 pt bold, single spaced, 14 pt before and 8 pt after. Use native heading outline levels. Keep 1-inch margins on US Letter and page numbers. The separate domain drafts retain Title and use Heading 2 for the provisional X subsections. Final chapter numbering awaits assembly. Editable mathematical notation uses Cambria Math 11 pt.
- Preserve open placeholders, evidence footnotes, tables, and decision flags. No scientific decisions were resolved by conversion. The X subsection labels remain provisional until chapter assembly.
- Original Markdown files are retained as conversion snapshots. Do not silently maintain two competing working versions; export a fresh Markdown snapshot only when requested.
- Army conversion initially included the approved X.1 and X.2. On 15 November 2026, Charles approved X.3 Sources and how they were linked; it was appended in live Word with Track Changes and both OPEN placeholders retained. The Markdown remains the earlier conversion snapshot.

- Citations will be managed by Charles using Zotero. Preserve Zotero fields whenever present. The converted evidence footnotes are ordinary Word source notes, not linked Zotero citations; retain them until they are deliberately replaced or removed.

## Citation style confirmed 18 November 2026

Use **Chicago Manual of Style 16th edition (author-date)** for now, as requested by Charles. This exact style is installed in Zotero, is its saved last-used export style, and is embedded in the literature-review Word document's Zotero preferences. The Chapter 3 domain drafts do not yet have embedded Zotero style identifiers; their evidence footnotes remain ordinary Word notes. Apply the agreed style through Zotero Document Preferences when initializing linked citations. Do not convert the evidence notes into bibliographic citations automatically.
