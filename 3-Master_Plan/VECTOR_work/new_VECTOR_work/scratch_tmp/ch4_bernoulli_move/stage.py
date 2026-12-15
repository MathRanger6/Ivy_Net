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
start=pick('The historical Bernoulli fit used');end=pick('Recovering a known roster penalty');note=pick('Required for dissertation (MOD-06)');records=list(body)[body.index(start):body.index(end)]
assert note is records[-1] and sum(e.tag==w('tbl') for e in records)==3
summary='Our first fit on observed basketball teams treated each player-season as a yes-or-no observation of whether the player was ever drafted. A player who appeared in three seasons contributed the same eventual outcome three times. The fitted probabilities also summed to one within each season, even though several players could be drafted. The estimated roster penalty therefore answered a different question from the one posed by our model: which players receive the available places? We changed the analysis to count each player once and to fit the selection rule to the set of players who advanced, given the number selected. Appendix 4A.2–4A.4 gives the original likelihood and estimates. We first test the revised method on simulated drafts, where we know the size of the roster penalty.'
insertpara(start,summary)
target=pick('There is a further distinction between the scale of the fitted logit')
action='Confirm the effective seasons and code version for the historical fit against the original run input. The saved run label says 2009–2021, while the inspected loader and the eleven season batches point to 2011–2021.'
newnote=insertpara(target,action,note);ins=newnote.find(w('ins'));r=E.Element(w('r'));pr=E.SubElement(r,w('rPr'));E.SubElement(pr,w('b'));t=E.SubElement(r,w('t'));t.set('{http://www.w3.org/XML/1998/namespace}space','preserve');t.text='Required for dissertation (MOD-06). ';ins.insert(0,r)
for el in records:
 if el.tag==w('p'):markpara(el,'del');delete_runs(el)
 else:
  for row in el.findall(w('tr')):
   trpr=row.find(w('trPr'))
   if trpr is None:trpr=E.Element(w('trPr'));row.insert(0,trpr)
   trpr.append(rev('del'))
   for p in xp(row,'.//w:p'):delete_runs(p)
# Keep a precise landing point for readers following the appendix reference.
h=pick('Differences between the stated selection rule and earlier implementations')
for n in list(h):
 if n.tag==w('r'):
  dl=rev('del');n.addprevious(dl);dl.append(n)
  for t in n.iter(w('t')):t.tag=w('delText')
ins=rev('ins');h.append(ins);E.SubElement(E.SubElement(ins,w('r')),w('t')).text='Historical Bernoulli likelihood on observed basketball rosters'
check,n=re.subn(r'^- \[ \] \*\*MOD-06 · Historical fit\.\*\*[^\n]+','- [ ] **MOD-06 · Historical fit.** Appendix 4A.4, saved estimates. '+action+'\n  - [x] §4.8 explains the change of method in one paragraph. Appendix 4A.2–4A.4 contains the player-season outcome definition, full likelihood, normalization, threshold construction, estimates and coefficient-scale interpretation.',c.read_text(),flags=re.M);assert n==1;Path('check.md').write_text(check)
guide=g.read_text()
for a,b in [('Next, review the opening of §4.8 and decide how much of the historical Bernoulli fit readers need before the recovery and prediction tests (MOD-06).','The historical fit now occupies one paragraph in §4.8. Next, review how much of the artificial team-assignment procedure §4.6 needs for the comparisons in §4.7 (MOD-10).'),('Condense the earlier Bernoulli fit to its purpose and limits in the main text, with its likelihood, normalization and coefficients in Appendix 4A.','The main text explains why the early fit led to a change of method. Appendix 4A.2–4A.4 gives the likelihood, normalization and coefficients. Verification of the historical run’s effective seasons remains open under MOD-06.')]:
 assert a in guide;guide=guide.replace(a,b)
Path('guide.md').write_text(guide)
with ZipFile(doc) as src,ZipFile('ready.docx','w') as out:
 old=E.fromstring(src.read('word/document.xml'))
 for k in ['ins','del','moveFrom','moveTo','bookmarkStart','commentRangeStart','commentRangeEnd']:
  assert not(Counter(xp(old,'//w:'+k+'/@w:id'))-Counter(xp(d,'//w:'+k+'/@w:id')))
 for k in ['//m:oMath','//w:drawing']:assert len(xp(old,k))==len(xp(d,k))
 assert len(xp(d,'//w:trPr/w:del[@w:author="Codex"]'))>=3
 for obj in src.infolist():out.writestr(deepcopy(obj),E.tostring(d,encoding='UTF-8',xml_declaration=True,standalone=True) if obj.filename=='word/document.xml' else src.read(obj.filename))
