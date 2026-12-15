from inventory import *
def read(path):
 a=ZipFile(path)
 root=E.fromstring(a.read('word/document.xml'))
 b=root.find('w:body',ns)
 refs={x.get('Id'):x.get('Target') for x in E.fromstring(a.read('word/_rels/document.xml.rels'))}
 keys=xp(b,'.//a:blip[not(ancestor::w:del or ancestor::w:moveFrom)]/@r:embed')
 return [txt(e) for e in b if txt(e)],[sha(a.read('word/'+refs[k])) for k in keys]
a,b=read('before_live.docx');f,g=read(doc)
T='Appendix 4A explains how the selection procedure'
print('deleted',[(n.getparent().getparent().get('{'+ns['w']+'}author'),n.text) for n in xp(body,'.//w:delText') if T in (n.text or '')])
print('same except target', [s for s in a if not s.startswith(T)]==f,'pictures',g==b,len(g),'corrected',g[0]==sha(Path('corrected/figure.png').read_bytes()))
print('appendix',a[a.index('The intended stochastic rule and legacy software'):][:5]==f[f.index('The intended stochastic rule and legacy software'):][:5])
print('tracking',E.fromstring(z.read('word/settings.xml')).find('w:trackRevisions',ns) is not None)
print([txt(e)[:42] for e in list(body)[39:45]])
assert not any(T in s for s in f)
