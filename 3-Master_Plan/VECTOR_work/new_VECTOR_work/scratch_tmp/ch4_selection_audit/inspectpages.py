from PIL import Image,ImageChops
import subprocess
from pathlib import Path
for a,b,s in [('current','clean','preview'),('markup','tracked','ready')]:
 pages=subprocess.check_output(['pdftotext','-layout',a+'/'+s+'.pdf','-']).decode().split('\f')
 print(a,len(pages)-1,'errors',sum('Error: Reference' in p for p in pages),'old sentence pages',[i+1 for i,p in enumerate(pages) if 'Appendix 4A explains' in p])
 different=[]
 for i,p in enumerate(pages,1):
  if not p.strip():continue
  f=Path(a)/f'page-{i}.png'
  img=Image.open(f).convert('RGB')
  other=Path(b)/f.name
  if other.exists() and ImageChops.difference(img,Image.open(other).convert('RGB')).getbbox():different.append(i)
  if 'Among the 615' in p or 'Appendix 4A explains' in p or '4A.1 The intended' in p:
   print('page',i, p[:100],p[-100:])
   img.thumbnail((660,840));img.save(a+str(i)+'.jpg',quality=89)
 print('pages differing from staged',different)
