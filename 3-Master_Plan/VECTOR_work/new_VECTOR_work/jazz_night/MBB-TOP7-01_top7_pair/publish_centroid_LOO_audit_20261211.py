from pathlib import Path
import re,hashlib,json
O=Path(__file__).resolve().parent;D=O/'player_centroids_v1_20261211';A=D/'LOO_construction_audit_20261211'
R=next(p for p in O.parents if (p/'datasets/mbb').is_dir())
B=R/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md'
old=B.read_bytes();marker='### 11 December 2026 — audit the LOO contribution to downward slopes'
assert marker not in old.decode()
backup=A/'branch_before_LOO_audit.md';assert not backup.exists();backup.write_bytes(old)
note=(A/'README.md').read_text()
note=note.replace('# Leave-one-out construction audit — 11 December 2026',marker,1).replace('\n## ','\n#### ').replace('\n### ','\n##### ')
prefix='../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/player_centroids_v1_20261211/LOO_construction_audit_20261211/'
note=re.sub(r'\]\(([^)]+)\)',lambda m:']('+prefix+m.group(1)+')',note)
for link in re.findall(r'\]\(([^)]+)\)',note):assert (B.parent/link).exists()
# Exact append preserves every earlier entry.
B.write_bytes(old+('\n\n'+note).encode());assert B.read_bytes().startswith(old)
with (D/'README.md').open('a') as f:f.write('\n\n## LOO construction audit — 11 December 2026\n\nAll four slopes reverse sign with the inclusive mean; an exact decomposition shows opposing shared-mean and LOO-adjustment components. This is construction sensitivity, not an identified percentage of bias or causal congestion. [Read the full audit and figures](LOO_construction_audit_20261211/README.md). All prior plots and the existing explorer remain unchanged.\n')
(A/'branch_receipt.json').write_text(json.dumps({'branch':str(B),'before_sha256':hashlib.sha256(old).hexdigest(),'after_sha256':hashlib.sha256(B.read_bytes()).hexdigest(),'backup':str(backup)},indent=2)+'\n')
print('Appended full LOO audit: motivation, exact decomposition, findings, limits and preserved outputs.')

