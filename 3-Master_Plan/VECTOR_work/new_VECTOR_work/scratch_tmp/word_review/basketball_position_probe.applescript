tell application "Microsoft Word"
 set targetDoc to document "20261202_Ch3_basketball_section_DRAFT.docx"
 set foundList to {}
 repeat with paraIndex from 1 to (count paragraphs of targetDoc)
  set paraRange to text object of paragraph paraIndex of targetDoc
  set paraText to content of paraRange
  if paraText starts with "Group. The group is the team" then
   set end of foundList to {paraIndex, start of content of paraRange, end of content of paraRange}
  end if
 end repeat
 return foundList
end tell
