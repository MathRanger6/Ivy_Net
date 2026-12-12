from pathlib import Path
import re,hashlib,json
O=Path(__file__).resolve().parent;D=O/'player_centroids_v1_20261211';A=D/'own_band_choice_20261211'
R=next(p for p in O.parents if (p/'datasets/mbb').is_dir())
B=R/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md'
old=B.read_bytes();marker='### 11 December 2026 — choose a narrow centroid own-performance band'
assert marker not in old.decode()
backup=A/'branch_before_band_recommendation.md';assert not backup.exists();backup.write_bytes(old)
note=(A/'README.md').read_text().replace('# Starting own-performance band for centroid draft-rate comparisons — 11 December 2026',marker,1).replace('\n## ','\n#### ')
prefix='../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/player_centroids_v1_20261211/own_band_choice_20261211/'
note=re.sub(r'\]\(([^)]+)\)',lambda m:']('+prefix+m.group(1)+')',note)
for p in re.findall(r'\]\(([^)]+)\)',note):assert (B.parent/p).exists()
B.write_bytes(old+('\n\n'+note).encode());assert B.read_bytes().startswith(old)
with (D/'README.md').open('a') as f:f.write('\n\n## Starting band recommendation — 11 December 2026\n\nRecommend 0.45 ≤ mean game PPM < 0.50, final season primary: 1,929 players and 164 recorded draftees. Same all-season interval: 1,298 and 137. Counts and peer support were inspected before any peer-specific draft-rate curve. [Full rationale, candidates and caveats](own_band_choice_20261211/README.md).\n')
(A/'branch_receipt.json').write_text(json.dumps({'branch':str(B),'before_sha256':hashlib.sha256(old).hexdigest(),'after_sha256':hashlib.sha256(B.read_bytes()).hexdigest()},indent=2)+'\n')
print('Recorded recommended band, rationale, all candidate counts, peer support and membership caveat.')

