from PIL import Image,ImageChops
from pathlib import Path
import math,subprocess
for folder,pdf in [('clean','preview'),('tracked','ready')]:
 q=Path(folder)
 pages=subprocess.check_output(['pdftotext','-layout',q/(pdf+'.pdf'),'-']).decode().strip().split('\f')
 print(folder,len(pages),[(s,[n+1 for n,p in enumerate(pages) if s in p]) for s in ['Selection by scoring rate with and','An important limitation','4.4 Introducing','Error: Reference']])
 files=sorted(q.glob('page-*.png'),key=lambda p:int(p.stem.split('-')[-1]))
 assert len(files)==len(pages)
 comp=Image.new('RGB',(1000,math.ceil(len(files)/10)*134),'#dddddd')
 changed=[]
 for n,f in enumerate(files,1):
  im=Image.open(f).convert('RGB')
  orig=Path('/Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/3-Master_Plan/VECTOR_work/new_VECTOR_work/scratch_tmp/ch4_432_axis.SB51Gs')/folder/f.name
  if not orig.exists() or orig.read_bytes()!=f.read_bytes() and ImageChops.difference(im,Image.open(orig).convert('RGB')).getbbox():changed.append(n)
  box=im.convert('L').point(lambda v: 255 if v<185 else 0).getbbox()
  if not box or min(box[0],box[1],im.width-box[2],im.height-box[3])<12:print('check edge',f.name,box)
  if n in [8,9]:
   img=im.copy();img.thumbnail((820,1050));img.save(folder+str(n)+'.png')
  im.thumbnail((99,130));comp.paste(im,((n-1)%10*100,(n-1)//10*134))
 print('pages with differences',changed)
 comp.save(folder+'.jpg',quality=88)
