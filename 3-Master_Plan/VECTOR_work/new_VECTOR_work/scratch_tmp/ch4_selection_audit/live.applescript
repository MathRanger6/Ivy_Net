on run argv
set expectedPath to item 1 of argv
set expectedName to "Ch4_Model_Shared_Working_Draft.docx"
set targetText to "Appendix 4A explains how the selection procedure used in some of our earlier simulations differs from the rule defined here and what those differences mean when interpreting their results."
tell application "Microsoft Word"
set d to document expectedName
set actualPath to full name of d as text
if (POSIX path of (actualPath as alias)) is not expectedPath then error "Different Word document path"
set searchRange to text object of d
set ok to execute find (find object of searchRange) find text targetText match wildcards false match case true forward true wrap wrap find stop
if not ok then error "Could not find target in open Word draft"
set targetPara to text object of paragraph 1 of searchRange
if (content of targetPara as text) is not (targetText & return) then error "Target is not its own paragraph"
save d
set oldCount to count of revisions of d
set track revisions of d to true
delete targetPara
save d
return "Saved " & (saved of d as text) & ", tracking " & (track revisions of d as text) & ", revisions before " & (oldCount as text) & ", after " & ((count of revisions of d) as text)
end tell
end run
