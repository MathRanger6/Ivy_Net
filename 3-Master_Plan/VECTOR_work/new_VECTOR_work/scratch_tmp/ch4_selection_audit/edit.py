from inventory import *
from copy import deepcopy
from datetime import datetime,timezone
W=lambda key:'{'+ns['w']+'}'+key
target="Appendix 4A explains how the selection procedure used in some of our earlier simulations differs from the rule defined here and what those differences mean when interpreting their results."
p,=[e for e in body if txt(e)==target]
i=body.index(p)
assert 'Gibbs weights' in txt(body[i-1]) and '615 players' in txt(body[i+1])
assert [E.QName(n).localname for n in p]==['pPr','r']
assert E.fromstring(z.read('word/settings.xml')).find(W('trackRevisions')) is not None
source=doc.read_bytes()
Path('before.docx').write_bytes(source)
old=E.fromstring(z.read('word/document.xml')).find(W('body'))
n=max(int(k) for k in xp(d,'//@w:id') if k.isdigit())+1
def deleted(parent,num):
 return E.SubElement(parent,W('del'),{W('id'):str(num),W('author'):'Codex',W('date'):datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')})
deleted(E.SubElement(p[0],W('rPr')),n)
r=p[1];deleted(p,n+1).append(r);r.find(W('t')).tag=W('delText')
assert not txt(p) and all(E.tostring(a)==E.tostring(b) for j,(a,b) in enumerate(zip(old,body)) if j!=i)
with ZipFile('ready.docx','w') as out:
 for f in z.infolist():out.writestr(deepcopy(f),E.tostring(d,xml_declaration=True,encoding='UTF-8',standalone=True) if f.filename=='word/document.xml' else z.read(f))
print('Index',i,'ids',n,n+1,'new file checked',ZipFile('ready.docx').testzip() is None)
