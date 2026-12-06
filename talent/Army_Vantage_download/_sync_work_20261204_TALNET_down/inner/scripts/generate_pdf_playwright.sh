#!/bin/bash
# Script to generate PDF from markdown or Jupyter notebooks using pandoc and Playwright
# Playwright uses a real browser engine and has much better page break support than WeasyPrint
# Usage: ./generate_pdf_playwright.sh [input.md|input.ipynb] [output.pdf] [styles.css] [--keep-html]
#
# Host troubleshooting (Linux/HPC): If Chromium exits with SIGTRAP / TargetClosedError:
#   export IVY_NET_CHROMIUM_PATH=/path/to/google-chrome   # or chromium-browser
# This script auto-tries Playwright's FULL chromium
# (~/.cache/ms-playwright/chromium-*/chrome-linux64/chrome or …/chrome-linux/chrome)
# before chrome-headless-shell (often SIGTRAP on EL8-class login nodes).
#   export IVY_NET_PLAYWRIGHT_SINGLE_PROCESS=1   # append --single-process early (all variants)
#   export IVY_NET_PLAYWRIGHT_USE_NO_ZYGOTE=1   # optional; default OFF (can SIGTRAP headless-shell)
#   export IVY_NET_PLAYWRIGHT_BUNDLED_SINGLE_PROCESS=1   # rarely: --single-process on bundled chromium only
#   export IVY_NET_PLAYWRIGHT_SINGLE_PROCESS_BEFORE_BUNDLED=0   # skip auto single-process on full Chromium (default: on)
#   export IVY_NET_PLAYWRIGHT_CHROMIUM_EXTRA_ARGS="--foo --bar"
#   export IVY_NET_PLAYWRIGHT_AUTO_INSTALL=1     # after a failed run, run: same-python -m playwright install chromium
#
# Note: Playwright may print a one-line `playwright` CLI "Usage" banner during driver startup on some installs; harmless.
#
# Rivanna / module-loaded Miniforge: after conda activate, plain `python` may still be
# /apps/software/.../miniforge/.../python → "No module named playwright". Use the env binary:
#   ~/.conda/envs/tenure_net/bin/python -m playwright install chromium
# Quick check:  which python  — should show .../envs/tenure_net/bin/python
#
# During install you may see (repeated): "BEWARE: your OS is not officially supported …
# downloading fallback build for ubuntu24.04-x64" — normal on RHEL 8 / Rocky / Rivanna login nodes.
# On many Rivanna nodes that cache binary still hits SIGTRAP ("Trace/breakpoint trap"); use a Mac for
# this script, set IVY_NET_CHROMIUM_PATH to a host Chrome if you have one, or use generate_pdf_pandoc.sh .
#
set -euo pipefail

# Run relative to workspace root (so default CSS paths and inputs resolve when invoked from PATH)
_SCRIPTS_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
_WORKSPACE_ROOT="$(cd "$_SCRIPTS_DIR/.." && pwd)"
cd "$_WORKSPACE_ROOT" || exit 1

# Argument parsing
KEEP_HTML=false
POSITIONAL=()
while [[ $# -gt 0 ]]; do
    case "$1" in
        --keep-html)
            KEEP_HTML=true
            shift
            ;;
        -h|--help)
            echo "Usage: ./generate_pdf_playwright.sh [input.md|input.ipynb] [output.pdf] [styles.css] [--keep-html]"
            exit 0
            ;;
        *)
            POSITIONAL+=("$1")
            shift
            ;;
    esac
done

# Set default values
INPUT_FILE="${POSITIONAL[0]:-CUMULATIVE_OER_METRICS_OVERVIEW.md}"

# Determine file type and set output PDF name and default CSS
if [[ "$INPUT_FILE" == *.ipynb ]]; then
    # Jupyter notebook input
    PDF_FILE="${POSITIONAL[1]:-${INPUT_FILE%.ipynb}.pdf}"
    TEMP_MD_FILE="${INPUT_FILE%.ipynb}_temp.md"
    MD_FILE="$TEMP_MD_FILE"
    IS_NOTEBOOK=true
    DEFAULT_CSS="pdf_styles_notebook.css"
elif [[ "$INPUT_FILE" == *.md ]]; then
    # Markdown input
    PDF_FILE="${POSITIONAL[1]:-${INPUT_FILE%.md}.pdf}"
    MD_FILE="$INPUT_FILE"
    IS_NOTEBOOK=false
    # DEFAULT_CSS="pdf_styles.css"   # previous default (wider margins)
    DEFAULT_CSS="pdf_styles_narrow.css"
else
    echo "Error: Input file must be .md or .ipynb"
    exit 1
fi

# Set CSS file (use provided CSS or default based on file type)
CSS_FILE="${POSITIONAL[2]:-$DEFAULT_CSS}"

# Resolve relative CSS paths against workspace root (repo root after cd above).
if [ -n "$CSS_FILE" ] && [[ "$CSS_FILE" != /* ]]; then
    if [ -f "$_WORKSPACE_ROOT/$CSS_FILE" ]; then
        CSS_FILE="$_WORKSPACE_ROOT/$CSS_FILE"
    elif [ -f "$CSS_FILE" ]; then
        CSS_FILE="$(cd "$(dirname "$CSS_FILE")" && pwd)/$(basename "$CSS_FILE")"
    fi
fi

# Check if input file exists
if [ ! -f "$INPUT_FILE" ]; then
    echo "Error: Input file not found: $INPUT_FILE"
    exit 1
fi

# Check if CSS file exists
if [ ! -f "$CSS_FILE" ]; then
    echo "Warning: CSS file not found: $CSS_FILE (using default styling)"
    CSS_FILE=""
fi

# Activate conda environment and run conversion (HPC Miniforge + Mac Anaconda)
# Override env name:   IVY_NET_PDF_ENV=sports_net ./generate_pdf_playwright.sh ...
# Default: sports_net if present, else tenure_net, else talent_net (legacy Mac).
init_conda_shell() {
    if [[ -f /opt/anaconda3/etc/profile.d/conda.sh ]]; then
        # shellcheck source=/dev/null
        source /opt/anaconda3/etc/profile.d/conda.sh
        return 0
    fi
    for _conda_sh in "${HOME}/miniforge3/etc/profile.d/conda.sh" \
                     "${HOME}/.conda/etc/profile.d/conda.sh"; do
        if [[ -f "$_conda_sh" ]]; then
            # shellcheck source=/dev/null
            source "$_conda_sh"
            return 0
        fi
    done
    if command -v conda >/dev/null 2>&1; then
        eval "$(conda shell.bash hook)"
        return 0
    fi
    return 1
}

if [[ "${IVY_NET_PDF_FORCE_ACTIVATE:-}" != "1" && -n "${CONDA_PREFIX:-}" && -x "${CONDA_PREFIX}/bin/python" ]]; then
    case "${CONDA_DEFAULT_ENV:-}" in
        sports_net|tenure_net|talent_net|default)
            echo "Using already-activated conda: ${CONDA_PREFIX}"
            CONDA_PYTHON="${CONDA_PREFIX}/bin/python"
            ;;
        *)
            _need_activate=1
            ;;
    esac
fi
if [[ "${_need_activate:-0}" == "1" ]] || [[ -z "${CONDA_PYTHON:-}" ]]; then
    if ! init_conda_shell; then
        echo "❌ Error: conda not found. On Rivanna: module load miniforge && re-run."
        exit 1
    fi
    if [[ -n "${IVY_NET_PDF_ENV:-}" ]]; then
        conda activate "${IVY_NET_PDF_ENV}"
    elif conda env list | awk '{print $1}' | grep -qx 'sports_net'; then
        conda activate sports_net
    elif conda env list | awk '{print $1}' | grep -qx 'default'; then
        conda activate default
    elif conda env list | awk '{print $1}' | grep -qx 'tenure_net'; then
        conda activate tenure_net
    elif conda env list | awk '{print $1}' | grep -qx 'talent_net'; then
        conda activate talent_net
    else
        echo "❌ Error: No sports_net, tenure_net, talent_net, or default env. Create one or set IVY_NET_PDF_ENV."
        exit 1
    fi
    CONDA_PYTHON="${CONDA_PREFIX}/bin/python"
fi

# Step 0: Convert Jupyter notebook to markdown if needed
if [ "$IS_NOTEBOOK" = true ]; then
    echo "Converting Jupyter notebook to markdown..."
    pandoc "$INPUT_FILE" -o "$MD_FILE" --wrap=none
    if [ $? -ne 0 ]; then
        echo "Error: pandoc conversion from notebook failed"
        exit 1
    fi
    echo "✅ Notebook converted to markdown: $MD_FILE"
fi

# Step 1: Convert markdown to HTML using pandoc
echo "Converting markdown to HTML..."
HTML_FILE="${MD_FILE%.md}.html"

# Important:
# - tex_math_single_backslash lets pandoc parse TeX math
# - tex_math_dollars allows $...$ and $$...$$
# - yaml_metadata_block OFF: standalone --- lines must stay *horizontal rules* (user preference).
#   With yaml_metadata_block on, Pandoc can treat --- as YAML boundaries and error on long docs.
# - --katex: LaTeX-quality math in HTML/PDF (better than --mathml in Chromium)
#   Requires network on first load (CDN) unless you vendor KaTeX.
PANDOC_FORMAT="markdown+tex_math_single_backslash+tex_math_dollars-yaml_metadata_block"

if [ -n "$CSS_FILE" ]; then
    pandoc "$MD_FILE" \
        -f "$PANDOC_FORMAT" \
        -o "$HTML_FILE" \
        --standalone \
        --css "$CSS_FILE" \
        --syntax-highlighting=pygments \
        --katex
else
    pandoc "$MD_FILE" \
        -f "$PANDOC_FORMAT" \
        -o "$HTML_FILE" \
        --standalone \
        --syntax-highlighting=pygments \
        --katex
fi

if [ $? -ne 0 ]; then
    echo "Error: pandoc conversion failed"
    exit 1
fi

# Step 2: Post-process HTML to add page-break styles to sections with H1
echo "Post-processing HTML to fix page breaks..."
"$CONDA_PYTHON" << PYTHON_EOF
import re
from pathlib import Path

html_file = "$HTML_FILE"
css_file = "$CSS_FILE"

with open(html_file, 'r', encoding='utf-8') as f:
    html = f.read()

# Pandoc emits <link href="basename.css">; Playwright loads HTML from a subfolder via
# file:// so the stylesheet 404s unless we inline it (Jul 2026 re_entry PDF bug).
if css_file:
    css_path = Path(css_file)
    if css_path.is_file():
        css_text = css_path.read_text(encoding='utf-8').replace('</style>', r'<\\/style>')
        inline = f'<style>\\n/* inlined from {css_path.name} */\\n{css_text}\\n</style>'
        html, replaced = re.subn(
            r'<link\\s+rel="stylesheet"\\s+href="[^"]+"\\s*/?>',
            inline,
            html,
            count=1,
        )
        if not replaced and '</head>' in html:
            html = html.replace('</head>', inline + '\\n</head>', 1)

# Find all sections with H1 as first child and add inline style for page break
pattern = r'(<section[^>]*class="cell markdown"[^>]*>)\s*<h1>'
replacement = r'\1\n    <h1 style="page-break-before: always !important; break-before: page !important;">'
html = re.sub(pattern, replacement, html, flags=re.IGNORECASE)

# Also add style to the section itself if it starts with H1
pattern2 = r'(<section[^>]*class="cell markdown"[^>]*)(>)\s*<h1'
def add_section_break(match):
    section_tag = match.group(1)
    closing = match.group(2)
    if 'style=' in section_tag:
        section_tag = re.sub(
            r'style="([^"]*)"',
            r'style="\1; page-break-before: always !important; break-before: page !important; page-break-after: avoid !important; break-after: avoid !important;"',
            section_tag
        )
    else:
        section_tag += ' style="page-break-before: always !important; break-before: page !important; page-break-after: avoid !important; break-after: avoid !important;"'
    return section_tag + closing + '\n    <h1'

html = re.sub(pattern2, add_section_break, html, flags=re.IGNORECASE)

# Ensure code cells following markdown sections don't break
pattern3 = r'(</section>)\s*(<div[^>]*class="cell code"[^>]*>)'
replacement3 = r'\1\n\2 style="page-break-before: avoid !important; break-before: avoid !important;"'
html = re.sub(pattern3, replacement3, html, flags=re.IGNORECASE)

with open(html_file, 'w', encoding='utf-8') as f:
    f.write(html)

print("✅ HTML post-processed for page breaks")
PYTHON_EOF

# Step 2b: Ensure Playwright Chromium exists (Mac migration / fresh conda env).
# Old Mac had ~/Library/Caches/ms-playwright/chromium-*; that cache does not move with git/Dropbox.
_ensure_playwright_chromium() {
    if "$CONDA_PYTHON" << 'PY'
import sys
from pathlib import Path

def _has_full_chromium() -> bool:
    roots = []
    bp = __import__("os").environ.get("PLAYWRIGHT_BROWSERS_PATH")
    if bp:
        roots.append(Path(bp))
    roots.extend(
        [
            Path.home() / "Library" / "Caches" / "ms-playwright",
            Path.home() / ".cache" / "ms-playwright",
        ]
    )
    names = (
        "chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing",
        "chrome-mac/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing",
        "chrome-linux64/chrome",
        "chrome-linux/chrome",
    )
    for root in roots:
        if not root.is_dir():
            continue
        for sub in root.glob("chromium-[0-9]*"):
            if not sub.is_dir():
                continue
            for rel in names:
                exe = sub / rel
                if exe.is_file():
                    return True
    return False

sys.exit(0 if _has_full_chromium() else 1)
PY
    then
        return 0
    fi
    echo "▶ Playwright Chromium not found — one-time install (post-migration or new Mac)..."
    echo "   Python: $CONDA_PYTHON"
    if ! "$CONDA_PYTHON" -m playwright install chromium; then
        echo "❌ playwright install chromium failed. Try: conda activate sports_net"
        exit 1
    fi
    echo "✅ Playwright Chromium installed under ~/Library/Caches/ms-playwright/"
}

_ensure_playwright_chromium

# Step 3: Convert HTML to PDF using Playwright (much better page break support)
echo "Converting HTML to PDF using Playwright..."
_PW_LOG_DIR="$(mktemp -d "${TMPDIR:-/tmp}/ivy_net_playwright.XXXXXX")"
_PW_LOG="${_PW_LOG_DIR}/playwright.log"
if "$CONDA_PYTHON" > "$_PW_LOG" 2>&1 << PYTHON_EOF
import os
import shutil
import sys
import tempfile
from contextlib import contextmanager
from pathlib import Path

html_file = "$HTML_FILE"
pdf_file = "$PDF_FILE"


def _playwright_browser_roots():
    bp = os.environ.get("PLAYWRIGHT_BROWSERS_PATH")
    roots = []
    if bp:
        roots.append(Path(bp))
    # macOS default Playwright cache.
    roots.append(Path.home() / "Library" / "Caches" / "ms-playwright")
    # Linux/HPC default Playwright cache.
    roots.append(Path.home() / ".cache" / "ms-playwright")
    return roots


def _find_playwright_full_chromium_exes():
    """Full Chromium/Chrome-for-Testing, NOT chrome-headless-shell — avoids SIGTRAP on many HPC hosts."""
    seen = set()
    out = []

    def _headless_shell_revisions(r: Path):
        revs = set()
        for p in r.glob("chromium_headless_shell-*"):
            if p.is_dir():
                suffix = p.name.split("-")[-1]
                if suffix.isdigit():
                    revs.add(suffix)
        return revs

    def _sort_chromium_dirs(r: Path, subs: list):
        """Prefer chromium-REV when chromium_headless_shell-REV exists (matches Playwright's driver revision)."""
        preferred = _headless_shell_revisions(r)

        def keyfn(p: Path):
            rev = p.name.rsplit("-", 1)[-1]
            try:
                n = int(rev)
            except ValueError:
                n = 0
            if rev in preferred:
                return (0, n)
            return (1, -n)

        return sorted(subs, key=keyfn)

    for root in _playwright_browser_roots():
        if not root.is_dir():
            continue
        raw_subs = [p for p in root.glob("chromium-[0-9]*") if p.is_dir()]
        subs = _sort_chromium_dirs(root, raw_subs)
        for sub in subs:
            candidates = [
                sub / "chrome-linux64" / "chrome",
                sub / "chrome-linux" / "chrome",
                sub
                / "chrome-mac-arm64"
                / "Google Chrome for Testing.app"
                / "Contents"
                / "MacOS"
                / "Google Chrome for Testing",
                sub
                / "chrome-mac"
                / "Google Chrome for Testing.app"
                / "Contents"
                / "MacOS"
                / "Google Chrome for Testing",
            ]
            for exe in candidates:
                if exe.is_file() and os.access(exe, os.X_OK):
                    s = str(exe)
                    if s not in seen:
                        seen.add(s)
                        out.append(s)
        recursive_patterns = [
            "**/chrome-linux64/chrome",
            "**/chrome-linux/chrome",
            "**/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing",
        ]
        for pattern in recursive_patterns:
            for exe in sorted(root.glob(pattern), reverse=True):
                if not exe.is_file() or not os.access(exe, os.X_OK):
                    continue
                # Skip anything under headless-shell trees (different binary layout).
                parts = exe.parts
                if any("headless" in x.lower() or "shell" in x.lower() for x in parts):
                    continue
                s = str(exe)
                if s not in seen:
                    seen.add(s)
                    out.append(s)
    return out


def _has_only_headless_shell():
    roots = _playwright_browser_roots()
    for root in roots:
        if root.is_dir() and list(root.glob("chromium_headless_shell-*")):
            return True
    return False


def _launch_chromium(p):
    extra_env = os.environ.get("IVY_NET_PLAYWRIGHT_CHROMIUM_EXTRA_ARGS", "")
    extra_args = [x for x in extra_env.split() if x.strip()]
    # Extra flags for explicit Chrome/Chromium paths only — NOT for Playwright's bundled headless-shell
    # (mixing --no-zygote / --single-process with headless-shell often yields SIGTRAP on RHEL-class hosts).
    base_args = [
        "--disable-gpu",
        "--disable-software-rasterizer",
        "--disable-accelerated-video-decode",
        "--disable-accelerated-video-encode",
        "--disable-background-networking",
        "--disable-dev-shm-usage",
    ]
    if os.environ.get("IVY_NET_PLAYWRIGHT_USE_NO_ZYGOTE", "").strip() in (
        "1",
        "true",
        "yes",
    ):
        base_args.append("--no-zygote")
    launch_args = base_args + extra_args
    single_proc = os.environ.get("IVY_NET_PLAYWRIGHT_SINGLE_PROCESS", "").strip() == "1"

    user_exe = (
        os.environ.get("IVY_NET_CHROMIUM_PATH")
        or os.environ.get("PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH")
        or ""
    ).strip()

    def opts_variants(path_kw):
        """Launch kwargs for an explicit executable_path or channel — full HPC arg list."""
        shells = [{**path_kw, "headless": True, "chromium_sandbox": False}]

        variants = []
        for base in shells:
            variants.extend(
                [
                    {
                        **base,
                        "args": launch_args,
                        "ignore_default_args": ["--enable-unsafe-swiftshader"],
                    },
                    {**base, "args": launch_args},
                ]
            )
            if single_proc:
                sp = launch_args + ["--single-process"]
                variants.extend(
                    [
                        {
                            **base,
                            "args": sp,
                            "ignore_default_args": ["--enable-unsafe-swiftshader"],
                        },
                        {**base, "args": sp},
                    ]
                )
        return variants

    def bundled_launch_attempts():
        """
        Last resort: Playwright-managed chromium (often chrome-headless-shell).
        Do not inject launch_args — our HPC flags break headless-shell on some kernels.
        """
        out = [
            {"headless": True, "chromium_sandbox": False},
            {
                "headless": True,
                "chromium_sandbox": False,
                "ignore_default_args": ["--enable-unsafe-swiftshader"],
            },
        ]
        if os.environ.get("IVY_NET_PLAYWRIGHT_BUNDLED_SINGLE_PROCESS", "").strip() in (
            "1",
            "true",
            "yes",
        ):
            out.extend(
                [
                    {
                        "headless": True,
                        "chromium_sandbox": False,
                        "args": ["--single-process"],
                    },
                    {
                        "headless": True,
                        "chromium_sandbox": False,
                        "args": ["--single-process"],
                        "ignore_default_args": ["--enable-unsafe-swiftshader"],
                    },
                ]
            )
        return out

    attempts = []

    if user_exe:
        attempts.extend(opts_variants({"executable_path": user_exe}))

    # macOS: Google Chrome is not on PATH; use standard .app locations (no env var needed).
    if sys.platform == "darwin":
        for mac_exe in (
            Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"),
            Path(
                "/Applications/Google Chrome Canary.app/Contents/MacOS/Google Chrome Canary"
            ),
        ):
            if mac_exe.is_file() and os.access(mac_exe, os.X_OK):
                attempts.extend(opts_variants({"executable_path": str(mac_exe)}))

    for bin_name in (
        "google-chrome-stable",
        "google-chrome",
        "chromium",
        "chromium-browser",
    ):
        gc = shutil.which(bin_name)
        if gc:
            attempts.extend(opts_variants({"executable_path": gc}))

    # Channel lookup (standard install locations); keep after explicit PATH exes.
    if shutil.which("google-chrome") or shutil.which("google-chrome-stable"):
        attempts.extend(opts_variants({"channel": "chrome"}))

    full_list = _find_playwright_full_chromium_exes()
    for fc in full_list:
        attempts.extend(opts_variants({"executable_path": fc}))

    # Last resort before bundled headless-shell: single-process each full Chromium (HPC / EL8).
    if full_list:
        auto_sp = os.environ.get(
            "IVY_NET_PLAYWRIGHT_SINGLE_PROCESS_BEFORE_BUNDLED", "1"
        ).strip() not in ("0", "false", "no")
        if auto_sp:
            sp_base = launch_args + ["--single-process"]
            for fc in full_list:
                attempts.extend(
                    [
                        {
                            "executable_path": fc,
                            "headless": True,
                            "chromium_sandbox": False,
                            "args": sp_base,
                            "ignore_default_args": ["--enable-unsafe-swiftshader"],
                        },
                        {
                            "executable_path": fc,
                            "headless": True,
                            "chromium_sandbox": False,
                            "args": sp_base,
                        },
                    ]
                )

    # Last resort: Playwright default browser only — no custom args (see bundled_launch_attempts).
    attempts.extend(bundled_launch_attempts())

    last_err = None
    for i, kw in enumerate(attempts):
        try:
            return p.chromium.launch(**kw), kw
        except Exception as e:
            last_err = e
            hint = kw.get("executable_path") or kw.get("channel") or "(bundled)"
            print(f"⚠️ Chromium launch attempt {i + 1}/{len(attempts)} [{hint}] failed: {e}")
    raise last_err


@contextmanager
def _capture_playwright_output():
    """
    Capture fd-level stdout/stderr from Playwright's Node driver.

    Some Playwright installs print CLI usage text during otherwise-successful driver
    startup. Keep normal script output clean, but replay captured output on failure.
    """
    sys.stdout.flush()
    sys.stderr.flush()
    old_stdout = os.dup(1)
    old_stderr = os.dup(2)
    tmp = tempfile.TemporaryFile(mode="w+b")
    try:
        os.dup2(tmp.fileno(), 1)
        os.dup2(tmp.fileno(), 2)
        yield tmp
    finally:
        sys.stdout.flush()
        sys.stderr.flush()
        os.dup2(old_stdout, 1)
        os.dup2(old_stderr, 2)
        os.close(old_stdout)
        os.close(old_stderr)
        tmp.seek(0)


try:
    _cap = None
    _captured_output = ""
    try:
        with _capture_playwright_output() as _cap:
            from playwright.sync_api import sync_playwright

            with sync_playwright() as p:
                browser, _opts = _launch_chromium(p)
                try:
                    page = browser.new_page()

                    # Load the HTML file
                    html_path = Path(html_file).absolute()
                    page.goto(html_path.as_uri(), wait_until="networkidle")

                    # KaTeX loads from CDN; networkidle + short delay lets it finish rendering
                    page.wait_for_timeout(1200)
                    page.emulate_media(media="print")

                    # Generate PDF with proper page break settings
                    _css_file = "$CSS_FILE"
                    _margin = "0.1in" if "narrow" in _css_file.lower() else "0.25in"
                    page.pdf(
                        path=pdf_file,
                        format="Letter",
                        margin={
                            "top": _margin,
                            "right": _margin,
                            "bottom": _margin,
                            "left": _margin,
                        },
                        print_background=True,
                        prefer_css_page_size=True,
                    )
                finally:
                    browser.close()
            _captured_output = _cap.read().decode("utf-8", errors="replace")
    except Exception:
        if _cap is not None:
            noisy = _cap.read().decode("utf-8", errors="replace")
            if noisy:
                print(noisy, end="")
        raise
    finally:
        if _cap is not None:
            _cap.close()

    if os.environ.get("IVY_NET_PLAYWRIGHT_VERBOSE", "").strip() == "1" and _captured_output:
        print(_captured_output, end="")

except ImportError:
    print("❌ Error: Playwright not installed for this Python interpreter:")
    print(f"   {sys.executable}")
    print("   pip install playwright")
    print(f"   {sys.executable} -m playwright install chromium")
    print(
        "   (On Rivanna: if `python -m playwright` fails, use ~/.conda/envs/tenure_net/bin/python explicitly.)"
    )
    sys.exit(1)
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback

    traceback.print_exc()
    fl = _find_playwright_full_chromium_exes()
    if not fl:
        hint_shell = ""
        if _has_only_headless_shell():
            hint_shell = (
                "\n   Detected Playwright chrome-headless-shell only (common default). "
                "That binary often dies with SIGTRAP on RHEL 8–class hosts — "
                "install the full Chromium bundle:\n"
            )
        print(
            f"{hint_shell}"
            "\nℹ️  No full Chromium found under ~/.cache/ms-playwright/chromium-*/ (chrome-linux64/chrome or chrome-linux/chrome).\n"
            f"   Run (same Python as this script — required):\n"
            f"      {sys.executable} -m playwright install chromium\n"
            "   That adds chromium-NNNN/chrome-linux64/chrome (or chrome-linux/chrome; large download). "
            "Then re-run this PDF script.\n"
            "   Or set IVY_NET_CHROMIUM_PATH to system google-chrome / chromium.\n"
            "   Or try:  export IVY_NET_PLAYWRIGHT_SINGLE_PROCESS=1"
        )
        if os.environ.get("IVY_NET_PLAYWRIGHT_AUTO_INSTALL", "").strip() == "1":
            import subprocess

            print(
                f"\n   IVY_NET_PLAYWRIGHT_AUTO_INSTALL=1 — running: {sys.executable} -m playwright install chromium\n"
            )
            r = subprocess.run(
                [sys.executable, "-m", "playwright", "install", "chromium"],
                stdin=subprocess.DEVNULL,
            )
            if r.returncode == 0 and _find_playwright_full_chromium_exes():
                print("   Install finished; re-run this script (same command) to generate the PDF.")
    else:
        print(
            "\nℹ️  Full Chromium exists but launch still failed — try:\n"
            "   export IVY_NET_CHROMIUM_PATH=/path/to/google-chrome   # module-loaded Chrome on Rivanna, if any\n"
            "   export IVY_NET_PLAYWRIGHT_USE_NO_ZYGOTE=1            # only if an admin suggests it\n"
            "   Generate the PDF on your laptop instead of this node.\n"
            "   Ubuntu-distributed Chromium often SIGTRAPs on RHEL 8–class login nodes; a host-built Chrome may work."
        )
    sys.exit(1)
PYTHON_EOF
then
    if [ "${IVY_NET_PLAYWRIGHT_VERBOSE:-}" = "1" ]; then
        cat "$_PW_LOG"
    fi
    rm -rf "$_PW_LOG_DIR"
else
    cat "$_PW_LOG"
    rm -rf "$_PW_LOG_DIR"
    echo "Error: PDF conversion failed"
    exit 1
fi

echo "✅ Successfully created PDF using Playwright"
echo "✅ Successfully created PDF: $PDF_FILE"
if [ "$KEEP_HTML" = true ]; then
    echo "   HTML file: $HTML_FILE (kept for inspection)"
else
    if [ -f "$HTML_FILE" ]; then
        rm "$HTML_FILE"
        echo "   🧹 Cleaned up intermediate HTML file"
    fi
fi

if [ "$IS_NOTEBOOK" = true ] && [ -f "$TEMP_MD_FILE" ]; then
    echo "   Temporary markdown file: $TEMP_MD_FILE (kept for inspection)"
fi
