from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from copy import deepcopy
from collections import Counter
import re,sys,json,hashlib
m=Path(sys.argv[1]);f=m/'04_Model';doc=f/'drafts/Ch4_Model_Shared_Working_Draft.docx';c=f/'notes/Chapter_4_Open_Work_Checklist.md';g=c.with_name('Chapter_4_Desk_Guide.md')
Path('sources.json').write_text(json.dumps({str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in [doc,c,g]}))
with ZipFile(doc) as z:d=E.fromstring(z.read('word/document.xml'))
ns=d.nsmap
def w(s):return '{'+ns['w']+'}'+s
def xp(e,s):return e.xpath(s,namespaces=ns)
body=d.find(w('body'));rows=list(body)
def pick(s):
 found=[e for e in rows if ''.join(xp(e,'.//w:t/text()')).startswith(s)]
 assert len(found)==1,s
 return found[0]
def text(r,s):
 t=E.SubElement(r,w('t'));t.set('{http://www.w3.org/XML/1998/namespace}space','preserve');t.text=s
heading=pick('Deriving the leave-one-out');note=pick('Decision for Charles and Alex (MOD-14)');start=rows.index(heading);end=rows.index(note);block=rows[start:end]
dest=pick('Expected sorting under random assignment')
for e in block:dest.addprevious(e)
for e in rows[start-2:start]+[rows[end+1]]:
 assert all(E.QName(x).localname in ('p','pPr','pStyle') for x in e.iter())
 body.remove(e)
body.remove(note)
# Number these equations as companions to Appendix equation 4A.8, preserving the subsequent sequence.
tables=[e for e in block if e.tag==w('tbl')];assert len(tables)==3
for table,letter in zip(tables,'abc'):
 label=xp(table,'.//w:fldSimple')[0]
 assert label.get(w('instr')).strip().startswith('SEQ Equation')
 pre=label.getprevious().find(w('t'));assert pre.text=='(4.';pre.text='(4A.8'
 label.set(w('instr'),' SEQ PeerMeanDerivation '+chr(92)+'* alphabetic ')
 xp(label,'.//w:t')[0].text=letter
# Anchor at the derivation itself; the reading link identifies the surrounding numbered section.
name='Ch4PeerMeanDerivation';nid=str(1+max(map(int,xp(d,'//w:bookmarkStart/@w:id'))))
mark=E.Element(w('bookmarkStart'));mark.set(w('id'),nid);mark.set(w('name'),name)
heading.insert(1,mark);last=E.SubElement(heading,w('bookmarkEnd'));last.set(w('id'),nid)
p=pick('The leave-one-out mean describes');r=E.SubElement(p,w('r'));text(r,' ')
link=E.SubElement(p,w('hyperlink'));link.set(w('anchor'),name)
r=E.SubElement(link,w('r'));pr=E.SubElement(r,w('rPr'));style=E.SubElement(pr,w('rStyle'));style.set(w('val'),'Hyperlink')
text(r,'Appendix 4A.5');text(E.SubElement(p,w('r')),' derives this peer mean from the full-group mean and shows why excluding one player matters more in smaller groups.')
with ZipFile(doc) as src,ZipFile('ready.docx','w') as dst:
 for obj in src.infolist():dst.writestr(deepcopy(obj),E.tostring(d,encoding='UTF-8',xml_declaration=True,standalone=True) if obj.filename=='word/document.xml' else src.read(obj))
 a=E.fromstring(src.read('word/document.xml'))
 for path in ['//m:oMath','//w:drawing','//w:commentRangeStart']:
  assert Counter(E.tostring(x) for x in xp(a,path))==Counter(E.tostring(x) for x in xp(d,path))
check=c.read_text();check,n=re.subn(r'^- \[ \] \*\*MOD-14\b[^\n]+\n\n','',check,flags=re.M);assert n==1
check=check.replace('## Completed in the working draft\n','## Completed in the working draft\n\n- [x] **MOD-14 · Placement of the leave-one-out derivation.** §4.4.1 defines the peer mean and links to the full derivation in Appendix 4A.5, alongside the alternative congestion specifications.\n')
guide,n=re.subn(r'^\*\*Appendix placement under review\..*$', '**Leave-one-out derivation.** Section 4.4.1 defines the peer mean and links to Appendix 4A.5. The derivation there shows how subtracting the focal person’s performance from the group total and dividing by the remaining headcount gives the peer mean. MOD-14 is closed.',g.read_text(),flags=re.M);assert n==1
Path('guide.md').write_text(guide);Path('check.md').write_text(check)
