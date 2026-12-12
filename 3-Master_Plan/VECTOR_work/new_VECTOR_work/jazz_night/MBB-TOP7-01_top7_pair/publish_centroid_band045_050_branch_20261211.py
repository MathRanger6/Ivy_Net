from pathlib import Path
import hashlib,json,re
O=Path(__file__).resolve().parent
A=O/'player_centroids_v1_20261211'/'own_band_045_050_peer_rates_EW8_20261211'
B=Path("/Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md")
add=(A/'branch_append.md').read_bytes()
old=B.read_bytes()
if add in old:
 print('Entry already present; no duplicate appended.')
else:
 backup=A/'branch_before_band_rates.md'
 assert not backup.exists(), 'Review existing backup before another publication.'
 backup.write_bytes(old)
 for target in re.findall(rb'\]\(([^)]+)\)',add):
  assert (B.parent/target.decode()).resolve().exists(), target
 assert B.read_bytes()==old, 'Branch changed during preparation.'
 B.write_bytes(old+b'\n\n'+add)
 new=B.read_bytes()
 assert new==old+b'\n\n'+add
 sha=lambda b:hashlib.sha256(b).hexdigest()
 (A/'branch_publication_receipt.json').write_text(json.dumps({'branch':str(B),'before_sha256':sha(old),'after_sha256':sha(new),'previous_content_preserved':True,'append_sha256':sha(add),'backup':str(backup)},indent=2)+'\n')
 print('Appended current findings; verified complete prior content and all new links.')

