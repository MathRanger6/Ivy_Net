from pathlib import Path
from xml.sax.saxutils import escape
import re
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.lib.colors import HexColor
from pypdf import PdfReader
p=Path(__file__).resolve().parent
src=p/'MBB-TOP7-01_rollup.md'
body=src.read_text()
items=re.findall(r'^- \*\*(.*?)\*\* (.+)$',body,re.M)
assert len(items)==10
pdf=p/'MBB-TOP7-01_rollup.pdf'
c=Canvas(str(pdf),pagesize=letter)
c.setTitle('MBB-TOP7-01 | Basketball exploration rollup')
for i,group in enumerate((items[:5],items[5:])):
 c.setFillColor(HexColor('#354b5b')); c.setFont('Helvetica',10);c.drawString(48,750,'BASKETBALL  /  MBB-TOP7-01                                   10–11 December 2026')
 c.setFillColor(HexColor('#182e40'));c.setFont('Helvetica-Bold',20)
 c.drawString(48,714,['The top 7% and the draft','Playing time and peer comparisons'][i])
 y=679
 for h,s in group:
  para=Paragraph('<b>'+escape(h)+'</b> '+escape(s),ParagraphStyle('bullet',fontName='Times-Roman',fontSize=12,leading=16))
  _,height=para.wrap(491,670)
  c.circle(53,y-8,2,fill=1,stroke=0);para.drawOn(c,67,y-height);y-=height+17
 assert y>42,(i,y)
 c.setFont('Helvetica',9);c.drawRightString(564,32,f'{i+1} / 2');c.showPage()
c.save()
reader=PdfReader(pdf)
assert len(reader.pages)==2
for i,pg in enumerate(reader.pages):
 assert items[i*5][0][:10] in pg.extract_text() and items[i*5+4][0][:10] in pg.extract_text()
print('Verified two pages and final bullet on each.')

