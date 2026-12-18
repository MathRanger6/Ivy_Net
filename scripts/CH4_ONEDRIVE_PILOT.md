# Chapter 4 · OneDrive pilot

**Before activation, keep editing in Dropbox. After activation, Charles and Alex both edit the same OneDrive document.** Dropbox then holds the last saved snapshot for Git and existing chapter tools. Only Chapter 4 is eligible. No automated upload or sharing is configured.

## First handoff

Run all commands in Terminal on Charles’s Mac, starting here.

```bash
cd "/Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE"
./scripts/manuscript_status.sh
```

1. Save and close the Chapter 4 document in Word. Wait for Dropbox to finish. Run status again. If the draft changed since its last Git commit, review it and commit just that draft first. A verified pre-pilot copy is in [backups](../5-Manuscript/04_Model/backups/20261218_1448_Ch4_Model_before_OneDrive_pilot.docx). It represents the 14:48 save on 18 December 2026.
2. Check who can access `ALEX_Review`. Anyone with access can see the entire document, including review notes, revisions and comments. Keep the folder private until ready to share. If Alex already has access, coordinate a pause before copying.
3. Once status says READY, use Finder to **copy once** with Command-C and Command-V. Leave the Dropbox file in place. Use the exact same filename. If the destination already contains a copy, stop and compare before proceeding. Never choose Replace.
   - Source under the repository — `5-Manuscript/04_Model/drafts/Ch4_Model_Shared_Working_Draft.docx`
   - Destination folder — `/Users/charleslevine/Library/CloudStorage/OneDrive-UniversityofVirginia/ALEX_Review`
4. Keep both files available offline. Wait for both sync clients to finish. Before opening the new file, run the following commands. Activation compares both files against Git and records their identical starting fingerprint locally.

```bash
./scripts/manuscript_status.sh
./scripts/snapshot_manuscript.sh --activate --closed-and-synced
./scripts/manuscript_status.sh
```

5. Look for **CURRENT**. Open the OneDrive file in desktop Word, verify the location, Track Changes, comments, §4.8 and Figure 4-10. Remove any pinned Dropbox shortcut from Word’s recent list if it might confuse you. When ready, grant Alex edit access to the OneDrive file or the review folder. Have him use that same file. You can still edit the other chapters and all Markdown notes in Dropbox.
6. For the first round trip, add a recognizable test comment in the OneDrive file, save, close and perform a snapshot. Verify that the Dropbox archive includes that comment. Remove it from OneDrive when finished. A snapshot includes the entire Word file, so keep private notes elsewhere.

## Capture a review session

Ask Alex to save and close Chapter 4. Close it on your Mac too. Confirm OneDrive and Dropbox are up to date. A missing lock file cannot establish that Alex has finished or that the cloud has synced. Use the confirmation flag only after checking these conditions.

```bash
./scripts/manuscript_status.sh
./scripts/snapshot_manuscript.sh --dry-run
./scripts/snapshot_manuscript.sh --save --closed-and-synced
```

If the result is **CURRENT**, there is nothing to commit. If it reports **Snapshot verified**, review the local archive without editing, close it, and record that one file in Git.

```bash
git commit --only -m "Archive Chapter 4 from OneDrive" -- "5-Manuscript/04_Model/drafts/Ch4_Model_Shared_Working_Draft.docx"
./scripts/manuscript_status.sh
```

Take a snapshot before using `scripts/update_ch4_pdfs.sh` for a fresh chapter PDF. The print tool reads the Dropbox archive. For future agent edits, identify the active OneDrive path explicitly and coordinate a separate editing window with both writers. Never replace the shared copy with a Dropbox version as a routine step.

## If status stops

- **Word lock** — close the document in both locations and wait for sync. Investigate a persistent lock instead of deleting it.
- **Both changed, Dropbox changed, or missing baseline** — preserve both copies separately. Compare with the verified backup and Git using Word’s comparison tools. Resolve the changes in the chosen master before resuming. Do not reset the archive or delete the history to force a transfer.
- **Missing or older OneDrive version** — check the account, folder, sync state and version history. The script cannot detect an unseen stale cloud copy.
- **Pending Git checkpoint** — check the archived file before committing it. The scripts never stage, commit, push or reset Git.
- **History** — this checkout keeps timestamps and SHA-256 fingerprints in `.git/ch4-onedrive-history.json` after activation. This local safeguard is separate from Git history. Do not operate the pilot independently on a second Mac. Previous archive copies are in the chapter’s ignored `backups/` directory. The tracked draft becomes a Git checkpoint only when committed.

Use the installed scripts from the repository root. They require the existing Mac Python 3 and Git installations and accept no arbitrary file paths. Neither script writes to OneDrive.

### If Word is closed and status still finds a lock

At setup the Dropbox draft had a Word owner file named `~$4_Model_Shared_Working_Draft.docx`. Word was closed on this Mac and no local process was observed holding the files. That leaves open whether another computer is editing it. Check any other computer that can open the Dropbox file, close the draft everywhere, and wait for Dropbox to finish syncing. Run status again. If the lock remains, pause the handoff and investigate it before copying anything. Never force the transfer past a lock.
