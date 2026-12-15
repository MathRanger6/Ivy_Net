from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from copy import deepcopy
import sys,json,hashlib,re
m=Path(sys.argv[1]); folder=m/'04_Model';doc=folder/'drafts/Ch4_Model_Shared_Working_Draft.docx'; c=folder/'notes/Chapter_4_Open_Work_Checklist.md'; g=c.with_name('Chapter_4_Desk_Guide.md')
items=json.loads(Path('items.json').read_text());ids=[i[0] for i in items]
expected={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in [doc,c,g]}
Path('sources.json').write_text(json.dumps(expected))
def parse(p):
 with ZipFile(p) as z:return E.fromstring(z.read('word/document.xml'))
d=parse(doc);ex=parse(m/'03_Data_and_Empirics/drafts/Ch3_romania_section_DRAFT.docx');ns={'w':d.nsmap['w']}
def xp(e,path):return e.xpath(path,namespaces=ns)
ps=xp(d,'//w:body/w:p'); tpl=xp(ex,'//w:body/w:p')[25]
def subst(i,old,new):
 a=[x for x in xp(ps[i],'.//w:t') if old in (x.text or '')]; 
 if len(a)==1:a[0].text=a[0].text.replace(old,new);return
 ts=xp(ps[i],'.//w:t');joined=''.join(t.text or '' for t in ts);assert old in joined,(i,old)
 start=joined.index(old);end=start+len(old);off=0
 for t in ts:
  val=t.text or '';j=off+len(val)
  if off<end and j>start:t.text=val[:max(0,start-off)]+(new if off<=start<j else '')+val[max(0,end-off):]
  off=j
def last(i,new):xp(ps[i],'.//w:t')[-1].text=new
assert 'Finally' in xp(ps[4],'.//w:t')[-1].text
last(4,'We first show how a change in roster pressure can change who receives an advancement place. We then replay selection on observed basketball teams and use artificial assignments to examine how sorting changes the result. Finally, we test whether we can recover a known penalty from simulated selections and whether including pressure improves draft predictions for later college players.')
subst(263,'What remains to be established','Winner replacement and the shape of the selection curve')
subst(265,'Interactions among the parameters and prediction on new observations remain open.','Section 4.8 tests whether pressure can be recovered when the selection rule is known and whether it improves predictions for later players using recorded draft outcomes.')
subst(266,'The bridge to empirical fitting','Estimating roster pressure and testing draft predictions')
subst(385,'Final dissertation preparation will require stable bibliographic citations for the general network and choice-model literature in addition to these project records.','The entries identify the implementation or saved result underlying each claim.')
subst(389,' No fitting code was run for this draft.','')
notes={}
for n,idx,scope,title,body in items:
 label=f'{scope} (MOD-{n:02d}). '
 e=deepcopy(tpl)
 e.attrib.clear()
 ts=xp(e,'./w:r/w:t');ts[0].text=label;ts[1].text=body
 notes.setdefault(idx,[]).append(e)
for idx,els in notes.items():
 anchor=ps[idx]
 for e in els:
  anchor.addnext(e);anchor=e
 if idx==293:ps[293].getparent().remove(ps[293])
with ZipFile(doc) as src, ZipFile('ready.docx','w') as out:
 for obj in src.infolist():out.writestr(obj,E.tostring(d,encoding='UTF-8',xml_declaration=True,standalone=True) if obj.filename=='word/document.xml' else src.read(obj))
scope_order=[items[0][2],items[1][2],items[5][2]]
where={3:'§4.4, Summary',7:'§4.4, Summary',5:'§4.5, Figure 4-5',8:'§4.5, end of fixed-roster replay',10:'§4.6, end of artificial assignment',12:'§4.7, conclusion',6:'§4.8, historical fit',9:'§4.8, after Figure 4-10',13:'§4.8, after Figure 4-10',11:'Appendix 4B, source register'}
old=c.read_text()
out=old.split('Use the section')[0]+'Read this checklist alongside the printed Word draft. Each open ID has the same scope and action in both places. When a decision closes, record the outcome here and update its Word note. The [desk guide](Chapter_4_Desk_Guide.md) gives placement recommendations. The [branch record](../../../3-Master_Plan/Branch_Documents/Ch4-MODEL-01_fixed_rosters_and_selection.md) preserves experiments, including the planned Vantage run.\n'
for scope in scope_order:
 out+='\n## '+scope+'\n'
 for n,idx,group,title,body in sorted(items):
  if group!=scope:continue
  out+=f'\n- [ ] **MOD-{n:02d} · {title}.** {where[n]}. {body}\n'
  if n==9:out+=old.split('  - [x] **Held-out basketball')[1].split('\n')[0].join(['  - [x] **Held-out basketball','\n'])
  if n==13:out+=old[old.index('  - [ ] **Validate pool membership'):old.index('## Future paper')].rstrip()+'\n'
out+='\n## Completed in the working draft\n\n- [x] **MOD-01 · Full model summary.** The end of §4.4 follows one candidate from measured performance through shared pressure and adjusted score to selection.\n- [x] **MOD-02 · Chapter roadmap.** §4.1 now introduces fixed rosters, artificial assignment, recovery and the held-out test in reading order. The observed versus deterministic benchmark is also documented in the desk guide for the figure choice under MOD-08.\n- [x] **MOD-04 · Worked selection comparison.** Figure 4-2 follows nine fixed candidates through a change in standing. Figures 4-5a and 4-5b follow the consequences on observed rosters. The sensitivities distinguish who advances from the shape of a binned curve.\n\n## Evidence already in hand\n'+old.split('## Evidence already in hand\n')[1]
Path('check.md').write_text(out)
with ZipFile(doc) as a,ZipFile('ready.docx') as b:
 assert a.namelist()==b.namelist() and all(a.read(k)==b.read(k) for k in a.namelist() if k!='word/document.xml')
 rd=parse('ready.docx')
 for k in ['commentRangeStart','commentRangeEnd','bookmarkStart','bookmarkEnd','drawing','instrText','ins','del']:
  assert len(xp(d,'//w:'+k))==len(xp(parse(doc),'//w:'+k)),k
 for n,idx,scope,title,body in items: assert len([x for x in xp(rd,'//w:t/text()') if x.strip()==f'{scope} (MOD-{n:02d}).'])==1 and body in out
 for p in [Path('guide.md'),Path('check.md')]:
  for link in re.findall(r'\]\(([^)]+)\)',p.read_text()):assert (c.parent/link.split('#')[0]).exists(),link
print('Verified 10 matched actions, 3 completed IDs, chapter links and preserved package parts.')
