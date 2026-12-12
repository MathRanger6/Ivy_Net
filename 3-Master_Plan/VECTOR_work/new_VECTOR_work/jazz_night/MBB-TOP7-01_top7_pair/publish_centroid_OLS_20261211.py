from pathlib import Path
import re,hashlib,json
O=Path(__file__).resolve().parent;D=O/'player_centroids_v1_20261211'
R=next(p for p in O.parents if (p/'datasets/mbb').is_dir())
B=R/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md'
old=B.read_bytes();marker='### 11 December 2026 — dotted OLS fits for peer–own centroids'
assert marker not in old.decode()
backup=D/'branch_before_OLS_append.md';assert not backup.exists();backup.write_bytes(old)
note=(D/'OLS_comparison.md').read_text()
addition=note.replace('## Dotted OLS fits for peer–own centroids — 11 December 2026',marker)
prefix='../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/player_centroids_v1_20261211/'
addition=re.sub(r'\]\(([^)]+)\)',lambda m:']('+prefix+m.group(1)+')',addition)
for link in re.findall(r'\]\(([^)]+)\)',addition):assert (B.parent/link).exists()
B.write_bytes(old+addition.encode());assert B.read_bytes().startswith(old)
with (D/'README.md').open('a') as f:f.write(note)
(D/'OLS_branch_receipt.json').write_text(json.dumps({'before_sha256':hashlib.sha256(old).hexdigest(),'after_sha256':hashlib.sha256(B.read_bytes()).hexdigest(),'branch':str(B)},indent=2))
print('Documented OLS definition, coefficients, interpretation, and preserved versions in branch record.')

