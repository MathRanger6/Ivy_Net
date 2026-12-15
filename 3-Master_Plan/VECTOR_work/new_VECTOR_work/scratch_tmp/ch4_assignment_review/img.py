exec(open('base.py').read())
from PIL import Image
import io
z=ZipFile(doc);rel=E.fromstring(z.read('word/_rels/document.xml.rels'));img=next(a.get('Target') for a in rel if a.get('Id')=='rId19');p=Image.open(io.BytesIO(z.read('word/'+img)));p.thumbnail((1050,900));p.save('fig.png')
for i in range(217,290):
 b=body[i]
 if xp(b,'.//w:bookmarkStart|.//w:bookmarkEnd|.//w:ins|.//w:del|.//w:fldChar'): print(i,xp(b,'.//w:bookmarkStart/@w:name'),xp(b,'.//w:bookmarkEnd/@w:id'),len(xp(b,'.//w:ins|.//w:del')),xp(b,'.//w:instrText/text()'))
print('math',[(i,[''.join(xp(o,'.//m:t/text()')) for o in xp(body[i],'m:oMath')]) for i in (240,258,260,262,283,287)])
print('files',z.namelist()[:60])
