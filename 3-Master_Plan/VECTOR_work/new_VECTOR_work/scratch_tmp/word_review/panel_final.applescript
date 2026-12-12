tell application "Microsoft Word"
set targetDoc to document "20261202_Ch3_basketball_section_DRAFT.docx"
set track revisions of targetDoc to true
set hits to 0
repeat with paraIndex from 1 to (count paragraphs of targetDoc)
set paraRange to text object of paragraph paraIndex of targetDoc
if (content of paraRange) is ("Points per minute was calculated from the season totals and standardized within each season before selecting one final observation per player. The reference population for that transformation was the qualifying season-level panel, rather than only the players whose final observed season happened to fall in that year. The standardized value therefore expresses scoring rate relative to the observed performance distribution in the corresponding season." & return) then
set hits to hits + 1
set beginPos to start of content of paraRange
set finishPos to (end of content of paraRange) - 1
end if
end repeat
if hits is not 1 then error "Paragraph not uniquely matched"
set editRange to create range targetDoc start beginPos end finishPos
set content of editRange to "Points per minute was calculated from the season totals and standardized within each season before selecting one final observation per player. The reference population for that transformation was all qualifying player–team–season records for that season, rather than only the players whose final observed season happened to fall in that year. The standardized value therefore expresses scoring rate relative to the observed performance distribution in the corresponding season."
set hits to 0
repeat with paraIndex from 1 to (count paragraphs of targetDoc)
set paraRange to text object of paragraph paraIndex of targetDoc
if (content of paraRange) is ("Peer performance was then calculated from the qualifying teammates. To limit the influence of extreme peer values, the leave-one-out averages were winsorized at the 1st and 99th percentiles. The percentile limits were calculated across the player-season panel before the final-season restriction; values below or above those limits were replaced by the corresponding boundary values. This operation altered extreme peer values rather than removing those observations, and it was applied to the peer measure rather than to each player’s own scoring rate." & return) then
set hits to hits + 1
set beginPos to start of content of paraRange
set finishPos to (end of content of paraRange) - 1
end if
end repeat
if hits is not 1 then error "Paragraph not uniquely matched"
set editRange to create range targetDoc start beginPos end finishPos
set content of editRange to "Peer performance was then calculated from the qualifying teammates. To limit the influence of extreme peer values, the leave-one-out averages were winsorized at the 1st and 99th percentiles. The percentile limits were calculated across the qualifying player–team–season records before the final-season restriction; values below or above those limits were replaced by the corresponding boundary values. This operation altered extreme peer values rather than removing those observations, and it was applied to the peer measure rather than to each player’s own scoring rate."
set hits to 0
repeat with paraIndex from 1 to (count paragraphs of targetDoc)
set paraRange to text object of paragraph paraIndex of targetDoc
if (content of paraRange) is ("The order of these steps matters. The games and minutes requirements determine which teammates enter the peer measure. Peer quality is calculated before reducing the panel to one season per player, so it describes the qualifying team roster in that season, including teammates whose own final observed season occurred at another time." & return) then
set hits to hits + 1
set beginPos to start of content of paraRange
set finishPos to (end of content of paraRange) - 1
end if
end repeat
if hits is not 1 then error "Paragraph not uniquely matched"
set editRange to create range targetDoc start beginPos end finishPos
set content of editRange to "The order of these steps matters. The games and minutes requirements determine which teammates enter the peer measure. Peer quality is calculated before selecting one season per player, so it describes the qualifying team roster in that season, including teammates whose own final observed season occurred at another time."
set hits to 0
repeat with paraIndex from 1 to (count paragraphs of targetDoc)
set paraRange to text object of paragraph paraIndex of targetDoc
if (content of paraRange) is ("The final-season restriction prevents players with more observed college seasons from contributing more outcome observations simply because they appear repeatedly in the panel. For a player represented on more than one team in the retained season, the minutes-based selection identifies the team record used in the final comparison. Earlier team-season records remain relevant to construction of their own season’s peer environments; selecting the focal outcome sample does not retrospectively remove those teammates from other players’ groups." & return) then
set hits to hits + 1
set beginPos to start of content of paraRange
set finishPos to (end of content of paraRange) - 1
end if
end repeat
if hits is not 1 then error "Paragraph not uniquely matched"
set editRange to create range targetDoc start beginPos end finishPos
set content of editRange to "The final-season restriction prevents players with more observed college seasons from contributing more outcome observations simply because they have records from multiple seasons. For a player represented on more than one team in the retained season, the minutes-based selection identifies the team record used in the final comparison. Earlier team-season records remain relevant to construction of their own season’s peer environments; selecting the focal outcome sample does not retrospectively remove those teammates from other players’ groups."
set hits to 0
repeat with paraIndex from 1 to (count paragraphs of targetDoc)
set paraRange to text object of paragraph paraIndex of targetDoc
if (content of paraRange) is ("Group. The group is the team in a particular season. Team membership is retained while constructing the season-level panel and peer measures; the final analysis then selects one team-season record per player as described above." & return) then
set hits to hits + 1
set beginPos to start of content of paraRange
set finishPos to (end of content of paraRange) - 1
end if
end repeat
if hits is not 1 then error "Paragraph not uniquely matched"
set editRange to create range targetDoc start beginPos end finishPos
set content of editRange to "Group. The group is the team in a particular season. Team membership is retained while constructing the player–team–season records and peer measures; the final analysis then selects one team-season record per player as described above."
save targetDoc
end tell