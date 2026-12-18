#!/bin/bash
# Chapter 4 pilot. Status never publishes, edits, stages or commits a document.
set -euo pipefail
if (( $# )); then echo "Usage: ./scripts/manuscript_status.sh" >&2; exit 2; fi
exec "$(cd "$(dirname "$0")" && pwd -P)/snapshot_manuscript.sh" --status
