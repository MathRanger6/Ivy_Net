from pathlib import Path
import hashlib,json,re
O=Path(__file__).resolve().parent
D=O/'player_centroids_v1_20261211'
R=next(p for p in O.parents if (p/'datasets/mbb').is_dir())
B=R/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md'
note=(D/'peer_overlay_comparison.md').read_text()
marker='### 11 December 2026 — overlay peer performance and own performance'
old=B.read_bytes()
assert marker not in old.decode()
backup=D/'branch_before_peer_overlay_append.md';assert not backup.exists()
backup.write_bytes(old)
prefix='../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/player_centroids_v1_20261211/'
addition=note.replace('## Peer-performance versus own-performance overlay — 11 December 2026',marker)
addition=re.sub(r'\]\(([^)]+)\)',lambda m:']('+prefix+m.group(1)+')',addition)
for path in re.findall(r'\]\(([^)]+)\)',addition):assert (B.parent/path).exists()
B.write_bytes(old+addition.encode())
assert B.read_bytes().startswith(old)
readme=D/'README.md'
assert '## Peer-performance versus own-performance overlay' not in readme.read_text()
with readme.open('a') as f:f.write(note)
(D/'peer_overlay_receipt.json').write_text(json.dumps({'branch':str(B),'before_sha256':hashlib.sha256(old).hexdigest(),'after_sha256':hashlib.sha256(B.read_bytes()).hexdigest(),'centroid_sha256':hashlib.sha256((D/'player_centroids.csv.gz').read_bytes()).hexdigest(),'x':'mean_peer_ppm','y':'mean_game_ppm','xlim':[0,.7],'ylim':[0,1.4],'players_each_view':28355,'recorded_draftees_each_view':795},indent=2)+'\n')
print('Appended peer–own comparison to branch record and local guide. Earlier versions retained.')

