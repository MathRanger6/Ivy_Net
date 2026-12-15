from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from copy import deepcopy
from collections import Counter
import re,json,hashlib,itertools,sys
from datetime import datetime,timezone
m=Path(sys.argv[1]);doc=m/'drafts/Ch4_Model_Shared_Working_Draft.docx';c=m/'notes/Chapter_4_Open_Work_Checklist.md';g=c.with_name('Chapter_4_Desk_Guide.md');Path('sources.json').write_text(json.dumps({str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in (doc,c,g)}))
with ZipFile(doc) as z:d=E.fromstring(z.read('word/document.xml'))
ns=d.nsmap;w=lambda k:'{'+ns['w']+'}'+k
def xp(p,s):return p.xpath(s,namespaces=ns)
def txt(e):return ''.join(xp(e,'.//w:t[not(ancestor::w:del or ancestor::w:moveFrom)]/text()'))
body=d.find(w('body'))
def pick(s):
 a=[e for e in body if txt(e).startswith(s)];assert len(a)==1,s;return a[0]
ids=itertools.count(1+max(int(n) for n in xp(d,'//@w:id') if n.isdigit()));stamp=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def rev(k):
 n=E.Element(w(k));n.set(w('author'),'Codex');n.set(w('date'),stamp);n.set(w('id'),str(next(ids)));return n
def prop(parent,k):
 n=parent.find(w(k))
 if n is None:n=E.Element(w(k));parent.insert(0,n)
 return n
def markpara(p,k):
 pr=prop(p,'pPr');r=pr.find(w('rPr'))
 if r is None:r=E.SubElement(pr,w('rPr'))
 r.append(rev(k))
def delete_runs(p):
 for n in list(p):
  if E.QName(n).localname in ('r','oMath','oMathPara','fldSimple'):
   group=rev('del');n.addprevious(group);group.append(n)
   for t in n.iter(w('t')):t.tag=w('delText')
   for t in n.iter(w('instrText')):t.tag=w('delInstrText')
  elif n.tag==w('ins'):delete_runs(n)
  else:assert E.QName(n).localname in ('commentRangeStart','commentRangeEnd','bookmarkStart','bookmarkEnd','pPr'),E.QName(n)
def insertpara(before,s,template=None):
 p=E.Element(w('p'));before.addprevious(p)
 if template is not None:
  pr=deepcopy(template.find(w('pPr')))
  for el in pr.xpath('.//w:ins|.//w:del',namespaces=ns):el.getparent().remove(el)
  p.append(pr)
 markpara(p,'ins');group=rev('ins');p.append(group);r=E.SubElement(group,w('r'));E.SubElement(r,w('t')).text=s;return p
