from pathlib import Path
import subprocess,shutil,json
base=Path(__file__).resolve().parent
r=Path('/Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE')
doc=r/'5-Manuscript/03_Data_and_Empirics/drafts/20261202_Ch3_basketball_section_DRAFT.docx'
name=doc.name
pairs=[
('before the panel was reduced to one final observation per player','before selecting one final observation per player'),
('the qualifying season-level panel','all qualifying player–team–season records for that season'),
('across the player-season panel','across the qualifying player–team–season records'),
('before reducing the panel to one season per player','before selecting one season per player'),
('simply because they appear repeatedly in the panel','simply because they have records from multiple seasons'),
('while constructing the season-level panel and peer measures','while constructing the player–team–season records and peer measures')]
def run(s):
 return subprocess.run(['osascript','-e',s],check=True,capture_output=True,text=True).stdout
live=run(f'tell application "Microsoft Word" to get content of text object of document "{name}"')
for a,b in pairs: assert live.count(a)==1,(a,live.count(a))
run(f'tell application "Microsoft Word" to save document "{name}"')
backup=doc.parent/'backups/20261208_basketball_before_panel_wording.docx'
assert not backup.exists(),'Backup exists; inspect rather than retry'
shutil.copy2(doc,backup);shutil.copy2(doc,base/'panel_before.docx')
(base/'panel_plan.json').write_text(json.dumps(pairs,ensure_ascii=False,indent=2))
lines=['tell application "Microsoft Word"',f'set targetDoc to document "{name}"','set track revisions of targetDoc to true']
for old,new in pairs:
 lines += ['set matchRange to text object of targetDoc','set searchObj to find object of matchRange',f'execute find searchObj find text {json.dumps(old,ensure_ascii=False)} match case true match whole word false match wildcards false match forward true wrap find find stop find format false',f'if (content of matchRange) is not {json.dumps(old,ensure_ascii=False)} then error "Unexpected search result; stopped"',f'set content of matchRange to {json.dumps(new,ensure_ascii=False)}']
lines+=['save targetDoc','end tell']
script='\n'.join(lines)
(base/'panel_edit.applescript').write_text(script)
run(script)
shutil.copy2(doc,base/'panel_review.docx')
print('Saved six tracked wording changes and preserved pre-edit backup.')
