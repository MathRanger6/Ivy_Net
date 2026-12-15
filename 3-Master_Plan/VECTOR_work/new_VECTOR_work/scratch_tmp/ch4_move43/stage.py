from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from copy import deepcopy
from collections import Counter
import hashlib,json,sys
f=Path(sys.argv[1])/'04_Model';doc=f/'drafts/Ch4_Model_Shared_Working_Draft.docx';c=f/'notes/Chapter_4_Open_Work_Checklist.md';g=c.with_name('Chapter_4_Desk_Guide.md')
Path('sources.json').write_text(json.dumps({str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in (doc,c,g)}))
with ZipFile(doc) as z:d=E.fromstring(z.read('word/document.xml'))
ns=d.nsmap
def w(k):return '{'+ns['w']+'}'+k
def xp(e,s):return e.xpath(s,namespaces=ns)
def txt(e):return ''.join(xp(e,'.//w:t/text()'))
def pick(prefix):
 found=[p for p in xp(d,'//w:body/w:p') if txt(p).startswith(prefix)];assert len(found)==1,prefix;return found[0]
setup=pick('Figure 4-3 below');image=setup.getnext();caption=image.getnext();assert xp(image,'.//w:drawing') and txt(caption).startswith('Figure 4-3.')
p=E.Element(w('p'));setup.addprevious(p)
def run(parent,s):
 t=E.SubElement(E.SubElement(parent,w('r')),w('t'));t.set('{http://www.w3.org/XML/1998/namespace}space','preserve');t.text=s
link=E.SubElement(p,w('hyperlink'));link.set(w('anchor'),'Chapter4Figure3');run(link,'Figure 4-3 in Appendix 4A.7');run(p,' shows the same nine candidates competing for three places and then for one. As capacity falls, the contender threshold rises, so the comparison shows how the two changes work together.')
dest=pick('Why a shared penalty cancels under local selection')
for el in (setup,image,caption):dest.addprevious(el)
# Keep the archived label and the following main-text label stable when Word refreshes fields.
for e,field in [(caption,'SEQ AppendixJointFigure '+chr(92)+'r 3'),(pick('Figure 4-4 Selection'),'SEQ Figure '+chr(92)+'r 4')]:
 n=next(x for x in xp(e,'.//w:instrText') if 'SEQ Figure' in x.text)
 n.text=n.text.replace('SEQ Figure',field)
pr=image.find(w('pPr'))
if pr is None:pr=E.Element(w('pPr'));image.insert(0,pr)
if pr.find(w('keepNext')) is None:pr.insert(1 if pr.find(w('pStyle')) is not None else 0,E.Element(w('keepNext')))
old='placement of Figures 4-3, 4-4, 4-7 and 4-8';new='placement of Figures 4-4, 4-7 and 4-8'
n=next(n for n in xp(pick('Decision for Charles and Alex (MOD-08)'),'.//w:t') if old in n.text);n.text=n.text.replace(old,new)
check=c.read_text();assert old in check;check=check.replace(old,new).replace('- [x] **MOD-08 · Historical Figure 4-5 placement.', '- [x] **MOD-08 · Figure 4-3 placement.** §4.5.3 points to the joint capacity–threshold comparison in Appendix 4A.7. Figure 4-2 remains the main-text nine-candidate example.\n\n- [x] **MOD-08 · Historical Figure 4-5 placement.')
Path('check.md').write_text(check)
old='Consider the appendix for 4-3. Capacity and threshold change together, so its place depends on whether their joint change is discussed.';guide=g.read_text();assert old in guide;Path('guide.md').write_text(guide.replace(old,'Figure 4-3 is in Appendix 4A.7, with a pointer in §4.5.3. It shows how reducing capacity from three places to one and raising the contender threshold together change the nine-candidate example.'))
with ZipFile(doc) as src,ZipFile('ready.docx','w') as out:
 for info in src.infolist():out.writestr(deepcopy(info),E.tostring(d,encoding='UTF-8',xml_declaration=True,standalone=True) if info.filename=='word/document.xml' else src.read(info))
 orig=E.fromstring(src.read('word/document.xml'))
 for path in ['//m:oMath','//w:drawing','//w:commentRangeStart','//w:bookmarkStart']:
  assert Counter(map(E.tostring,xp(orig,path)))==Counter(map(E.tostring,xp(d,path))),path
 assert xp(caption,'.//w:bookmarkStart[@w:name="Chapter4Figure3"]')
