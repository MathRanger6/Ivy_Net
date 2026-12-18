#!/bin/bash
# One-way Chapter 4 pilot. Both launchers use this implementation.
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd -P)"
cd "$root"
exec /usr/bin/python3 -I -B - "$@" <<'PY'
"""Archive a verified local OneDrive file in Dropbox. Never write to OneDrive."""
import argparse
import datetime as dt
import fcntl
import hashlib
import io
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
from xml.etree import ElementTree as ET
import zipfile

root = Path.cwd()
relative = Path("5-Manuscript/04_Model/drafts/Ch4_Model_Shared_Working_Draft.docx")
archive = root / relative
backups = archive.parent.parent / "backups"
review = Path.home() / "Library/CloudStorage/OneDrive-UniversityofVirginia/ALEX_Review"
active = review / archive.name
commit = "git commit --only -m 'Archive Chapter 4 from OneDrive' -- " + str(relative)

def require(ok, message):
    if not ok:
        raise ValueError(message)

def git(*args):
    r = subprocess.run(["git", "--no-optional-locks", *args], capture_output=True)
    require(r.returncode == 0, r.stderr.decode(errors="replace").strip() or "Git check failed.")
    return r.stdout

def digest(data):
    return hashlib.sha256(data).hexdigest()

def local(path):
    require(path.resolve() == path, f"Refusing a symlink along {path}")
    st = path.stat()
    require(not getattr(st, "st_flags", 0) & 0x40000000,
            f"Cloud placeholder. Make available offline first: {path}")
    return st

def signature(path):
    st = local(path)
    require(stat.S_ISREG(st.st_mode) and st.st_nlink == 1, f"Expected a regular file with a single link: {path}")
    require(0 < st.st_size <= 256 * 1024**2, f"Empty or unexpectedly large file: {path}")
    return st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns

def read_draft(path):
    before = signature(path)
    data = path.read_bytes()
    require(before == signature(path), f"File changed while reading: {path}")
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        require(sum(item.file_size for item in z.infolist()) <= 512 * 1024**2,
                "Unusually large Word package. Check the draft manually.")
        require(z.testzip() is None, f"Damaged Word file: {path}")
        types = z.read("[Content_Types].xml")
        require(b"wordprocessingml.document.main+xml" in types, "Expected a Word .docx document.")
        doc = ET.fromstring(z.read("word/document.xml"))
        w = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
        require(doc.tag == w + "document" and doc.find(w + "body") is not None,
                "Missing Word document body.")
        words = " ".join("".join(t.text or "" for t in p.iter(w+"t"))
                         for p in doc.iter(w+"p")).lower()
        anchors = ("competitive congestion", "roster pressure", "competitive relevance",
                   "selection temperature")
        require(sum(term in words for term in anchors) >= 3,
                f"Chapter 4 content check failed: {path}. Inspect both documents.")
    return data, before

def exists(p):
    return os.path.lexists(p)

def check_locks():
    for folder in (archive.parent, review):
        for i in (0, 1, 2):
            lock = folder / ("~$" + archive.name[i:])
            require(not exists(lock), f"Word lock found: {lock}. Close Word and recheck. Do not delete the lock.")
        for path in folder.iterdir():
            if path.name.lower().endswith(".docx") and "conflicted copy" in path.name.lower() and "ch4" in path.name.lower():
                raise ValueError(f"Resolve the conflict copy before continuing: {path}")

def checkpoint(data):
    key = relative.as_posix()
    return git("show", "HEAD:" + key) == data and git("show", ":" + key) == data

def safe_write(target, data, mode, check):
    # Stage beside the destination so replacement is atomic on the local filesystem.
    with tempfile.NamedTemporaryFile(dir=target.parent, prefix=".ch4-stage-", delete=False) as f:
        temp = Path(f.name)
        try:
            os.fchmod(f.fileno(), mode)
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        except BaseException:
            temp.unlink()
            raise
    try:
        require(temp.read_bytes() == data, "Staging verification failed.")
        check()
        os.replace(temp, target)
    finally:
        temp.unlink(missing_ok=True)
    require(target.read_bytes() == data, f"Verification failed after writing {target}")

def run():
    parser = argparse.ArgumentParser(prog="scripts/snapshot_manuscript.sh", description=__doc__, allow_abbrev=False)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--status", action="store_true", help="read-only status")
    mode.add_argument("--dry-run", action="store_true", help="preview the next action (default)")
    mode.add_argument("--activate", action="store_true", help="record an identical, committed starting pair")
    mode.add_argument("--save", action="store_true", help="archive the OneDrive draft after backup")
    parser.add_argument("--closed-and-synced", action="store_true",
                        help="you have confirmed both writers closed Word and sync finished")
    args = parser.parse_args()
    writing = args.activate or args.save
    if writing and not args.closed_and_synced:
        parser.error("First confirm both writers have closed the document and sync is up to date. Then add --closed-and-synced.")
    require(Path(os.fsdecode(git("rev-parse", "--show-toplevel").strip())) == root,
            "Run the installed script from the correct repository.")
    metadata = Path(os.fsdecode(git("rev-parse", "--absolute-git-dir").strip()))
    require(metadata.resolve() == metadata and metadata.parent == root, "Expected this repository's own .git directory.")
    state = metadata / "ch4-onedrive-history.json"
    if exists(state):
        local(state)
        history = json.loads(state.read_text())
        require(isinstance(history, list) and history and history[-1]["path"] == str(relative)
                and history[-1]["source"] == str(active) and len(history[-1]["sha256"]) == 64,
                "Unexpected snapshot record. Inspect the history before proceeding.")
    else:
        history = []
    base = history[-1]["sha256"] if history else None
    print("Chapter 4 | " + ("OneDrive active" if base else "Pilot not activated"))
    print("OneDrive:", active)
    print("Dropbox: ", archive)
    if base:
        print("Last recorded:", history[-1]["utc"], base[:12])
    require(review.is_dir() and local(review), "ALEX_Review not found. Check OneDrive.")
    require(backups.is_dir() and local(backups), "Chapter 4 backup folder not found.")
    if not exists(active):
        require(not base, "Active file missing. Check OneDrive sync, renames or deletion. No files copied.")
        print("OneDrive draft absent.")
    check_locks()
    old, old_stat = read_draft(archive)
    previous = digest(old)
    clean = checkpoint(old)
    if not exists(active):
        require(clean, "Commit the Dropbox draft to Git before the initial copy.")
        require(not writing, "Initial OneDrive copy is missing.")
        print("READY | Copy the committed draft once using Finder, then activate.")
        return
    data, src_stat = read_draft(active)
    current = digest(data)
    print("SHA-256 prefixes | OneDrive", current[:12], "| Dropbox", previous[:12])
    if base and previous != base:
        which = "BOTH COPIES CHANGED" if current != base else "DROPBOX CHANGED"
        raise ValueError(which + ". Inspect both copies in Word. No automatic overwrite.")
    if not clean:
        if base == previous and git("show", ":" + str(relative)) in (old, git("show", "HEAD:" + str(relative))):
            print("Archive matches its receipt. Review the pending Git checkpoint:", commit, sep="\n")
        raise ValueError("Dropbox draft must match both Git HEAD and index. Check this draft before proceeding.")
    def recheck():
        check_locks()
        require(signature(active) == src_stat and signature(archive) == old_stat
                and active.read_bytes() == data and archive.read_bytes() == old,
                "A draft changed during the operation. Check both files and retry.")
        require(checkpoint(old), "The Git checkpoint changed during the operation.")
    stamp = dt.datetime.now(dt.timezone.utc)
    event = dict(utc=stamp.isoformat(), path=str(relative), source=str(active),
                 sha256=current, previous=previous, git=git("rev-parse", "HEAD").decode().strip())
    if not base:
        require(current == previous, "No baseline and files differ. Preserve both and compare manually.")
        if not args.activate:
            require(not args.save, "Run --activate first.")
            print("READY | Copies match Git. Activate before either person starts editing.")
            return
        event["action"] = "activate"
        recheck()
    else:
        require(not args.activate, "Pilot already active. Re-activation is disabled.")
        if current == previous:
            print("CURRENT | Both files and the Git checkpoint agree. Nothing to copy.")
            return
        print("DIFFERENT ONEDRIVE CONTENT | Dropbox unchanged since the last receipt.")
        if any(h["sha256"] == current for h in history):
            raise ValueError("OneDrive matches an older snapshot. Confirm version history before proceeding.")
        print("Local OneDrive modification time:", dt.datetime.fromtimestamp(src_stat[3]/1e9).isoformat())
        if not args.save:
            print("Preview only. A snapshot would back up Dropbox and replace its archive from OneDrive.")
            return
        recheck()
        saved = dt.datetime.fromtimestamp(old_stat[3]/1e9).strftime("%Y%m%d_%H%M")
        backup = backups / (saved+"_Ch4_Model_before_snapshot_"+stamp.strftime("%Y%m%dT%H%M%S%fZ")+".docx")
        with backup.open("xb") as f:
            f.write(old)
            f.flush()
            os.fsync(f.fileno())
        require(backup.read_bytes() == old, "Backup failed verification. Stopped before replacement.")
        print("Verified backup:", backup)
        event.update(action="snapshot", backup=str(backup.relative_to(root)))
        safe_write(archive, data, stat.S_IMODE(archive.stat().st_mode), recheck)
    def verify():
        require(archive.read_bytes() == data, "Dropbox archive changed. Inspect backup and copies.")
        require((json.loads(state.read_text()) if exists(state) else []) == history,
                "History changed. Inspect both files.")
    safe_write(state, (json.dumps(history+[event], indent=2)+"\n").encode(), 0o600, verify)
    if args.activate:
        print("ACTIVE | Edit the OneDrive file only. Dropbox is now the archive.")
    else:
        print("Snapshot verified. Review the archived file, then run:", commit, sep="\n")
    if active.read_bytes() != data:
        raise ValueError("OneDrive changed since the verified snapshot. Review status again.")

try:
    with (root / "scripts/snapshot_manuscript.sh").open("rb") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        run()
except (OSError, ValueError, KeyError, TypeError, RuntimeError, zipfile.BadZipFile, ET.ParseError) as e:
    sys.exit(f"STOP | {e}")
PY
