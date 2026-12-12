from pathlib import Path
import re,json,hashlib
P=Path(__file__).resolve().parent;A=P/'high_rate_low_minutes_peers_20261211'
B=Path("/Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/3-Master_Plan/Branch_Documents/MBB-PCA-01_player_profiles.md")
base=(A/'README.md').read_text();prepared=[]
for path,prefix in [(B,'../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/high_rate_low_minutes_peers_20261211/'),(P/'README.md','high_rate_low_minutes_peers_20261211/')]:
 old=path.read_text();assert base.splitlines()[0] not in old
 def link(m):
  target=m.group(1);assert (A/target).is_file();return ']('+prefix+target+')'
 add=re.sub(r'\]\(([^)]+)\)',link,base)
 prepared.append((path,old,old+'\n\n'+add))
receipt=[]
for path,old,new in prepared:
 assert path.read_text()==old
 backup=A/('branch_before_peer_comparison.md' if path==B else 'README_before_peer_comparison.md')
 with backup.open('x') as f:f.write(old)
 path.write_text(new);assert path.read_text()==new and new.startswith(old)
 for target in re.findall(r'!\[[^\]]*\]\(([^)]+)\)',new):assert (path.parent/target).resolve().is_file()
 receipt.append({'path':str(path),'previous_content_preserved':True,'backup':str(backup),'sha256':hashlib.sha256(new.encode()).hexdigest()})
(A/'publication_receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('Peer-environment findings appended, figure embedded, old content preserved, links verified.')

