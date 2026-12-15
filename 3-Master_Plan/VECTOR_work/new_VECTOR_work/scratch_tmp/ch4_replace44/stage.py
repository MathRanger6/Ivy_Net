from pathlib import Path
from zipfile import ZipFile
from copy import deepcopy
from lxml import etree as E
import sys,json,hashlib
m=Path(sys.argv[1])/'04_Model';doc=m/'drafts/Ch4_Model_Shared_Working_Draft.docx';c=m/'notes/Chapter_4_Open_Work_Checklist.md';g=c.with_name('Chapter_4_Desk_Guide.md');Path('sources.json').write_text(json.dumps({str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in (doc,c,g)}))
with ZipFile(doc) as z:d=E.fromstring(z.read('word/document.xml'))
ns=d.nsmap
def xp(el,s):return el.xpath(s,namespaces=ns)
def txt(el):return ''.join(xp(el,'.//w:t/text()'))
def pick(prefix):
 found=[p for p in xp(d,'//w:body/w:p') if txt(p).startswith(prefix)];assert len(found)==1,prefix;return found[0]
first=pick('An overall selection curve can conceal'); cap=pick('Figure 4-4 Selection');b=first.getparent();nodes=list(b)[b.index(first):b.index(cap)+1];assert len(nodes)==4
assert sum(len(xp(el,'.//w:drawing')) for el in nodes)==1 and all(not xp(el,'.//w:commentRangeStart|.//w:commentRangeEnd') for el in nodes)
names=xp(cap,'.//w:bookmarkStart/@w:name')
for el in nodes:b.remove(el)
assert all(not any(name in ref for ref in xp(d,'//w:instrText/text()|//w:hyperlink/@w:anchor')) for name in names)
p=pick('Figure 4-4 shows');texts=xp(p,'.//w:t');assert len(texts)==1
old,new=txt(p).split('Each of the 22,795 players',1)
question='Chapter 3 reports observed draft rates across teammate environments for the full basketball cohort and for its top 7% of scorers (Figures X.2 and X.3). Figure 4-5a asks a different question: if the same players kept their scoring rates and teammates, how often would applying a roster penalty change who received a place in a simulated draft?'
before=E.Element('{'+ns['w']+'}p');pr=p.find('{'+ns['w']+'}pPr')
if pr is not None:before.append(deepcopy(pr))
run=E.SubElement(before,'{'+ns['w']+'}r');E.SubElement(run,'{'+ns['w']+'}t').text=question;p.addprevious(before)
texts[0].text='We replayed selection on the 2009–2021 cohort. Each of the 22,795 players'+new
old='placement of Figures 4-4, 4-7 and 4-8';new='placement of Figures 4-7 and 4-8';t=next(t for t in xp(pick('Decision for Charles and Alex (MOD-08)'),'.//w:t') if old in t.text);t.text=t.text.replace(old,new)
check=c.read_text();assert old in check;check=check.replace(old,new).replace('- [x] **MOD-08 · Historical Figure 4-5 placement.', '- [x] **MOD-08 · Figure 4-4 replaced.** §4.5 refers to Chapter 3 basketball Figures X.2 and X.3 for the observed comparisons and introduces the fixed-roster question in Figure 4-5a.\n\n- [x] **MOD-08 · Historical Figure 4-5 placement.')
Path('check.md').write_text(check)
guide=g.read_text()
for a,h in [('Consider a Chapter 3 cross-reference for 4-4, which reintroduces the full cohort and top 7%.','The former Figure 4-4 has been replaced by a reference to Chapter 3 basketball Figures X.2 (full cohort) and X.3 (top 7%).'),('proceeds directly from **4-4** to','proceeds from the Chapter 3 observations to')]:
 assert a in guide;guide=guide.replace(a,h)
Path('guide.md').write_text(guide)
with ZipFile(doc) as z,ZipFile('ready.docx','w') as out:
 for obj in z.infolist():out.writestr(deepcopy(obj),E.tostring(d,encoding='UTF-8',xml_declaration=True,standalone=True) if obj.filename=='word/document.xml' else z.read(obj))
assert 'Figure 4-4' not in txt(d) and txt(d).count('Figure 4-5a')>=2
