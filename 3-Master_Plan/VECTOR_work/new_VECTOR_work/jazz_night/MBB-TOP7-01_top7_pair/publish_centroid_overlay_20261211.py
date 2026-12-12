from pathlib import Path
import hashlib,re,json
O=Path(__file__).resolve().parent
D=O/'player_centroids_v1_20261211'
R=next(p for p in O.parents if (p/'datasets/mbb').is_dir())
B=R/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md'
old=B.read_bytes()
assert '### 11 December 2026 — overlay the player centroids' not in old.decode()
note=(D/'overlay_branch_addition.md').read_text().replace('## Overlay addition — 11 December 2026','### 11 December 2026 — overlay the player centroids',1)
prefix='../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/player_centroids_v1_20261211/'
note=re.sub(r'\]\(([^)]+)\)',lambda m:']('+prefix+m.group(1)+')',note)
backup=D/'branch_before_overlay_append.md';assert not backup.exists();backup.write_bytes(old)
B.write_bytes(old+note.encode())
assert B.read_bytes().startswith(old)
(D/'overlay_branch_receipt.json').write_text(json.dumps({'branch':str(B),'before_sha256':hashlib.sha256(old).hexdigest(),'after_sha256':hashlib.sha256(B.read_bytes()).hexdigest()},indent=2))
print('Appended overlay comparison; previous branch and separate figures preserved.')

