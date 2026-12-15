from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from docx import Document
from docx.shared import Inches
from copy import deepcopy
import json,hashlib,re,sys,itertools
from datetime import datetime,timezone
m=Path(sys.argv[1]);doc=m/'drafts/Ch4_Model_Shared_Working_Draft.docx'; c=m/'notes/Chapter_4_Open_Work_Checklist.md';g=c.with_name('Chapter_4_Desk_Guide.md')
Path('sources.json').write_text(json.dumps({str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in [doc,c,g]}))
def readfile(p,k):
 with ZipFile(p) as z:return E.fromstring(z.read(k))
dk='word/document.xml';rk='word/_rels/document.xml.rels'
d=readfile(doc,dk);rels=readfile(doc,rk);ns=d.nsmap
def w(k):return '{'+ns['w']+'}'+k
def xp(e,s):return e.xpath(s,namespaces=ns)
def txt(e):return ''.join(xp(e,'.//w:t/text()'))
body=d.find(w('body'))
def pick(t):
 a=[p for p in body if txt(p).startswith(t)];assert len(a)==1,t;return a[0]
author='Codex';stamp=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
ids=itertools.count(1+max(int(n) for n in xp(d,'//@w:id') if n.isdigit()))
def rev(parent,k):
 n=E.SubElement(parent,w(k));n.set(w('id'),str(next(ids)));n.set(w('author'),author);n.set(w('date'),stamp);return n
def add(t=None,style=None,keep=False):
 p=E.Element(w('p'));pr=E.SubElement(p,w('pPr'))
 if style:E.SubElement(pr,w('pStyle')).set(w('val'),style)
 if keep:E.SubElement(pr,w('keepNext'))
 E.SubElement(pr,w('keepLines'))
 rev(E.SubElement(pr,w('rPr')),'ins')
 ins=rev(p,'ins')
 if t:E.SubElement(E.SubElement(ins,w('r')),w('t')).text=t
 dest.addprevious(p);return ins
dest=pick('Introducing local competitive congestion')
add('Among the 615 players drafted from the 2009–2021 basketball cohort, 228 belonged to the highest of 16 scoring groups and 387 came from the other fifteen. Selecting strictly by scoring rank places all 615 winners in the highest group. Allowing uncertainty spreads places across more groups while preserving an advantage for stronger scorers.')
pic=Document();pic.add_picture('figure.png',width=Inches(6.3));pic.save('drawing.docx');picdoc=readfile('drawing.docx',dk);run=deepcopy(xp(picdoc,'//w:r[w:drawing]')[0])
rid='rId'+str(1+max(int(e.get('Id')[3:]) for e in rels if re.fullmatch(r'rId\d+',e.get('Id',''))))
name='jn03_v2_section_4_3_2.png';rel=E.SubElement(rels,rels[0].tag);rel.set('Id',rid);rel.set('Type',ns['r']+'/image');rel.set('Target','media/'+name)
for el in run.iter():
 if E.QName(el).localname=='blip':el.set('{'+ns['r']+'}embed',rid)
 if E.QName(el).localname=='docPr':
  el.set('id',str(1+max(map(int,d.xpath('//*[local-name()="docPr"]/@id')))));el.set('name','Selection uncertainty on fixed scoring rates');el.set('descr','Observed draft shares and modeled selection shares across 16 scoring groups at three temperatures.')
add(keep=True).append(run)
add('Selection by scoring rate with and without uncertainty. The bars compare recorded NBA draft outcomes with giving all 615 places to the highest scorers. Players are grouped by points per minute standardized within season. Each line shows the average share selected in each group over 12,000 simulated drafts of 615 distinct players from the same 22,795. Higher temperatures give scoring differences less weight. The three temperatures illustrate the rule. Whiskers show 95% Wilson intervals for observed draft shares.',style='Caption')
add('At a temperature of 0.7, the two highest scoring groups had simulated selection rates of 6.8% and 21.2%, respectively, compared with observed draft rates of 9.3% and 16.0%. Under this rule two players with the same score have the same chance of selection. What would make their chances differ systematically with the teammates around them?')
note=pick('Decision for Charles and Alex (MOD-08)');ins=note.find(w('ins'));assert ins is not None
dl=rev(ins,'del')
for r in list(ins):
 if r is dl:continue
 assert r.tag==w('r')
 for t in r.iter(w('t')):t.tag=w('delText')
 dl.append(r)
rev(note.find(w('pPr')).find(w('rPr')),'del')
check=c.read_text();check,n=re.subn(r'^- \[ \] \*\*MOD-08[^\n]+\n\n','',check,flags=re.M);assert n==1
check=check.replace('## Completed in the working draft\n','## Completed in the working draft\n\n- [x] **MOD-08 · Main-text figures.** The corrected JN-03 v2 comparison closes §4.3.2 and leads into roster pressure. The bars and curves use the frozen cohort and the saved simulation results. The individual placement decisions follow below.\n')
check=check.replace('The observed versus deterministic benchmark is also documented in the desk guide for the figure choice under MOD-08.','The observed and deterministic benchmarks now appear together in §4.3.2.').replace('MOD-08 tracks its review.','The corrected figure is included in §4.3.2 (MOD-08 complete).');Path('check.md').write_text(check)
guide=g.read_text()
a='The remaining figure decision under MOD-08 is whether the corrected stochastic benchmark (JN-03 v2) earns a place in §4.3.';assert a in guide;guide=guide.replace(a,'The performance-only selection figure now closes §4.3.2 (MOD-08 complete). Next, review the opening of §4.8 and decide how much of the historical Bernoulli fit readers need before the recovery and prediction tests (MOD-06).').replace('Review the corrected stochastic illustration against the observed and deterministic benchmarks.','The main text presents the corrected stochastic illustration alongside the observed and deterministic benchmarks.');Path('guide.md').write_text(guide)
def xml(e):return E.tostring(e,encoding='UTF-8',xml_declaration=True,standalone=True)
with ZipFile(doc) as a, ZipFile('ready.docx','w') as b:
 assert 'word/media/'+name not in a.namelist() and b'Extension="png"' in a.read('[Content_Types].xml')
 for obj in a.infolist():b.writestr(deepcopy(obj),{dk:xml(d),rk:xml(rels)}.get(obj.filename,a.read(obj.filename)))
 b.writestr('word/media/'+name,Path('figure.png').read_bytes())
with ZipFile('ready.docx') as z:assert not z.testzip()
orig=readfile(doc,dk)
for tag in ['ins','del','moveFrom','moveTo','bookmarkStart','commentRangeStart']:
 assert set(xp(orig,'//w:'+tag+'/@w:id'))<=set(xp(d,'//w:'+tag+'/@w:id'))
assert len(xp(d,'//w:ins[@w:author="Codex"]//w:drawing'))==1 and 'MOD-08' in ''.join(xp(dl,'.//w:delText/text()'))
