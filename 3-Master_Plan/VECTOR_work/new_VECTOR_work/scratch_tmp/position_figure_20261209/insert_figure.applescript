with timeout of 45 seconds
 tell application "Microsoft Word"
 set d to document "20261202_Ch3_basketball_section_DRAFT.docx"
 if content of text object of d contains "Figure X.X. Scoring performance by player position" then error "Figure already present; inspect before retrying."
 set gp to text object of paragraph 37 of d
 if content of gp does not start with "Group. The group" then error "Insertion paragraph changed"
 set s to start of content of gp
 set capText to "Figure X.X. Scoring performance by player position and draft status. Rows distinguish guards, forwards, and centers; columns show all players, players with a recorded NBA draft selection through 2021, and players without a recorded selection. The figure includes 22,199 players: 12,215 guards, 8,329 forwards, and 1,655 centers. Of these, 590 have recorded draft selections (288 guards, 258 forwards, and 44 centers). The underlying analysis sample contains 22,795 players and 615 recorded draftees; 596 players with hybrid or other position labels, including 25 recorded draftees, are omitted from this position comparison. Each player contributes his final eligible observed team-season from 2009–2021, subject to more than ten recorded team games and at least 20 total minutes of playing time. Points per minute is standardized within season using all qualifying player–team–season records before selecting each player's final observation. Position is taken from the ESPN records for that team-season. Bar heights show the percentage of players within each position-and-draft-status group in bins of 0.15 standard deviations; dashed lines indicate medians. Absence of a recorded draft selection refers to the available draft register through 2021."
 set insertionRange to create range d start s end s
 set content of insertionRange to return & capText & return
 set picRange to create range d start s end s
 set pic to make new inline picture at picRange with properties {file name:"/Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/5-Manuscript/03_Data_and_Empirics/figures/Ch3_ppm_by_position_dissertation_20261209.png", link to file:false, save with document:true}
 set lock aspect ratio of pic to true
 set width of pic to 468
 set alternative text of pic to "Nine histograms of standardized scoring performance, with player positions in rows and recorded draft status in columns."
 set imageParagraphRange to create range d start s end (s + 2)
 set style of imageParagraphRange to "Normal"
 set alignment of paragraph format of imageParagraphRange to align paragraph center
 set line spacing rule of paragraph format of imageParagraphRange to line space single
 set space before of paragraph format of imageParagraphRange to 6
 set space after of paragraph format of imageParagraphRange to 6
 set keep with next of paragraph format of imageParagraphRange to true
 set cr to create range d start (s + 2) end (s + 2 + (length of capText))
 set style of cr to "Caption"
 set name of font object of cr to "Trebuchet MS"
 set font size of font object of cr to 9
 set bold of font object of cr to false
 set italic of font object of cr to false
 set color of font object of cr to {0, 0, 0}
 set alignment of paragraph format of cr to align paragraph left
 set line spacing rule of paragraph format of cr to line space single
 set space before of paragraph format of cr to 0
 set space after of paragraph format of cr to 7
 set keep together of paragraph format of cr to true
 set keep with next of paragraph format of cr to false
 save d
 return "Saved figure and caption through Word."
 end tell
end timeout
