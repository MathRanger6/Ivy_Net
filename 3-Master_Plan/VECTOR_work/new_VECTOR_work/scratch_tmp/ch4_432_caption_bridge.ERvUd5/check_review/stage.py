from datetime import datetime, timezone
from itertools import count
from copy import deepcopy
from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
import sys,json,secrets
assert Path(sys.argv[1]).read_bytes()==Path('before.docx').read_bytes()
key='word/document.xml'
with ZipFile('before.docx') as z:
 d=E.fromstring(z.read(key)); ns=d.nsmap
 assert E.fromstring(z.read('word/settings.xml')).find('w:trackRevisions',ns) is not None
w=lambda name:'{'+ns['w']+'}'+name
xp=lambda p,q:p.xpath(q,namespaces=ns)
txt=lambda p:''.join(xp(p,'.//w:t[not(ancestor::w:del or ancestor::w:moveFrom)]/text()'))
ps=xp(d,'w:body/w:p')
idx=next(i for i,p in enumerate(ps) if txt(p).startswith('Selection by scoring rate with and without uncertainty.'))
cap,old,heading=ps[idx:idx+3]
assert txt(old).startswith('At a temperature of 0.7, the two highest scoring groups') and txt(heading)=='Introducing local competitive congestion'
assert len(xp(ps[idx-1],'.//w:drawing'))==1
assert all(len(xp(p,'w:ins/w:r/w:t'))==1 and len(p)==2 for p in [cap,old])
pre,mid,post=txt(cap).partition('Players are grouped by points per minute standardized within season.')
assert mid
left,word,right=post.partition('group')
assert word and right.startswith(' over 12,000')
midnew='We divide players into 16 performance bins of nearly equal size based on their points per minute standardized within season.'
wordnew='performance bin'
cn=pre+midnew+left+wordnew+right
p1='Introducing uncertainty into the selection process produces a distribution of advancement that more closely resembles the observed pattern in the upper performance bins. Under deterministic selection, 43.2 percent of the individuals in the highest performance bin are selected, while no individuals in the remaining fifteen bins are selected. At a selection temperature of 0.7, the simulated selection rates in the two highest performance bins are 6.8 and 21.2 percent, respectively, compared with observed draft rates of 9.3 and 16.0 percent. Although differences remain, this example illustrates how uncertainty can account for the advancement of individuals across a broader range of measured performance while preserving the advantage associated with stronger performance.'
p2='An important limitation remains, however. Although stochastic selection allows two individuals with identical measured performance to experience different outcomes, it assigns them identical probabilities of advancement. What might cause two equally performing individuals to have systematically different chances of advancement? In particular, might those chances depend on the performance of the individuals alongside whom they compete?'
stamp=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
start=1+max(int(i) for i in xp(d,'//@w:id') if i.isdigit())
seq=count(start)
def rev(parent,tag):
 a=E.SubElement(parent,w(tag)); a.set(w('id'),str(next(seq))); a.set(w('author'),'Codex (Chapter 4 review)');a.set(w('date'),stamp);return a
def run(a,t):
 r=E.SubElement(a,w('r'));node=E.SubElement(r,w('delText' if a.tag==w('del') else 't'))
 if t.strip()!=t:node.set('{http://www.w3.org/XML/1998/namespace}space','preserve')
 node.text=t
def continue_old(p,prior):
 a=E.SubElement(p,w('ins'),attrib=prior.attrib);a.set(w('id'),str(next(seq)));return a
# Keep earlier authorship on surviving text. Nest deletions under the original pending insertions.
ci=cap.find(w('ins'));ci.remove(ci[0])
run(ci,pre);run(rev(ci,'del'),mid);run(rev(cap,'ins'),midnew)
cm=continue_old(cap,ci);run(cm,left);run(rev(cm,'del'),word);run(rev(cap,'ins'),wordnew)
run(continue_old(cap,ci),right)
# The original paragraph mark belongs at the end of the new pair.
first=E.Element(w('p'))
for k in ('paraId','textId'):
 name='{'+ns['w14']+'}'+k
 val=secrets.token_hex(4).upper()
 while int(val,16)>0x7fffffff or val in xp(d,'//@w14:'+k):val=secrets.token_hex(4).upper()
 first.set(name,val)
pr=deepcopy(old.find(w('pPr')));first.append(pr)
mark=pr.find(w('rPr'));mark.remove(mark.find(w('ins')));rev(mark,'ins')
oi=old.find(w('ins'));oldtext=txt(old)
first.append(oi);oi.remove(oi[0]);run(rev(oi,'del'),oldtext);run(rev(first,'ins'),p1);run(rev(old,'ins'),p2)
old.addprevious(first)
assert [txt(cap),txt(first),txt(old)]==[cn,p1,p2]
with ZipFile('before.docx') as z,ZipFile('ready.docx','w') as b:
 for item in z.infolist():
  data=E.tostring(d,encoding='UTF-8',xml_declaration=True,standalone=True) if item.filename==key else z.read(item.filename)
  b.writestr(deepcopy(item),data)
Path('edits.json').write_text(json.dumps([idx,cn,p1,p2,start,stamp],ensure_ascii=False))
print('Staged tracked edits at',idx,'before',txt(heading))
