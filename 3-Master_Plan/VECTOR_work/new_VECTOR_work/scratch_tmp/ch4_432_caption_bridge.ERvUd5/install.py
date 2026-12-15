from pathlib import Path
import sys,subprocess,tempfile,os,shutil
from zipfile import ZipFile
doc=Path(sys.argv[1]);ready=Path('ready.docx')
def check():
 assert doc.read_bytes()==Path('before.docx').read_bytes(),"Draft has changed. Restage before proceeding."
assert ZipFile(ready).testzip() is None
def word(s):
 return subprocess.run(["osascript","-e","on run argv\nset expectedPath to item 1 of argv\nset expectedName to item 2 of argv\ntell application \"Microsoft Word\"\n"+s+"\nend tell\nend run",str(doc),doc.name],check=True,text=True,stdout=subprocess.PIPE,timeout=90).stdout.strip()
check()
a=doc.parents[1]/'backups/20261215_Ch4_Model_before_4_3_2_caption_and_transition.docx'
if not a.exists():shutil.copy2(doc,a)
assert doc.read_bytes()==a.read_bytes()
open_before=word('''if not (exists document expectedName) then return "no"
set d to document expectedName
set actualPath to full name of d as text
if (POSIX path of (actualPath as alias)) is not expectedPath then error "Different Word document path"
if not (saved of d) then error "Open draft has unsaved edits"
close d saving no
return "yes"''')
try:
 check()
 with tempfile.NamedTemporaryFile(dir=doc.parent,suffix='.docx',delete=False) as t:
  t.write(ready.read_bytes())
 check()
 os.chmod(t.name, doc.stat().st_mode & 0o777)
 os.replace(t.name,doc)
 assert ready.read_bytes()==doc.read_bytes()
finally:
 if open_before=='yes':
  print(word('''open file name expectedPath
set d to document expectedName
return (name of d as text) & " tracking " & (track revisions of d as text)'''))
print('verified',doc)
