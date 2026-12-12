on findOffset(needleText, bodyText)
return offset of needleText in bodyText
end findOffset
tell application "Microsoft Word"
set targetDoc to document "20261202_Ch3_basketball_section_DRAFT.docx"
set track revisions of targetDoc to true
set needleText to "before the panel was reduced to one final observation per player"
set hitCount to 0
repeat with paraIndex from 1 to (count paragraphs of targetDoc)
set paraRange to text object of paragraph paraIndex of targetDoc
set paraText to content of paraRange
if paraText contains needleText then
set hitCount to hitCount + 1
set editStart to (start of content of paraRange) + (my findOffset(needleText, paraText)) - 1
end if
end repeat
if hitCount is not 1 then error "Target missing or duplicated"
set editRange to create range targetDoc start editStart end (editStart + (length of needleText))
if (content of editRange) is not needleText then error "Range verification failed"
set content of editRange to "before selecting one final observation per player"
set needleText to "the qualifying season-level panel"
set hitCount to 0
repeat with paraIndex from 1 to (count paragraphs of targetDoc)
set paraRange to text object of paragraph paraIndex of targetDoc
set paraText to content of paraRange
if paraText contains needleText then
set hitCount to hitCount + 1
set editStart to (start of content of paraRange) + (my findOffset(needleText, paraText)) - 1
end if
end repeat
if hitCount is not 1 then error "Target missing or duplicated"
set editRange to create range targetDoc start editStart end (editStart + (length of needleText))
if (content of editRange) is not needleText then error "Range verification failed"
set content of editRange to "all qualifying player–team–season records for that season"
set needleText to "across the player-season panel"
set hitCount to 0
repeat with paraIndex from 1 to (count paragraphs of targetDoc)
set paraRange to text object of paragraph paraIndex of targetDoc
set paraText to content of paraRange
if paraText contains needleText then
set hitCount to hitCount + 1
set editStart to (start of content of paraRange) + (my findOffset(needleText, paraText)) - 1
end if
end repeat
if hitCount is not 1 then error "Target missing or duplicated"
set editRange to create range targetDoc start editStart end (editStart + (length of needleText))
if (content of editRange) is not needleText then error "Range verification failed"
set content of editRange to "across the qualifying player–team–season records"
set needleText to "before reducing the panel to one season per player"
set hitCount to 0
repeat with paraIndex from 1 to (count paragraphs of targetDoc)
set paraRange to text object of paragraph paraIndex of targetDoc
set paraText to content of paraRange
if paraText contains needleText then
set hitCount to hitCount + 1
set editStart to (start of content of paraRange) + (my findOffset(needleText, paraText)) - 1
end if
end repeat
if hitCount is not 1 then error "Target missing or duplicated"
set editRange to create range targetDoc start editStart end (editStart + (length of needleText))
if (content of editRange) is not needleText then error "Range verification failed"
set content of editRange to "before selecting one season per player"
set needleText to "simply because they appear repeatedly in the panel"
set hitCount to 0
repeat with paraIndex from 1 to (count paragraphs of targetDoc)
set paraRange to text object of paragraph paraIndex of targetDoc
set paraText to content of paraRange
if paraText contains needleText then
set hitCount to hitCount + 1
set editStart to (start of content of paraRange) + (my findOffset(needleText, paraText)) - 1
end if
end repeat
if hitCount is not 1 then error "Target missing or duplicated"
set editRange to create range targetDoc start editStart end (editStart + (length of needleText))
if (content of editRange) is not needleText then error "Range verification failed"
set content of editRange to "simply because they have records from multiple seasons"
set needleText to "while constructing the season-level panel and peer measures"
set hitCount to 0
repeat with paraIndex from 1 to (count paragraphs of targetDoc)
set paraRange to text object of paragraph paraIndex of targetDoc
set paraText to content of paraRange
if paraText contains needleText then
set hitCount to hitCount + 1
set editStart to (start of content of paraRange) + (my findOffset(needleText, paraText)) - 1
end if
end repeat
if hitCount is not 1 then error "Target missing or duplicated"
set editRange to create range targetDoc start editStart end (editStart + (length of needleText))
if (content of editRange) is not needleText then error "Range verification failed"
set content of editRange to "while constructing the player–team–season records and peer measures"
save targetDoc
return "Saved all six replacements."
end tell