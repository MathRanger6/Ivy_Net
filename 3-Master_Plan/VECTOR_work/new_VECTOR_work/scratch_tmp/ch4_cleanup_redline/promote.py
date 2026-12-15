from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from copy import deepcopy
import shutil,sys,subprocess,os,tempfile
m=Path(sys.argv[1]);working=m/'drafts/Ch4_Model_Shared_Working_Draft.docx';red=m/'drafts/20261214_Ch4_Model_Cleanup_Comparison.docx';backup=m/'backups/Ch4_Clean_Manuscript_Saves/20261214_Ch4_Model_Shared_Working_Draft_before_redline.docx'
def verify_inputs():
 assert working.read_bytes()==Path('After_cleanup.docx').read_bytes(),'Clean working draft has changed'
 assert red.read_bytes()==Path('Chapter 4.docx').read_bytes(),'Redline has changed'
verify_inputs()
ready=Path('redline_current.docx');ns='http://schemas.openxmlformats.org/wordprocessingml/2006/main';q=lambda x:'{'+ns+'}'+x
with ZipFile(red) as z,ZipFile(ready,'w') as out:
 d=E.fromstring(z.read('word/settings.xml'));assert d.find(q('trackRevisions')) is None
 idx=d.index(d.find(q('defaultTabStop')))
 view=E.Element(q('revisionView'))
 for key in ['markup','comments','insDel','formatting']:view.set(q(key),'1')
 d.insert(idx,view);d.insert(idx+1,E.Element(q('trackRevisions')))
 for ob in z.infolist():out.writestr(deepcopy(ob),E.tostring(d,encoding='UTF-8',xml_declaration=True,standalone=True) if ob.filename=='word/settings.xml' else z.read(ob))
with ZipFile(red) as a,ZipFile(ready) as b:
 assert not b.testzip() and all(a.read(k)==b.read(k) for k in a.namelist() if k!='word/settings.xml')
def word(script,*args):
 return subprocess.run(['osascript','-e',script,*map(str,args)],check=True,capture_output=True,text=True).stdout.strip()
script='''on run argv
tell application "Microsoft Word"
repeat with i from 1 to 2
set nm to item i of argv
if exists document nm then
set d to document nm
if not (saved of d) then error "An input has unsaved edits"
if (POSIX path of ((full name of d as text) as alias)) is not (item (i + 2) of argv) then error "Path mismatch"
end if
end repeat
repeat with i from 1 to 2
set nm to item i of argv
if exists document nm then close document nm saving no
end repeat
end tell
end run'''
if backup.exists():assert backup.read_bytes()==working.read_bytes()
else:
 with working.open('rb') as src,backup.open('xb') as dst:shutil.copyfileobj(src,dst)
assert backup.read_bytes()==working.read_bytes()
word(script,working.name,red.name,working,red)
verify_inputs()
with tempfile.NamedTemporaryFile(dir=working.parent,delete=False,suffix='.docx') as tmp:temp=Path(tmp.name)
try:
 shutil.copy2(ready,temp);os.replace(temp,working)
finally:temp.unlink(missing_ok=True)
assert working.read_bytes()==ready.read_bytes()
print('Verified redline installed and clean backup preserved.',flush=True)
print(word('''on run argv
tell application "Microsoft Word"
open file name (item 1 of argv)
set d to active document
if name of d is not "Ch4_Model_Shared_Working_Draft.docx" then error "Working draft not active"
activate
set vw to view of active window
set revisions view of vw to revisions view final
set show revisions and comments of vw to true
set show insertions and deletions of vw to true
set show format changes of vw to true
return {name of d,track revisions of d,show revisions and comments of vw,show insertions and deletions of vw,count of revisions of d}
end tell
end run''',working))
