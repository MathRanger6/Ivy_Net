from pathlib import Path
import hashlib,json,os,subprocess,shutil,tempfile
from zipfile import ZipFile
expected=json.loads(Path('sources.json').read_text())
doc,check,guide=map(Path,expected)
overview=doc.parents[2]/'00_Project_wide/Dissertation_Desk_Guide.md'
expected[str(overview)]=Path('overview.sha').read_text()
paths=[doc,check,guide,overview]
extra=[(Path('Ch4_to_Ch5_Assignment_Math.md'),check.parent/'Ch4_to_Ch5_Assignment_Math.md'),(Path('update_ch4_pdfs.sh'),doc.parents[3]/'scripts/update_ch4_pdfs.sh')]
for f,target in extra:assert not target.exists() or target.read_bytes()==f.read_bytes(),target
assert ZipFile('ready.docx').testzip() is None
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
for p in paths:
    backup=Path('before_'+p.name)
    if not backup.exists():shutil.copy2(p,backup)
    assert digest(backup)==digest(p)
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
    archive=doc.parents[1]/"backups/20261214_Ch4_Model_before_assignment_revision.docx"
    if not archive.exists():shutil.copy2(doc,archive)
    assert digest(archive)==digest(doc)
    for f,target in extra:
        replace(f,target)
        assert digest(f)==digest(target)
    replace(Path("overview.md"),overview)
    assert digest(overview)==digest(Path("overview.md"))
    replace(Path("ready.docx"),doc)
    replace(Path("check.md"),check)
    replace(Path("guide.md"),guide)
    assert doc.read_bytes()==Path('ready.docx').read_bytes() and check.read_bytes()==Path('check.md').read_bytes() and guide.read_bytes()==Path('guide.md').read_bytes()
finally:
    if was_open=="yes": restore_open(doc)
print("Verified staged edits installed in Chapter 4 and overview. Word reopened:",was_open)
