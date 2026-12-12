with timeout of 45 seconds
 tell application "Microsoft Word"
 set d to document "20261202_Ch3_basketball_section_DRAFT.docx"
 set pic to inline shape 1 of d
 set lock aspect ratio of pic to true
 set width of pic to 468
 set alternative text of pic to "Nine histograms of standardized scoring performance, with player positions in rows and recorded draft status in columns."
 set imageParagraphRange to text object of paragraph 37 of d
 set style of imageParagraphRange to "Normal"
 set alignment of paragraph format of imageParagraphRange to align paragraph center
 set line spacing rule of paragraph format of imageParagraphRange to line space single
 set space before of paragraph format of imageParagraphRange to 6
 set space after of paragraph format of imageParagraphRange to 6
 set keep with next of paragraph format of imageParagraphRange to true
 set cr to text object of paragraph 38 of d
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
