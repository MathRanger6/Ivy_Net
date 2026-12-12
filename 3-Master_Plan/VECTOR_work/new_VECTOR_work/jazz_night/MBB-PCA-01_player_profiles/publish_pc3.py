from pathlib import Path
import json,re,hashlib
P=Path(__file__).resolve().parent;A=P/'PC3_followup_20261211'
B=Path("/Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/3-Master_Plan/Branch_Documents/MBB-PCA-01_player_profiles.md")
base=(A/'README.md').read_text()
plans=[]
for path,prefix in [(B,'../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/PC3_followup_20261211/'),(P/'README.md','PC3_followup_20261211/')]:
 old=path.read_text()
 def link(m):
  target=m.group(1);assert (A/target).is_file(),target
  return ']('+prefix+target+')'
 add=re.sub(r'\]\(([^)]+)\)',link,base)
 assert base.splitlines()[0] not in old,'Already appended'
 plans.append((path,old,old+'\n\n'+add))
receipt=[]
for path,old,new in plans:
 assert path.read_text()==old,'Concurrent edit'
 backup=A/('branch_before_PC3.md' if path==B else 'README_before_PC3.md')
 with backup.open('x') as f:f.write(old)
 path.write_text(new)
 assert path.read_text().startswith(old) and path.read_text()==new
 for target in re.findall(r'!\[[^\]]*\]\(([^)]+)\)',new):
  assert (path.parent/target).resolve().is_file()
 receipt.append({'path':str(path),'sha256':hashlib.sha256(new.encode()).hexdigest(),'previous_text_preserved':True,'new_embedded_figures':2,'backup':str(backup)})
(A/'publication_receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('Appended PC3 findings and embedded both plots; earlier branch text and all image links verified.')

