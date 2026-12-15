from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from copy import deepcopy
import json,hashlib,sys
m=Path(sys.argv[1]); doc=m/'04_Model/drafts/Ch4_Model_Shared_Working_Draft.docx';c=m/'04_Model/notes/Chapter_4_Open_Work_Checklist.md';g=c.with_name('Chapter_4_Desk_Guide.md');overview=m/'00_Project_wide/Dissertation_Desk_Guide.md'
paths=[doc,c,g,overview]
Path('sources.json').write_text(json.dumps({str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}))
with ZipFile(doc) as z:d=E.fromstring(z.read('word/document.xml'))
ns=d.nsmap
def xp(e,s):return e.xpath(s,namespaces=ns)
def pick(prefix):
 return next(e for e in xp(d,'//w:body/w:p') if ''.join(xp(e,'.//w:t/text()')).startswith(prefix))
title='Deriving the leave-one-out peer mean from the full-group mean'
h=pick('HERE’s Stuff');ts=xp(h,'.//w:t');assert len(ts)==1;ts[0].text=title
scope='Decision for Charles and Alex (MOD-14). '
action='Retain the full derivation in the dissertation. Proposed placement is Appendix 4A beside the alternative congestion specifications. Confirm the placement, then add a cross-reference from §4.4.1 where the leave-one-out mean is defined.'
note=deepcopy(pick('Decision for Charles and Alex (MOD-13)'));a,b=xp(note,'.//w:t');a.text=scope;b.text=action
# Context and equation should follow the heading without the proofreader text interrupting the math.
pick('This form makes the difference between the two measures explicit.').addnext(note)
with ZipFile(doc) as src,ZipFile('ready.docx','w') as out:
 for obj in src.infolist():out.writestr(obj,E.tostring(d,encoding='UTF-8',xml_declaration=True,standalone=True) if obj.filename=='word/document.xml' else src.read(obj))
old=c.read_text();marker='## Future paper';assert old.count(marker)==1 and 'MOD-14' not in old
Path('check.md').write_text(old.replace(marker,'- [ ] **MOD-14 · Appendix placement of the leave-one-out derivation.** Appendix 4A, “'+title+'.” '+action+'\n\n'+marker))
old=g.read_text();marker='## Figure and back-matter';assert marker in old
Path('guide.md').write_text(old.replace(marker,'**Appendix placement under review.** Alex wants the leave-one-out derivation retained. It recovers the other members’ mean from the group total by subtracting the focal person’s performance and dividing by the remaining headcount. Read it alongside the definition in §4.4.1. MOD-14 records the proposed location beside the alternative congestion specifications in Appendix 4A.\n\n'+marker))
lines=overview.read_text().splitlines(keepends=True);i=next(i for i,x in enumerate(lines) if x.startswith('- **Chapter open-work checklist.**'));lines.insert(i+1,'- **Material proposed for an appendix.** Give the passage a reader-facing title. Put a printed note beside it using **Decision for Charles and Alex (ID)**, and mirror it in the chapter checklist. State what must be retained, the proposed appendix destination, and the main-text passage that will point to it. Once placement is settled, add the cross-reference, close the checklist item and retire the printed note.\n')
Path('overview.md').write_text(''.join(lines))
# Verify all stored math XML and figure references are preserved.
with ZipFile(doc) as a, ZipFile('ready.docx') as b:
 orig=E.fromstring(a.read('word/document.xml'))
 for key in ['//m:oMath','//w:drawing','//w:instrText','//w:commentRangeStart','//w:bookmarkStart']:
  assert [E.tostring(n) for n in xp(orig,key)]==[E.tostring(n) for n in xp(d,key)],key
 assert all(a.read(k)==b.read(k) for k in a.namelist() if k!='word/document.xml')
 assert action in Path('check.md').read_text()
