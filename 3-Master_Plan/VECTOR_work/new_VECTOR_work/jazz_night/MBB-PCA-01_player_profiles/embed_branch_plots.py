from pathlib import Path
import hashlib,json,re
P=Path(__file__).resolve().parent
B=Path("/Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/3-Master_Plan/Branch_Documents/MBB-PCA-01_player_profiles.md")
items=[
('## What the unlabelled analysis showed','PCA_unlabelled_all_pairs.png','Unlabelled player profiles in all three component-pair projections. Each row is a separate season-view fit; all players remain.'),
('The coefficients are similar across the two views.','PCA_component_weights.png','Component weights and variance shares. Coefficients describe combinations of standardized inputs, not effects on drafting.'),
('## What happened when draft labels were revealed','PCA_draft_status_overlay.png','Draft status revealed after fitting: orange rings identify recorded draftees; blue points identify players without a recorded draft by 2025.'),
('## Interpretation and decisions','PCA_draft_status_reveal_normalized.png','Separate outcome-group distributions, normalized to 100% within each group. Color is the percentage of the group in each cell, not the probability of drafting.')
]
prepared=[]
for path,prefix in [(B,'../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/'),(P/'README.md','')]:
 old=path.read_text();new=old
 for anchor,filename,caption in items:
  assert (P/filename).is_file()
  embed=f'![{filename.removesuffix(".png").replace("_"," ")}]({prefix}{filename})\n\n*{caption}*\n\n'
  assert embed not in new, 'Already embedded'
  assert new.count(anchor)==1
  if anchor in ['## What the unlabelled analysis showed','## What happened when draft labels were revealed']:
   new=new.replace(anchor+'\n\n',anchor+'\n\n'+embed,1)
  else:new=new.replace(anchor,embed+anchor,1)
 for target in re.findall(r'!\[[^\]]*\]\(([^)]+)\)',new):
  assert (path.parent/target).resolve().is_file(),target
 prepared.append((path,old,new))
receipt=[]
for path,old,new in prepared:
 assert path.read_text()==old,'Concurrent edit'
 backup=P/('branch_before_embedded_plots.md' if path==B else 'README_before_embedded_plots.md')
 with backup.open('x') as f:f.write(old)
 path.write_text(new)
 assert path.read_text()==new
 receipt.append({'file':str(path),'backup':str(backup),'embedded_images':4,'sha256':hashlib.sha256(new.encode()).hexdigest()})
(P/'embedded_plots_receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('Embedded and verified all four figures in the branch record and its local companion. Analysis unchanged.')

