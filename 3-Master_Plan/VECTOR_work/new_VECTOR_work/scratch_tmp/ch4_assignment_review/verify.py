import subprocess,json
from pathlib import Path
from PIL import Image,ImageDraw
from zipfile import ZipFile
from lxml import etree as E
doc,c,g=map(Path,json.loads(Path('sources.json').read_text()))
out=doc.parents[1]/'print'
assert len(list(out.glob("*.pdf")))>=5
for p in sorted(out.glob("*.pdf")):
 s=subprocess.check_output(['pdftotext','-layout',str(p),'-']).decode()
 pages=s.rstrip('\f').split('\f')
 print(p.name,len(pages),min(map(len,pages)),len(s),s[:60],s[-70:])
 assert not any(x in s for x in ('Error: Reference source','Error! Reference','Error! Bookmark','�'))
 if 'Reading_Copy' in p.name:
  print('step 3 on',[(i+1,'Figure 4-6.' in a) for i,a in enumerate(pages) if 'At step 3' in a])
  print('match',s==Path('clean2.txt').read_text())
  assert 'MOD-10' not in s and '76.9%' in s and 'Observed rosters already' not in s
  continue
 n=len(pages);subprocess.run(['pdftoppm','-scale-to','330','-png',str(p),'docpage'],check=True)
 contact=Image.new('RGB',(260*min(n,6),345*((n+5)//6)),'#cccccc')
 for i,img in enumerate(sorted(Path('.').glob('docpage-*.png'),key=lambda f:int(f.stem.split('-')[-1]))):
  with Image.open(img) as a:contact.paste(a,((i%6)*260,(i//6)*345))
  img.unlink()
 contact.thumbnail((1300,1350));contact.save(p.stem+'.jpg',quality=88)
with ZipFile(doc) as z:
 d=E.fromstring(z.read('word/document.xml'));ns=d.nsmap
 assert E.fromstring(z.read('word/settings.xml')).find('{'+ns['w']+'}trackRevisions') is not None
 print('tracking on, total insertions/deletions',*(len(d.xpath('//w:'+x,namespaces=ns)) for x in ['ins','del']))
print('source checks',[(q.name,q.read_bytes()==Path(name).read_bytes()) for q,name in [(doc,'ready.docx'),(c,'check.md'),(g,'guide.md')]])
