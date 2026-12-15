from pathlib import Path
import json,sys,subprocess,tempfile,os,shutil
doc=Path(sys.argv[1])
guide=doc.parents[1]/'notes'/'Chapter_4_Desk_Guide.md'
old,a,b=json.loads(Path('text.json').read_text())
assert Path('before.md').read_bytes()==guide.read_bytes()
out=subprocess.run(['osascript','edit.applescript',str(doc),old,a,b],text=True,capture_output=True,timeout=100)
print(out.stdout,out.stderr,flush=True)
if out.returncode:sys.exit(out.returncode)
assert Path('before.md').read_bytes()==guide.read_bytes()
with tempfile.NamedTemporaryFile(dir=guide.parent,delete=False) as f:tmp=Path(f.name)
shutil.copy2('guide.md',tmp)
os.chmod(tmp,guide.stat().st_mode & 0o777)
os.replace(tmp,guide)
assert Path('guide.md').read_bytes()==guide.read_bytes()
print('Guide verified')
