from PIL import Image,ImageDraw
from pathlib import Path
import sys,math
for folder in sys.argv[1:]:
 imgs=sorted(Path(folder).glob('page-*.png'),key=lambda f:int(f.stem.split('-')[-1]))
 print(folder,len(imgs))
 out=Image.new('RGB',(150*10,210*math.ceil(len(imgs)/10)), '#aaaaaa')
 for i,f in enumerate(imgs):
  p=Image.open(f).convert('RGB')
  box=p.convert('L').point(lambda v: 255 if v<200 else 0).getbbox()
  if not box or min(box[0],box[1],p.width-box[2],p.height-box[3])<12:print('check',f,box)
  if folder.startswith('clean') and i+1 in [31,32,33,34]:
   p2=p.copy();p2.thumbnail((690,900));p2.save(str(i+1)+'.png')
  p.thumbnail((148,204));out.paste(p,(i%10*150,i//10*210))
 out.save(folder+'.jpg',quality=84)
