from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from copy import deepcopy
from collections import Counter
import hashlib,json,sys
f=Path(sys.argv[1])/'04_Model';doc=f/'drafts/Ch4_Model_Shared_Working_Draft.docx';c=f/'notes/Chapter_4_Open_Work_Checklist.md';g=c.with_name('Chapter_4_Desk_Guide.md');Path('sources.json').write_text(json.dumps({str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in (doc,c,g)}))
with ZipFile(doc) as z:d=E.fromstring(z.read('word/document.xml'))
ns=d.nsmap
def w(k):return '{'+ns['w']+'}'+k
def xp(e,s):return e.xpath(s,namespaces=ns)
def txt(e):return ''.join(xp(e,'.//w:t/text()'))
body=d.find(w('body'))
def pick(prefix):
 a=[p for p in body if txt(p).startswith(prefix)];assert len(a)==1,prefix;return a[0]
def run(parent,s):
 t=E.SubElement(E.SubElement(parent,w('r')),w('t'));t.set('{http://www.w3.org/XML/1998/namespace}space','preserve');t.text=s
start=pick('Penalty strength and the visibility');end=pick('Assignment preference and scarcity');nodes=list(body)[body.index(start)+1:body.index(end)]
cap=pick('Figure 4-7.');assert nodes[-1] is cap and xp(nodes[-2],'.//w:drawing')
p=E.Element(w('p'));start.addnext(p)
run(p,'In the 2015 simulation at the strongest penalty tested, equal-width bins showed a downturn that broader upper quantile bins obscured, but the last equal-width bin averaged only 0.26 players per assignment, leaving its selection rate imprecise (')
link=E.SubElement(p,w('hyperlink'));link.set(w('anchor'),'Chapter4Figure5');run(link,'Appendix 4A, Figure 4-7');run(p,').')
dest=pick('Sources for the equations');h=E.Element(w('p'));h.append(deepcopy(pick('Draft outcomes in the historical player-season sample').find(w('pPr'))));run(h,'Binning and selection rates in the strongest peer environments');dest.addprevious(h)
for el in nodes:dest.addprevious(el)
im=nodes[-2];pr=im.find(w('pPr'))
if pr is None:pr=E.Element(w('pPr'));im.insert(0,pr)
if pr.find(w('keepNext')) is None:pr.insert(1 if pr.find(w('pStyle')) is not None else 0,E.Element(w('keepNext')))
for e,field in [(cap,'SEQ AppendixBinningFigure '+chr(92)+'r 7'),(pick('Figure 4-8.'),'SEQ Figure '+chr(92)+'r 8')]:
 n=next(x for x in xp(e,'.//w:instrText') if 'SEQ Figure' in x.text);n.text=n.text.replace('SEQ Figure',field)
old='decide placement of Figures 4-7 and 4-8';new='decide placement of Figure 4-8';t=next(n for n in xp(pick('Decision for Charles and Alex (MOD-08)'),'.//w:t') if old in n.text);t.text=t.text.replace(old,new)
check=c.read_text();assert old in check;check=check.replace(old,new).replace('## Evidence already in hand','- [x] **MOD-08 · Figure 4-7 placement.** The 2015 simulated binning comparison, counts and caption are in Appendix 4A. Section 4.7 retains one sentence on the visible downturn and the sparse last bin.\n\n## Evidence already in hand');Path('check.md').write_text(check)
guide=g.read_text();old='Historical simulated assignments address a distinct question. Keep the zero-similarity winner result in the text. Move the multi-panel sensitivity displays to the technical appendix unless one directly illustrates the sorting claim retained in §4.7.';assert old in guide
Path('guide.md').write_text(guide.replace(old,'Figure 4-7 is in Appendix 4A with its bin definitions, counts and caption. Section 4.7 explains how the apparent downturn depends on grouping and on the sparse last bin. Figure 4-8 is the next placement decision. Its purpose is to show how changing assignment preference affects the selection profile at two levels of scarcity.'))
with ZipFile(doc) as src,ZipFile('ready.docx','w') as out:
 orig=E.fromstring(src.read('word/document.xml'))
 for k in ['//m:oMath','//w:drawing','//w:commentRangeStart','//w:bookmarkStart']:
  assert Counter(map(E.tostring,xp(orig,k)))==Counter(map(E.tostring,xp(d,k))),k
 for obj in src.infolist():out.writestr(deepcopy(obj),E.tostring(d,encoding='UTF-8',xml_declaration=True,standalone=True) if obj.filename=='word/document.xml' else src.read(obj))
 assert start.getnext().getnext() is end and xp(cap,'.//w:bookmarkStart[@w:name="Chapter4Figure5"]')
