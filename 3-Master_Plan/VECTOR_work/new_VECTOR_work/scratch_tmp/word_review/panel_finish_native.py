from pathlib import Path
import subprocess,json,shutil
base=Path(__file__).resolve().parent
name='20261202_Ch3_basketball_section_DRAFT.docx'
def osa(s):
 q=subprocess.run(['osascript','-e',s],capture_output=True,text=True)
 if q.returncode:raise RuntimeError(q.stderr)
 return q.stdout
live=osa(f'tell application "Microsoft Word" to get content of text object of document "{name}"')
pairs=json.loads((base/'panel_plan.json').read_text())
changes=[]
for para in live.splitlines():
 new=para
 for old,replacement in pairs:new=new.replace(old,replacement)
 if new!=para:changes.append((para,new))
assert len(changes)==5,len(changes)
lines=['tell application "Microsoft Word"',f'set targetDoc to document "{name}"','set track revisions of targetDoc to true']
for old,new in changes:
 lines += ['set hits to 0','repeat with paraIndex from 1 to (count paragraphs of targetDoc)','set paraRange to text object of paragraph paraIndex of targetDoc',f'if (content of paraRange) is ({json.dumps(old,ensure_ascii=False)} & return) then','set hits to hits + 1','set beginPos to start of content of paraRange','set finishPos to (end of content of paraRange) - 1','end if','end repeat','if hits is not 1 then error "Paragraph not uniquely matched"','set editRange to create range targetDoc start beginPos end finishPos',f'set content of editRange to {json.dumps(new,ensure_ascii=False)}']
lines+=['save targetDoc','end tell']
s='\n'.join(lines);(base/'panel_final.applescript').write_text(s);osa(s)
print('Saved five remaining replacements.')
