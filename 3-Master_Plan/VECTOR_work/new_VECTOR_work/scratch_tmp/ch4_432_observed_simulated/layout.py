from pathlib import Path
from PIL import Image, ImageChops
import subprocess,math
for folder,pdf,base in [('clean','preview','current'),('tracked','ready','markup')]:
 q=Path(folder)
 pages=subprocess.check_output(['pdftotext','-layout',q/(pdf+'.pdf'),'-']).decode().strip().split('\f')
 print(folder, len(pages),[(key,[i+1 for i,p in enumerate(pages) if key in p]) for key in ['Having established how','For this comparison, we return','We now conduct a hypothetical','Among the 615','Selection by scoring rate','At a temperature of 0.7','Error: Reference','4.4 Introducing']])
 files=sorted(q.glob('page-*.png'),key=lambda p:int(p.stem.split('-')[-1]))
 composite=Image.new('RGB',(1000,math.ceil(len(files)/10)*134),'#dddddd')
 unchanged=[]
 for n,f in enumerate(files):
  im=Image.open(f).convert('RGB')
  x=Path('../ch4_selection_audit')/base/f.name
  if x.exists() and ImageChops.difference(im,Image.open(x).convert('RGB')).getbbox() is None:unchanged.append(n+1)
  box=im.convert('L').point(lambda v: 255 if v<185 else 0).getbbox()
  if not box or min(box[0],box[1],im.width-box[2],im.height-box[3])<12:print('check edge',f.name,box)
  if n+1 in [6,7,8]:
   small=im.copy();small.thumbnail((670,870));small.save(folder+str(n+1)+'.jpg',quality=92)
  im.thumbnail((99,130));composite.paste(im,(n%10*100,n//10*134))
 composite.save(folder+'.jpg',quality=82)
 print('unchanged pages',len(unchanged))
