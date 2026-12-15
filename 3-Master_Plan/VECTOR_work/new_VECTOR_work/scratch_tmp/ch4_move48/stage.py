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
start=pick('Assignment preference and scarcity');end=pick('Winner replacement and the shape');nodes=list(body)[body.index(start)+1:body.index(end)]
cap=pick('Figure 4-8.');assert nodes[-1] is cap and xp(nodes[-2],'.//w:drawing')
p=E.Element(w('p'));start.addnext(p)
run(p,'In the 2015 simulation, we compared two ways of assigning players to teams, one with a strong preference for grouping similar scorers and one with a weak preference. When half the field advanced, changing the assignment preference replaced an average of about 58 of 2,134 winners (2.7%). When only 1% advanced, it replaced about 11 of 43 winners on average (24.5%). With fewer places available, fewer changed hands, but they accounted for nearly a quarter of the winners (')
link=E.SubElement(p,w('hyperlink'));link.set(w('anchor'),'Chapter4Figure6');run(link,'Appendix 4A, Figure 4-8');run(p,').')
dest=pick('Sources for the equations');h=E.Element(w('p'));h.append(deepcopy(pick('Draft outcomes in the historical player-season sample').find(w('pPr'))));run(h,'Selection under two levels of assignment preference and scarcity');dest.addprevious(h)
for el in nodes:dest.addprevious(el)
im=nodes[-2];pr=im.find(w('pPr'))
if pr is None:pr=E.Element(w('pPr'));im.insert(0,pr)
if pr.find(w('keepNext')) is None:pr.insert(1 if pr.find(w('pStyle')) is not None else 0,E.Element(w('keepNext')))
for e,field in [(cap,'SEQ AppendixScarcityFigure '+chr(92)+'r 8'),(pick('Figure 4-9.'),'SEQ Figure '+chr(92)+'r 9')]:
 n=next(x for x in xp(e,'.//w:instrText') if 'SEQ Figure' in x.text);n.text=field+' '+chr(92)+'* ARABIC '
n=next(x for x in xp(pick('[17] ASSORT_'),'.//w:instrText') if '_Ref242970951' in x.text);n.text=n.text.replace('_Ref242970951','_Ref242970967')
old='Choose the figures that explain a distinct step. Review the corrected stochastic benchmark and decide placement of Figure 4-8. The desk guide lists the purpose and proposed destination of each.';new='Review the corrected stochastic benchmark (JN-03 v2) alongside the observed and deterministic benchmarks. Decide whether it helps readers understand selection uncertainty in §4.3.'
t=next(n for n in xp(pick('Decision for Charles and Alex (MOD-08)'),'.//w:t') if old in n.text);t.text=t.text.replace(old,new)
check=c.read_text();assert old in check;check=check.replace(old,new).replace('## Evidence already in hand','- [x] **MOD-08 · Figure 4-8 placement.** Appendix 4A holds the figure, caption and detailed simulation comparison. Section 4.7.4 retains the average changes in winner identity at the two capacities in 2015.\n\n## Evidence already in hand');Path('check.md').write_text(check)
guide=g.read_text();old='Figure 4-8 is the next placement decision. Its purpose is to show how changing assignment preference affects the selection profile at two levels of scarcity.';assert old in guide
guide=guide.replace(old,'Figure 4-8 follows in Appendix 4A. Section 4.7.4 retains the 2015 comparison. Changing assignment preference replaced about 58 of 2,134 winners on average at 50% selection and about 11 of 43 at 1% selection.')
guide=guide.replace('Use those questions to decide which intervening figures earn their space (MOD-08).','The remaining figure decision under MOD-08 is whether the corrected stochastic benchmark (JN-03 v2) earns a place in §4.3.');Path('guide.md').write_text(guide)
with ZipFile(doc) as src,ZipFile('ready.docx','w') as out:
 orig=E.fromstring(src.read('word/document.xml'))
 for k in ['//m:oMath','//w:drawing','//w:commentRangeStart','//w:bookmarkStart']:
  assert Counter(map(E.tostring,xp(orig,k)))==Counter(map(E.tostring,xp(d,k))),k
 for obj in src.infolist():out.writestr(deepcopy(obj),E.tostring(d,encoding='UTF-8',xml_declaration=True,standalone=True) if obj.filename=='word/document.xml' else src.read(obj))
 assert start.getnext().getnext() is end and xp(cap,'.//w:bookmarkStart[@w:name="Chapter4Figure6"]')
