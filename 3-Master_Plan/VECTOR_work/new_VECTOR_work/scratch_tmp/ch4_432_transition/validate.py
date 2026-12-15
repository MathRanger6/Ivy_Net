from inventory import *
import json
from collections import Counter
def read(path):
 with ZipFile(path) as ar:
  assert ar.testzip() is None
  root=E.fromstring(ar.read('word/document.xml'))
  b=root.find('w:body',ns)
  refs={x.get('Id'):x.get('Target') for x in E.fromstring(ar.read('word/_rels/document.xml.rels'))}
  keys=xp(b,'.//a:blip[not(ancestor::w:del or ancestor::w:moveFrom)]/@r:embed')
  return [txt(e) for e in b if txt(e)],[sha(ar.read('word/'+refs[k])) for k in keys],len(xp(b,'.//w:commentRangeStart')),len(xp(b,'.//m:oMath'))
before,imgs,comm,eqs=read('before.docx')
current,imgs2,comm2,eqs2=read(doc)
target,p1,p2=json.loads(Path('text.json').read_text())
idx=before.index(target)
print('paragraphs',current[idx][:75],current[idx+1][:75])
print('Only requested text changed',current==before[:idx]+[p1,p2]+before[idx+1:],'same images',imgs==imgs2,len(imgs2),'comments/equations',comm,comm2,eqs,eqs2)
print('tracked deletions',len([x for x in xp(d,'//w:delText/text()') if 'Among the 615 players' in x]))
for e in body:
 if any(t in txt(e) for t in [p1[:18],p2[:20]]):print('insertions',len(xp(e,'.//w:ins')),xp(e,'.//w:ins/@w:author'),txt(e) in [p1,p2],len(txt(e)))
print('review markup enabled', E.fromstring(z.read('word/settings.xml')).find('w:trackRevisions',ns) is not None)
print('guide saved', (doc.parents[1]/'notes/Chapter_4_Desk_Guide.md').read_bytes()==Path('guide.md').read_bytes())
Path('ready.docx').write_bytes(doc.read_bytes())
