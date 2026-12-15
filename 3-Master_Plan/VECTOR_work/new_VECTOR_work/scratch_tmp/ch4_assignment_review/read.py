exec(open('base.py').read())
for i,e in enumerate(body):
 s=''.join(xp(e,'.//*[self::m:t or self::w:t][not(ancestor::w:del or ancestor::w:moveFrom)]/text()'))
 print(i,E.QName(e).localname,','.join(xp(e,'w:pPr/w:pStyle/@w:val')),','.join(set(E.QName(x).localname for x in e)),s if s else '---')
