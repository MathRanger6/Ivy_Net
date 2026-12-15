from pathlib import Path
import sys,shutil,os,tempfile
m=Path(sys.argv[1]).parent
a=m/'03_Data_and_Empirics/notes/Chapter_3_Open_Work_Checklist.md'
b=m/'04_Model/notes/Chapter_4_Open_Work_Checklist.md'
edits=[
(a,'MBB-04','''  - [ ] **Only if we adopt a game-level measure.** Revisit the performance and teammate definitions in Chapters 3 and 4 together. The current comparison uses total points divided by total minutes on the retained team in the player’s final eligible observed season. A simple average of game scoring rates gives each game equal weight. Specify the game weights, time window and standardization group before switching. See [MOD-12 in the Chapter 4 checklist](../../04_Model/notes/Chapter_4_Open_Work_Checklist.md).'''),
(b,'MOD-12','''  - [ ] **Only if game-level scoring becomes the standard (Chapter 3, MBB-04).** In §4.3.2, “points per minute, standardized within season” currently means total points divided by total minutes for each eligible player–team–season, standardized against that season’s eligible records. The comparison uses each player’s final eligible observed season. If this changes, state how games are weighted and when scores are standardized. Recheck the [Chapter 3 basketball methods](../../03_Data_and_Empirics/notes/Chapter_3_Open_Work_Checklist.md), peer definitions, model inputs, figures, captions and findings. Rerun affected comparisons before changing what they claim to measure. Keep historical figures labeled with the method actually used.''')]
for p,k,line in edits:
 s=p.read_text()
 assert s.count('- [ ] **'+k)==1 and line not in s
 pos=s.index('- [ ] **'+k)
 assert 'Future paper' in s[s.rfind('\n## ',0,pos):pos]
 end=s.index('\n',pos)
 t=s[:end]+'\n'+line+s[end:]
 shutil.copy2(p,'before_'+p.name)
 Path('after_'+p.name).write_text(t)
if len(sys.argv)>2:
 for p,k,line in edits:
  assert p.read_bytes()==Path('before_'+p.name).read_bytes()
  with tempfile.NamedTemporaryFile(dir=p.parent,delete=False) as f:
   f.write(Path('after_'+p.name).read_bytes())
  os.chmod(f.name,p.stat().st_mode & 0o777)
  os.replace(f.name,p)
  assert p.read_bytes()==Path('after_'+p.name).read_bytes() and p.read_text().count(line)==1
  print('Verified',k,p.name)
