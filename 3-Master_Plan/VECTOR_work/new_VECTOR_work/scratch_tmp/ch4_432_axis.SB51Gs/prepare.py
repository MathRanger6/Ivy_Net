from zipfile import ZipFile
from pathlib import Path
from lxml import etree as E
from copy import deepcopy
from PIL import Image,ImageChops
import sys
doc=Path(sys.argv[1])
assert doc.read_bytes()==Path('before.docx').read_bytes(),'Source changed'
with ZipFile('before.docx') as z:
 d=E.fromstring(z.read('word/document.xml'))
 ns=dict(d.nsmap,a='http://schemas.openxmlformats.org/drawingml/2006/main')
 keys=d.xpath('//w:ins/w:r/w:drawing[.//wp:docPr[@name="Selection uncertainty on fixed scoring rates"]]//a:blip/@r:embed',namespaces=ns)
 assert len(keys)==1
 assert len(d.xpath('//a:blip[@r:embed=$x]',namespaces=ns,x=keys[0]))==1
 target='word/'+next(x.get('Target') for x in E.fromstring(z.read('word/_rels/document.xml.rels')) if x.get('Id')==keys[0])
 assert z.read(target)==Path('../ch4_jn03_insert/figure.png').read_bytes()
 a,b=[Image.open(i).convert('RGB') for i in ('../ch4_jn03_insert/figure.png','figure.png')]
 bbox=ImageChops.difference(a,b).getbbox()
 assert a.size==b.size and bbox[1]>1010 and bbox[3]<1060
 with ZipFile('ready.docx','w') as out:
  for e in z.infolist():out.writestr(deepcopy(e),Path('figure.png').read_bytes() if e.filename==target else z.read(e))
 with ZipFile('ready.docx') as out:
  assert out.testzip()==None and out.namelist()==z.namelist()
  changed=[n for n in out.namelist() if out.read(n)!=z.read(n)]
  assert changed==[target]
  print('Only changed part:',changed,'pixel bounds',bbox)
