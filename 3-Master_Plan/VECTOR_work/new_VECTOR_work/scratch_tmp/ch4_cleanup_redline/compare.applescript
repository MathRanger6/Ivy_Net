on run argv
set oldPath to item 1 of argv
set revPath to item 2 of argv
set resultPath to item 3 of argv
with timeout of 160 seconds
tell application "Microsoft Word"
open file name oldPath
set baseDoc to active document
if name of baseDoc is not "Before_cleanup.docx" and name of baseDoc is not "After_cleanup.docx" then error "Unexpected comparison input"
set oldNames to name of every document
compare baseDoc path revPath author name "Chapter 4 comparison" target compare target new detect format changes true ignore all comparison warnings true add to recent files false
set resultDoc to active document
if (name of resultDoc) is in oldNames then error "No new comparison document active"
save as resultDoc file name resultPath file format format document default
close resultDoc saving no
close baseDoc saving no
end tell
end timeout
end run
