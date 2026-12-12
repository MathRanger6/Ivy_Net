on replacePhrase(originalText, needleText, replacementText)
set previousDelimiters to AppleScript's text item delimiters
set AppleScript's text item delimiters to needleText
set chunks to text items of originalText
set AppleScript's text item delimiters to replacementText
set replacedText to chunks as text
set AppleScript's text item delimiters to previousDelimiters
return replacedText
end replacePhrase
set replacements to {{"the qualifying season-level panel", "all qualifying player–team–season records for that season"}, {"across the player-season panel", "across the qualifying player–team–season records"}, {"before reducing the panel to one season per player", "before selecting one season per player"}, {"simply because they appear repeatedly in the panel", "simply because they have records from multiple seasons"}, {"while constructing the season-level panel and peer measures", "while constructing the player–team–season records and peer measures"}}
tell application "Microsoft Word"
set targetDoc to document "20261202_Ch3_basketball_section_DRAFT.docx"
set track revisions of targetDoc to true
repeat with pairItem in replacements
set needleText to item 1 of pairItem
set replacementText to item 2 of pairItem
set hits to 0
repeat with paraIndex from 1 to (count paragraphs of targetDoc)
set paraRange to text object of paragraph paraIndex of targetDoc
set paraText to content of paraRange
if paraText contains needleText then
set hits to hits + 1
set replacementParagraph to my replacePhrase(paraText, needleText, replacementText)
set beginPos to start of content of paraRange
set finishPos to (end of content of paraRange) - 1
set bodyRange to create range targetDoc start beginPos end finishPos
set content of bodyRange to text 1 thru -2 of replacementParagraph
end if
end repeat
if hits is not 1 then error "Unexpected replacement count"
end repeat
save targetDoc
return "Saved remaining five replacements."
end tell
