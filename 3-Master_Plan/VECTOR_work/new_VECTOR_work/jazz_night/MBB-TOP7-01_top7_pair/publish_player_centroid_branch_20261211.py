from pathlib import Path
import hashlib,json
OUT=Path(__file__).resolve().parent
ROOT=next(p for p in OUT.parents if (p/'datasets/mbb').is_dir())
BRANCH=ROOT/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md'
DEST=OUT/'player_centroids_v1_20261211'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
if __name__=='__main__':
 old=BRANCH.read_bytes()
 expected=json.loads((DEST/'branch_precheck.json').read_text())
 assert hashlib.sha256(old).hexdigest()==expected['sha256'],'Branch changed; review before publication.'
 marker='### 11 December 2026 — one player, one centroid of game experience'
 assert marker not in old.decode()
 backup=DEST/'branch_before_centroid_append.md'
 assert not backup.exists()
 backup.write_bytes(old)
 relative='../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/player_centroids_v1_20261211/'
 detail=(DEST/'README.md').read_text()
 # Append the complete motivation and accounting to the running branch, not only a pointer.
 import re
 detail=detail.split('\n',1)[1]
 detail=re.sub(r'\]\(([^)]+)\)',lambda m:']('+relative+m.group(1)+')',detail)
 detail=detail.replace('\n## ','\n#### ').replace('\n### ','\n##### ')
 append='\n\n'+marker+'\n'+detail
 first,rest=old.decode().replace('**Latest exploration update — 11 December 2026:**','**Previous exploration update — 11 December 2026:**',1).split('\n',1)
 notice='\n\n**Latest exploration update — 11 December 2026:** Added one centroid per player across all eligible games and final eligible season. The new final entry records Charles’s motivation, equal-game weighting, unchanged 28,355-player cohort, separate draft groups, findings, limitations, player lookup and preserved game-level evidence.\n'
 BRANCH.write_text(first+notice+rest+append)
 for link in re.findall(r'\]\(([^)]+)\)',append):
  assert (BRANCH.parent/link).exists(),link
 (DEST/'branch_receipt.json').write_text(json.dumps(dict(branch=str(BRANCH),before=expected['sha256'],after=sha(BRANCH),backup=str(backup)),indent=2)+'\n')
 print('Appended full centroid motivation, methods, findings, and outputs. Prior record backed up; all links verified.')

