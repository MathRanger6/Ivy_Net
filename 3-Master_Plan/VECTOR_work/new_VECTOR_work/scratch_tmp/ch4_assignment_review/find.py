exec(open('base.py').read())
for i,p in enumerate(body):
 if i==257:
  print([(E.QName(n).localname,n.get(w('id')),txt(n)[:26]) for n in p])
 if i in (492,506,513,537,538,255) or ('The same set of K winners' in txt(p)) or ('compares players whose' in txt(p)):
  print(i,txt(p)[:220],xp(p,'.//w:instrText/text()'))
