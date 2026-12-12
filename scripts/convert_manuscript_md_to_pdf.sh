#!/usr/bin/env bash
# Repo-root entry point for manuscript PDFs. Explicit relative input/output paths
# remain relative to your terminal; no arguments prints the current Chapter 4.
set -euo pipefail
SCRIPTS_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_DIR="$(cd "$SCRIPTS_DIR/.." && pwd)"
CONVERTER="$REPO_DIR/5-Manuscript/00_Front_matter_and_formatting/convert_manuscript_md_to_pdf.sh"
if [[ ! -f "$CONVERTER" ]]; then
    printf 'Manuscript converter not found: %s\n' "$CONVERTER" >&2
    printf 'Usage (exploration memo with plots): ./scripts/convert_single_md_to_pdf.sh path/to/doc.md [out.pdf] pdf_styles_figures.css\n' >&2
    exit 1
fi
exec bash "$CONVERTER" "$@"
