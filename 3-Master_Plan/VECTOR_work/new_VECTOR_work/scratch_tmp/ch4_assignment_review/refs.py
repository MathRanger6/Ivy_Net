exec(open('base.py').read())
for i,p in enumerate(body):
 if i in [255,229,267]:print(i,re.sub(' xmlns:[^=]+="[^"]+"','',E.tostring(p,encoding='unicode'))[:1400])
 if i<217 or i>289:
  for ins in xp(p,'.//w:instrText/text()'):
   if re.search('Eq_4_(2[9]|3[0-9])',ins):print(i,ins)
print('other',[(i,xp(p,'w:pPr/w:pStyle/@w:val'),txt(p)[:75]) for i,p in enumerate(body) if xp(p,'.//w:pStyle[@w:val="Heading1"]')])
print('mark changes',[(k,len(xp(d,'//w:'+k))) for k in ('moveTo','moveFrom','del','ins','trPr/w:del','pPr/rPr/w:del')])
print('para 289',txt(body[289]))
