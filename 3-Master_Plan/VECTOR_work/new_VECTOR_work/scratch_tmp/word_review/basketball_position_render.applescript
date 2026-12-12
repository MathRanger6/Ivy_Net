with timeout of 60 seconds
 tell application "Microsoft Word"
  open file name "/private/tmp/basketball_position_review.docx"
  set reviewDoc to document "basketball_position_review.docx"
  save as reviewDoc file name "/private/tmp/basketball_position_review.pdf" file format format PDF
  close reviewDoc saving no
 end tell
end timeout
