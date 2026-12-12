from pathlib import Path
import hashlib, re, json
OUT=Path(__file__).resolve().parent
ROOT=next(p for p in OUT.parents if (p/'datasets/mbb').is_dir())
branch=ROOT/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md'
canvas=Path('/Users/charleslevine/.cursor/projects/Users-charleslevine-Library-CloudStorage-Dropbox-1-Documents-00-Dissertation-0-Next-Chapter-Code-and-Data-New-SQL-and-PY-Code-Cursor-Workspace-PDE/canvases/MBB-game-opportunity-peer-explorer.canvas.tsx')
manifest=json.loads((OUT/'game3d_publication_precheck.json').read_text())
old=branch.read_bytes()
assert hashlib.sha256(old).hexdigest()==manifest['branch_before_sha256'],'Branch changed since preparation; reread before updating.'
addition=(OUT/'game3d_motivation_and_findings_append_20261211.md').read_text()
marker='### 11 December 2026 — from season averages to games: opportunity, performance and peer context'
assert marker not in old.decode()
addition=re.sub(r'\]\(([^)]+)\)',lambda m:'](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/'+m.group(1)+')',addition)
addition+='\n[Open the rotatable game-level explorer](<'+str(canvas)+'>). Its controls change only the display, not the saved analysis.\n'
backup=OUT/'MBB-TOP7-01_before_game_level_motivation_and_plots_20261211.md'
assert not backup.exists()
backup.write_bytes(old)
body=old.decode().replace('**Latest exploration update — 11 December 2026:**','**Previous exploration update — 11 December 2026:**',1)
first,rest=body.split('\n',1)
latest='\n\n**Latest exploration update — 11 December 2026:** Game-level 3D and companion views are built. The new final section records the motivating scarcity-of-distinction question, productive brief appearances, specialist-role hypothesis, why game timing adds information, the exact same-game LOO definition, and what the plots do and do not establish. Low-minute players and all earlier figures remain preserved; no final-season rule or formal roster-pressure model has been adopted.\n'
canvas.write_bytes((OUT/'MBB-game-opportunity-peer-explorer.canvas.tsx').read_bytes())
branch.write_text(first+latest+rest+'\n'+addition)
assert marker in branch.read_text() and canvas.stat().st_size>100000
for p in re.findall(r'\]\(([^)]+)\)',addition):
    target=Path(p.strip('<>')) if p.startswith('<') else branch.parent/p
    assert target.exists(),str(target)
manifest.update(branch_after_sha256=hashlib.sha256(branch.read_bytes()).hexdigest(),canvas=str(canvas),backup=str(backup))
(OUT/'game3d_publication_receipt.json').write_text(json.dumps(manifest,indent=2)+'\n')
print('Updated branch record, preserved prior record, and installed self-contained explorer. All new document links verified.')
