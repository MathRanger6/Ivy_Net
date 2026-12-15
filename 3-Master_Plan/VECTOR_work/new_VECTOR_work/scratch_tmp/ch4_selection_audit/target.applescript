on run argv
set expectedPath to item 1 of argv
set expectedName to "Ch4_Model_Shared_Working_Draft.docx"
set targetText to "Appendix 4A explains how the selection procedure used in some of our earlier simulations differs from the rule defined here and what those differences mean when interpreting their results."
tell application "Microsoft Word"
set d to document expectedName
set actualPath to full name of d as text
if (POSIX path of (actualPath as alias)) is not expectedPath then error "Different Word document path"
set hitCount to 0
repeat with paraIndex from 1 to 110
set paraRange to text object of paragraph paraIndex of d
if (content of paraRange) is (targetText & return) then
set hitCount to hitCount + 1
set foundIndex to paraIndex
end if
end repeat
if hitCount is not 1 then error "Target missing or duplicated"
save d
set track revisions of d to true
set targetPara to text object of paragraph foundIndex of d
if (content of targetPara) is not (targetText & return) then error "Paragraph has changed"
set content of targetPara to ""
save d
return "Tracking " & (track revisions of d as text) & ", saved " & (saved of d as text)
end tell
end run
