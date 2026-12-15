from pathlib import Path
import hashlib,json,os,subprocess,shutil,tempfile
from zipfile import ZipFile
expected=json.loads(Path('sources.json').read_text())
doc,check,guide,overview=map(Path,expected)
paths=[doc,check,guide,overview]
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def check_sources():
    assert all(digest(p)==expected[str(p)] for p in paths), "Source changed since inspection"
def word(script,*args):
    return subprocess.run(["osascript","-e",script,*args],check=True,text=True,stdout=subprocess.PIPE,timeout=90).stdout.strip()
def restore_open(p):
    word('on run argv\ntell application "Microsoft Word" to open file name (item 1 of argv)\nend run',str(p))
def replace(source,target):
    temp=tempfile.NamedTemporaryFile(dir=target.parent,suffix=target.suffix,delete=False)
    temp.close()
    try:
        shutil.copy2(source,temp.name)
        os.replace(temp.name,target)
    finally:
        Path(temp.name).unlink(missing_ok=True)
check_sources()
for p in paths: shutil.copy2(p,"before_"+p.name)
was_open=word('''on run argv
set expectedPath to item 1 of argv
set expectedName to item 2 of argv
tell application "Microsoft Word"
if not (exists document expectedName) then return "no"
set d to document expectedName
set actualPath to full name of d as text
if (POSIX path of (actualPath as alias)) is not expectedPath then error "Different Word document path"
if not (saved of d) then error "Open draft has unsaved edits"
close d saving no
return "yes"
end tell
end run''',str(doc),doc.name)
try:
    check_sources()
    replace(Path("ready.docx"),doc)
    replace(Path("check.md"),check)
    replace(Path("guide.md"),guide)
    replace(Path('overview.md'), overview)
    assert overview.read_bytes()==Path('overview.md').read_bytes()
    assert doc.read_bytes()==Path('ready.docx').read_bytes() and check.read_bytes()==Path('check.md').read_bytes() and guide.read_bytes()==Path('guide.md').read_bytes()
finally:
    if was_open=="yes": restore_open(doc)
print("Verified staged edits installed in four targets. Word reopened:",was_open)
