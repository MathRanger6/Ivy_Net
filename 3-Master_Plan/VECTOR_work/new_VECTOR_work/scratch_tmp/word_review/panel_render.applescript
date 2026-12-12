with timeout of 60 seconds
tell application "Microsoft Word"
open file name "/Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/3-Master_Plan/VECTOR_work/new_VECTOR_work/scratch_tmp/word_review/panel_review.docx"
set reviewDoc to document "panel_review.docx"
save as reviewDoc file name "/Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/3-Master_Plan/VECTOR_work/new_VECTOR_work/scratch_tmp/word_review/panel_review.pdf" file format format PDF
close reviewDoc saving no
end tell
end timeout