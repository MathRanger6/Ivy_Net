from lxml import etree as E
from zipfile import ZipFile
from copy import deepcopy
z=ZipFile('ready.docx')
d=E.fromstring(z.read('word/document.xml'));ns=d.nsmap
def allx(s):return d.xpath(s,namespaces=ns)
def clear(x):
 if x.getparent() is not None:x.getparent().remove(x)
for t in allx('//w:tbl'):
 for a in t.xpath('w:tr[w:trPr/w:del]',namespaces=ns):clear(a)
 if not t.xpath('w:tr',namespaces=ns):clear(t)
for p in allx('//w:body/w:p'):
 if not p.xpath('.//*[self::w:t or self::m:t or self::w:drawing or self::w:br][not(ancestor::w:del or ancestor::w:moveFrom)]',namespaces=ns) and p.xpath('.//w:del|.//w:moveFrom|.//w:moveFromRangeStart',namespaces=ns):clear(p)
for x in allx('//w:del|//w:moveFrom|//w:moveFromRangeStart|//w:moveFromRangeEnd|//w:moveToRangeStart|//w:moveToRangeEnd|//w:pPrChange|//w:rPrChange|//w:tblPrChange'):clear(x)
for a in reversed(allx('//w:ins|//w:moveTo')):
 for n in list(a):a.addprevious(n)
 clear(a)
# Keep saved display values of affected Word references for the print copy only.
for para in allx('//w:p[.//w:instrText]'):
 if any('REF ' in (t.text or '') for t in para.xpath('.//w:instrText',namespaces=ns)):
  for a in para.xpath('.//w:fldChar|.//w:instrText',namespaces=ns):clear(a)
with ZipFile('preview.docx' ,'w') as out:
 for o in z.infolist():out.writestr(deepcopy(o),E.tostring(d,encoding='UTF-8',xml_declaration=True,standalone=True) if o.filename=='word/document.xml' else z.read(o.filename))
