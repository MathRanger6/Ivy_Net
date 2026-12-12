from pathlib import Path
import re,os
A=Path(__file__).resolve().parent
B=Path("/Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/3-Master_Plan/Branch_Documents/MBB-PCA-01_player_profiles.md")
for doc in (B,A.parent/'README.md'):
    note=(A/'README.md').read_text()
    for link in re.findall(r'\]\(([^)]+)\)',note):
        assert (A/link).is_file()
        note=note.replace(']('+link+')',']('+os.path.relpath(A/link,doc.parent)+')')
    old=doc.read_bytes()
    assert note.splitlines()[0].encode() not in old
    with doc.open('ab') as fp:fp.write(('\n\n'+note).encode())
    assert doc.read_bytes()==old+('\n\n'+note).encode()
print('Verified both records and embedded image paths.')

