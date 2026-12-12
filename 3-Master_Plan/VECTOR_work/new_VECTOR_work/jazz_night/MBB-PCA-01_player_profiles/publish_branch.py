from pathlib import Path
import re,json,hashlib
P=Path(__file__).resolve().parent
B=Path("/Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/3-Master_Plan/Branch_Documents/MBB-PCA-01_player_profiles.md")
assert not B.exists(), 'Never overwrite an existing branch.'
text=(P/'README.md').read_text()
prefix='../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/'
def link(m):
 target=m.group(1)
 if target.startswith('https://'):return m.group(0)
 assert (P/target).is_file(),target
 return ']('+prefix+target+')'
text=re.sub(r'\]\(([^)]+)\)',link,text)
with B.open('x') as f:f.write(text)
assert B.read_text()==text
(P/'branch_publication_receipt.json').write_text(json.dumps({'branch':str(B),'sha256':hashlib.sha256(B.read_bytes()).hexdigest(),'new_branch':True,'older_branch_unchanged':True},indent=2)+'\n')
print('Created and verified new PCA branch with all artifact links.')

