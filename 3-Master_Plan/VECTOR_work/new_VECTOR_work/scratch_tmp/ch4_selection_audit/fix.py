from pathlib import Path
s=Path('live.applescript').read_text()
s=s[:s.index('set searchRange')]+'''set hitCount to 0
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
'''
Path('target.applescript').write_text(s)
