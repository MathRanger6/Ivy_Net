-- Edit 20261115_Ch3_army_section_DRAFT_recovered.docx in place via Microsoft Word (Charles's workflow).
-- Prerequisite: recovered document open in Word, or Word will open it from path below.

on run argv
	set docPath to POSIX file ((item 1 of argv) as text)
	
	tell application "Microsoft Word"
		activate
		set targetDoc to missing value
		repeat with d in documents
			if (name of d as text) contains "recovered" then
				set targetDoc to d
				exit repeat
			end if
		end repeat
		if targetDoc is missing value then
			open docPath
			set targetDoc to active document
		else
			set active document to targetDoc
		end if
		
		my fr(targetDoc, "[OPEN: Finalize the peer-membership and timing rules, and identify which peer-context measure will represent the standardized comparison. The historical own-minus-peer measure must remain separately labeled. Final sample counts, figures, and results remain open.]", "Peer standardization (17 November 2026). For the cross-domain headline figure, peer pressure is B2: leave-one-out mean of peers' evaluation signal, z-scored, equal-width ten bins, on one row per officer (last snapshot). B1 (full-pool mean with self) and B3 (own minus LOO) are sensitivity axes only. B4 (smooth peer transform) is deferred. The March placeholder figure that plots own-minus-peer must not be cited as the canonical peer-environment display." & return & return & "[OPEN: Finalize peer-membership and timing rules for the chapter group definition. Final sample counts for the canonical display are fixed at the Slide2 export; broader cohort OPENs in X.4 remain.]")
		
		my fr(targetDoc, "Peer context. The performance of the surrounding officers can be summarized in several distinct ways. The full-group mean includes the focal officer’s own performance and gives every member of the same group the same value. The leave-one-out peer mean averages only the other members’ performance, describing the environment surrounding that particular officer. Subtracting this peer mean from the officer’s own performance produces a third quantity: relative performance within the group. The historical Army HERO display used a standardized version of this difference. Its horizontal axis therefore combines information about the officer and the peers; it does not measure peer performance alone." & return & return & "[OPEN: Select the primary peer-context measure after comparing the full-group mean, leave-one-out peer mean, and relative-performance difference on the same sample and group definition. Any empirical use of roster pressure remains pending validation; its substantive development belongs in the model chapter. Roster pressure was not the measure underlying the historical Army display.]", "Peer context. The performance of the surrounding officers can be summarized in several distinct ways. The full-group mean (B1) includes the focal officer’s own performance. The leave-one-out peer mean (B2) averages only the other members’ performance, describing the environment surrounding that particular officer. Subtracting this peer mean from the officer’s own performance produces a third quantity (B3): relative performance within the group. A standardized version of B3 underlies an older Army display (March placeholder); its horizontal axis combines own performance with peer performance and must not be cited as the chapter’s canonical peer-environment measure." & return & return & "Canonical Chapter 3 figure: B2 only — pool_loo_snr_fwd, z-scored as z_pool_loo_snr_fwd, equal-width ten bins, one last-snapshot row per officer. B1 and B3 appear in the Army binning comparison deck (5-Manuscript/Ship_Shape/b13_Plots_Army/). B4 (smooth peer transform) is not yet computed for Army.")
		
		set canonBlock to "Canonical HERO display (cross-domain pair with basketball)" & return & return & "Row grain: one row per officer, last snapshot (Cell 11 export grain)." & return & "Peer axis: B2 — z_pool_loo_snr_fwd (LOO pool mean forward SNR, z-scored)." & return & "Pool floor: min_pool = 3. Bin floor: min_group = 3 per displayed bin." & return & "Band: full sample (not Band of Excellence dropout)." & return & "Outcome: last_event — promotion (event = 1) on that last snapshot." & return & return & "Feather of record for z-columns: df_pipeline_10_5_cox_zscored.feather (or Cell 11 with include_z_cols when configured)." & return & "Lock: 5-Manuscript/Ship_Shape/CANONICAL_HERO_LOCK.md." & return & return
		my fr(targetDoc, "[TK: Insert the final sample-flow counts", canonBlock & "[TK: Insert the final sample-flow counts")
		
		my fr(targetDoc, "[OPEN: Quantify unresolved outcomes, uncertain exits, and uneven evaluation coverage in the final sample. Identify which limitations remain after the standardized checks and which can be examined through sensitivity comparisons.]", "[OPEN: Quantify unresolved outcomes, uncertain exits, and uneven evaluation coverage in the final sample. Identify which limitations remain after the standardized checks and which can be examined through sensitivity comparisons.]" & return & return & "The canonical HERO outcome last_event codes promotion on the last observed snapshot, not the same estimand as basketball’s ever-drafted flag on a final season row. The cross-domain claim is matched construction on the display contract, not identical advancement definitions (see CANONICAL_HERO_LOCK.md).")
		
		my fr(targetDoc, "X.7 Descriptive results", "X.7 The descriptive result")
		
		set repoRoot to (item 2 of argv) as text
		set patchFile to repoRoot & "5-Manuscript/03_Data_and_Empirics/drafts/_patch_army_x7_insert.txt"
		set deleteFile to repoRoot & "5-Manuscript/03_Data_and_Empirics/drafts/_patch_army_x7_delete.txt"
		set patchText to read POSIX file patchFile as «class utf8»
		set x7Delete to read POSIX file deleteFile as «class utf8»
		set marker to "The descriptive comparisons begin with the relationship between an officer’s own evaluated performance and recorded promotion to major."
		my fr(targetDoc, marker, patchText)
		my fr(targetDoc, x7Delete, "")
		
		set tailOpen to "[OPEN: Finalize the observation used to assign each officer to a bin and the treatment of unresolved outcomes. Retain endpoint comparisons here and add a forward reference to the separate survival-analysis chapter for promotion timing and competing risks. Add a closing statement of the empirical findings only after these decisions and the standardized comparisons are complete.]"
		my fr(targetDoc, tailOpen, "")
		
		save targetDoc
	end tell
end run

on fr(theDoc, oldText, newText)
	tell application "Microsoft Word"
		tell find object of text object of content of theDoc
			execute find find text oldText replace with newText replace replace all
		end tell
	end tell
end fr