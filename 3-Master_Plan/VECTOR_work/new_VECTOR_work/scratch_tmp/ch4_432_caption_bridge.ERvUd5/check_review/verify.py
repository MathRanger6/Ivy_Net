from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from copy import deepcopy
import json,sys
new=Path(sys.argv[1]);slot,cn,t1,t2,offset,stamp=json.loads(Path('edits.json').read_text())
key='word/document.xml'
with ZipFile('before.docx') as a,ZipFile(new) as b:
 assert b.testzip() is None
 assert a.namelist()==b.namelist()
 assert [p for p in a.namelist() if a.read(p)!=b.read(p)]==[key]
 bef,after=map(lambda z:E.fromstring(z.read(key)),(a,b))
 ns=after.nsmap
 assert E.fromstring(b.read('word/settings.xml')).find('w:trackRevisions',ns) is not None
xp=lambda p,q:p.xpath(q,namespaces=ns)
txt=lambda p:''.join(xp(p,'.//w:t[not(ancestor::w:del or ancestor::w:moveFrom)]/text()'))
original=list(bef.find('w:body',ns));result=list(after.find('w:body',ns))
ix=next(k for k,el in enumerate(original) if txt(el).startswith('Selection by scoring rate with and without uncertainty.'))
assert list(map(txt,result))==[txt(p) for p in original[:ix]]+[cn,t1,t2]+[txt(p) for p in original[ix+2:]]
assert all(E.tostring(y)==E.tostring(z) for y,z in zip(original[:ix]+original[ix+2:],result[:ix]+result[ix+3:]))
ca,a1,a2=result[ix:ix+3]
assert xp(ca,'w:pPr/w:pStyle/@w:val')==['Caption']
assert txt(result[ix+3])=='Introducing local competitive congestion'
assert 'group' not in txt(ca) and 'performance bin' in txt(ca)
assert xp(after,'//w:ins[@w:date="'+stamp+'"]/w:r/w:t/text()')[-2:]==[t1,t2]
dels=xp(after,'//w:del[@w:date="'+stamp+'"]//w:delText/text()')
assert len(dels)==3 and dels[-1]==txt(original[ix+1])
assert xp(after,'//w:del/@w:id') and set(xp(bef,'//w:ins/@w:id')).issubset(xp(after,'//w:ins/@w:id'))
ids=[int(i) for i in xp(after,'//@w:id') if i.isdigit() and int(i)>=offset]
assert len(ids)==len(set(ids))
print('Verified caption, consecutive new paragraphs, heading, tracking, original insertions and new redlines. Only requested paragraphs changed. All other XML blocks and all media identical.')
print(cn)
