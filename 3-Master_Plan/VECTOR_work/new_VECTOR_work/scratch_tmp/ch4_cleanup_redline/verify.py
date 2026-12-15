from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from collections import Counter
import sys
def load(p):
 with ZipFile(p) as z:
  assert not z.testzip()
  return E.fromstring(z.read('word/document.xml'))
def text(d,mode):
 excluded=('del','moveFrom') if mode=='accept' else ('ins','moveTo')
 return ' '.join(''.join(n.text or '' for n in p.xpath('.//*[local-name()="t" or local-name()="delText"]') if not any(E.QName(a).localname in excluded for a in n.iterancestors())) for p in d.xpath('//*[local-name()="p"]'))
d=load(sys.argv[1]); old=load('Before_cleanup.docx');new=load('After_cleanup.docx')
print(Counter(E.QName(n).localname for n in d.iter() if E.QName(n).localname in ('ins','del','moveFrom','moveTo')))
for k in ('When half the field advanced','Deriving the leave-one-out peer mean','HERE’s Stuff','In the 2015 simulation at the strongest penalty tested'):
 vals=[k in text(doc,mode) for doc,mode in ((old,'accept'),(d,'reject'),(new,'accept'),(d,'accept'))];print(k,vals);assert vals[0]==vals[1] and vals[2]==vals[3]
