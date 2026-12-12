from pathlib import Path
import re, html
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, KeepInFrame
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_LEFT

root = Path(__file__).resolve().parents[2]
src = root / 'Dissertation_Desk_Guide.md'
dest = root / 'Dissertation_Desk_Guide.pdf'
styles = {
 'title': ParagraphStyle('title', fontName='Helvetica-Bold', fontSize=21, leading=24, textColor=HexColor('#17324d'), spaceAfter=8),
 'h2': ParagraphStyle('h2', fontName='Helvetica-Bold', fontSize=16, leading=19, textColor=HexColor('#17324d'), spaceAfter=9, keepWithNext=True),
 'h3': ParagraphStyle('h3', fontName='Helvetica-Bold', fontSize=11, leading=14, textColor=HexColor('#17324d'), spaceBefore=8, spaceAfter=4, keepWithNext=True),
 'body': ParagraphStyle('body', fontName='Helvetica', fontSize=10, leading=12.4, spaceAfter=6),
 'bullet': ParagraphStyle('bullet', fontName='Helvetica', fontSize=10, leading=12.4, spaceAfter=4, leftIndent=9, firstLineIndent=-7),
}
def rich(s):
    s = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'\1', s)
    s = html.escape(s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'`([^`]+)`', r'<font size="9">\1</font>', s)
    return s
story=[]
for block in src.read_text().split('\n\n'):
    if not block.strip(): continue
    if block.strip() == '<!-- PAGEBREAK -->':
        story.append(PageBreak()); continue
    for line in block.splitlines():
        if line.startswith('# '): style='title'; line=line[2:]
        elif line.startswith('## '): style='h2'; line=line[3:]
        elif line.startswith('### '): style='h3'; line=line[4:]
        elif line.startswith('- '): style='bullet'; line='- '+line[2:]
        else: style='body'
        story.append(Paragraph(rich(line),styles[style]))
def decorate(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(HexColor('#b9c8d7')); canvas.line(42,35,570,35)
    canvas.setFont('Helvetica',8); canvas.setFillColor(HexColor('#4b5e6f'))
    canvas.drawString(42,23,'Dissertation desk guide | Working map | 10 December 2026')
    canvas.drawRightString(570,23,str(doc.page))
    canvas.restoreState()
doc=SimpleDocTemplate(str(dest), pagesize=(612,792), rightMargin=42,leftMargin=42,topMargin=34,bottomMargin=45,
 title='Dissertation desk guide: story, plots, and measurement decisions',author='Charles Levine / NVECTOR')
pages = [[]]
for item in story:
    if isinstance(item, PageBreak): pages.append([])
    else: pages[-1].append(item)
fitted = []
for i, items in enumerate(pages):
    if i: fitted.append(PageBreak())
    fitted.append(KeepInFrame(516,701,items,mode='shrink',hAlign='LEFT',vAlign='TOP'))
doc.build(fitted,onFirstPage=decorate,onLaterPages=decorate)
print(dest)
