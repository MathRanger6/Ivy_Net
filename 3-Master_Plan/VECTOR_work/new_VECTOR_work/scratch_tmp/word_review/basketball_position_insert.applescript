set newParagraph to "Player position was considered as a potential source of systematic differences in the performance measure. To assess this concern, we compared the distributions of points per minute across guards, forwards, and centers, both overall and separately among drafted and non-drafted players. The distributions were visually similar across positions, providing support for using points per minute as a common measure of scoring performance. This comparison did not establish that position was unrelated to draft selection, but it reduced concern that the measure primarily reflected differences in positional roles."
set verificationNote to "[OPEN — SCOUT: POSITION COMPARISON PLOTS. The preceding paragraph records the author’s recollection. Locate the overall and draft-status-specific PPM distributions by position and verify the season window, sample, games/minutes filters, performance scale, position definitions, and counts. Establish whether these comparisons used the current cleaned sample or an earlier version. Pending verification, do not present visual similarity as statistical equivalence or as evidence that position has no association with draft selection. See the 8 December addition to 20261203_Questions_for_SCOUT_Ch3_basketball.md.]"
set insertedText to newParagraph & return & verificationNote & return
tell application "Microsoft Word"
 set targetDoc to document "20261202_Ch3_basketball_section_DRAFT.docx"
 if (content of text object of targetDoc) contains newParagraph then error "Paragraph already present; no insertion performed."
 set matches to 0
 repeat with paraIndex from 1 to (count paragraphs of targetDoc)
  set paraRange to text object of paragraph paraIndex of targetDoc
  set paraText to content of paraRange
  if paraText starts with "Group. The group is the team" then
   set matches to matches + 1
   set insertPosition to start of content of paraRange
  end if
 end repeat
 if matches is not 1 then error "Insertion anchor is not unique."
 set track revisions of targetDoc to true
 set insertionRange to create range targetDoc start insertPosition end insertPosition
 set content of insertionRange to insertedText
 set newRange to create range targetDoc start insertPosition end (insertPosition + (length of insertedText))
 set bold of font object of newRange to false
 save targetDoc
 return "Saved tracked insertion under Word author: " & user name
end tell
