from pathlib import Path
p=Path('stage.py')
s=p.read_text()
s=s.replace("modify(255,' follows one such draw. At step 3,","modify(255,'Figure 4-6 shows one random assignment. Each row gives the probabilities before the draw and shows the teams after the draw.')\ninsertpara(P[258],'At step 3,").replace("raising its mean to +0.9.',6)","raising its mean to +0.9.',P[227])")
s=s.replace("assert txt(P[255]).startswith('Figure 4-6 follows')","""assert txt(P[255]).startswith('Figure 4-6 shows')
pr=P[257].find(w('pPr'))
oldpr=deepcopy(pr)
pr.insert(1,E.Element(w('keepLines')))
change=rev('pPrChange');change.append(oldpr);pr.append(change)""")
s=s.replace('for i,e in enumerate(body) if not 218<=i<=289 or i in [256,257]', 'for i,e in enumerate(P) if not 218<=i<=289 or i==256').replace('assert E.fromstring(src.read',"""assert all(xml(x)==xml(y) for x,y in zip(P[257][1:],ob[257][1:]))
 assert E.fromstring(src.read""")
p.write_text(s)
p=Path('preview.py');s=p.read_text().replace("with ZipFile('preview.docx'",'''# Keep saved display values of affected Word references for the print copy only.
for para in allx('//w:p[.//w:instrText]'):
 if any('REF ' in (t.text or '') for t in para.xpath('.//w:instrText',namespaces=ns)):
  for a in para.xpath('.//w:fldChar|.//w:instrText',namespaces=ns):clear(a)
with ZipFile('preview.docx' ''')
p.write_text(s)
