from pathlib import Path
from PIL import Image,ImageChops
import math,subprocess
for folder,pdf in [('clean','preview'),('tracked','ready')]:
 q=Path(folder)
 pages=subprocess.check_output(['pdftotext','-layout',q/(pdf+'.pdf'),'-']).decode().strip().split('\f')
 nums=[i+1 for i,p in enumerate(pages) if 'Selection by scoring rate with and without uncertainty' in p]
 print(folder,len(pages),'chart',nums)
 assert len(nums)==1
 files=sorted(q.glob('page-*.png'),key=lambda p:int(p.stem.split('-')[-1]))
 assert len(files)==len(pages)
 composite=Image.new('RGB',(1000,math.ceil(len(files)/10)*134),'#dddddd')
 for n,f in enumerate(files):
  im=Image.open(f).convert('RGB')
  if folder=='clean':
   orig=Path('/Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/3-Master_Plan/VECTOR_work/new_VECTOR_work/scratch_tmp/ch4_432_readthrough.iNFmtB')/'clean'/f.name
   if orig.exists():
    bb=ImageChops.difference(im, Image.open(orig).convert('RGB')).getbbox()
    if bb:print('change from previous review',f.name,bb)
  if n+1==nums[0]:
   im.save(folder+'_chart.png')
  box=im.convert('L').point(lambda v: 255 if v<185 else 0).getbbox()
  if not box or min(box[0],box[1],im.width-box[2],im.height-box[3])<12:print('check edge',f.name,box)
  im.thumbnail((99,130));composite.paste(im,(n%10*100,n//10*134))
 composite.save(folder+'.jpg',quality=86)
