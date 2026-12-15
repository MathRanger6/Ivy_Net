from zipfile import ZipFile
from lxml import etree as E
from pathlib import Path
import re,hashlib,sys,io
from PIL import Image
doc=Path(sys.argv[1])
z=ZipFile(doc);d=E.fromstring(z.read('word/document.xml'));ns=d.nsmap;ns['a']='http://schemas.openxmlformats.org/drawingml/2006/main'
body=d.find('w:body',ns)
rel={x.get('Id'):x.get('Target') for x in E.fromstring(z.read('word/_rels/document.xml.rels'))}
def xp(e,s):return e.xpath(s,namespaces=ns)
def txt(e):return ''.join(xp(e,'.//*[self::w:t or self::m:t][not(ancestor::w:del or ancestor::w:moveFrom)]/text()'))
def sha(b):return hashlib.sha256(b).hexdigest()
if __name__=='__main__':
 for i,e in enumerate(body):
  if 'Appendix 4A explains' in txt(e):print(i,re.sub(' xmlns:[^=]+="[^"]+"','',E.tostring(e,encoding='unicode')))
  for k in xp(e,'.//a:blip[not(ancestor::w:del or ancestor::w:moveFrom)]/@r:embed'):
   fn='word/'+rel[k];data=z.read(fn);img=Image.open(io.BytesIO(data));print(i,fn,sha(data)[:10],img.size,txt(body[i+1])[:360])
