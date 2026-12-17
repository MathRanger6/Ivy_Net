"""Print Chapter 4's running explanation and produce the identical Markdown section for the branch.
After a question, edit the reading source once. Run this with an empty staging folder.
Compare the staged Word file to the working copy for hand edits before replacing it.
Only the block between the two reading-copy markers can be updated automatically.
The dated Army predictions are separate and never regenerated here.
"""
from pathlib import Path
from docx import Document
from docx.shared import Inches,Pt,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH as PA,WD_TAB_ALIGNMENT as T
from docx.enum.table import WD_TABLE_ALIGNMENT as TA,WD_CELL_VERTICAL_ALIGNMENT as VA
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.text.run import Run
import argparse,re
ap=argparse.ArgumentParser()
ap.add_argument('source',type=Path)
ap.add_argument('stage',type=Path)
ap.add_argument('--branch',type=Path,help='If supplied, stage a refresh of the marked section only.')
args=ap.parse_args()
args.stage.mkdir(parents=True,exist_ok=True)
p=args.source.read_text().strip()
title=p.splitlines()[0][2:]
start='<!-- BEGIN CH4 READING COPY -->'
end='<!-- END CH4 READING COPY -->'
block=start+'\n'+re.sub(r'^(#+) ',r'#\1 ',p,flags=re.M)+'\n'+end
(args.stage/'reading_block.md').write_text(block+'\n')
if args.branch:
    prior=args.branch.read_text()
    assert prior.count(start)==prior.count(end)==1 and args.stage.resolve()!=args.branch.parent.resolve()
    (args.stage/args.branch.name).write_text(prior.split(start)[0]+block+prior.split(end)[1])
doc=Document()
doc.core_properties.title=title
doc.core_properties.author='Charles Levine'
doc.core_properties.subject='Chapter 4 in plain English. Performance, recognition and advancement'
sec=doc.sections[0];sec.page_width=Inches(8.5);sec.page_height=Inches(11)
sec.left_margin=sec.right_margin=Inches(1)
sec.top_margin=sec.bottom_margin=Inches(.91)
sec.header_distance=sec.footer_distance=Inches(.49)
ink='162B3B';muted='465B69';teal='006660'
def color(v):return RGBColor.from_string(v)
def w(parent,tag,**kw):
    e=OxmlElement('w:'+tag)
    for k,v in kw.items():e.set(qn('w:'+k),str(v))
    parent.append(e);return e
for name,sz,weight in [('Normal',12,False),('Title',19,True),('Heading 1',15,True),('Heading 2',13,True)]:
    s=doc.styles[name];s.font.name='Times New Roman';s.font.size=Pt(sz);s.font.bold=weight;s.font.color.rgb=color('000000')
    rf=s.element.get_or_add_rPr().rFonts
    for k in list(rf.attrib.keys()):
        if 'theme' in k.lower():del rf.attrib[k]
    for e in s.element.xpath('w:pPr/w:pBdr|w:rPr/w:spacing'):e.getparent().remove(e)
    pf=s.paragraph_format;pf.space_before=Pt(0 if name in ['Normal','Title'] else 9)
    pf.space_after=Pt(5);pf.line_spacing=1.055;pf.widow_control=True;pf.keep_with_next=name!='Normal'
def f(p,txt,sz=10,bold=False,clr=muted):
    r=p.add_run(txt);r.font.name="Times New Roman";r.font.color.rgb=color(clr);r.bold=bold;r.font.size=Pt(sz);return r
def pagefield(p,k):
    fld=w(p._p,'fldSimple',instr=k)
    r=w(fld,'r');w(w(r,'rPr'),'sz',val='20');w(r,'t').text='1'
hp=sec.header.paragraphs[0];hp.style='Normal';hp.paragraph_format.tab_stops.add_tab_stop(Inches(6.5),T.RIGHT)
f(hp,"CHAPTER 4     SCARCITY OF DISTINCTION",9,True,teal);f(hp,"\t"+p.splitlines()[3].replace('Last updated ',''),10)
fp=sec.footer.paragraphs[0];fp.style='Normal';fp.paragraph_format.tab_stops.add_tab_stop(Inches(6.5),T.RIGHT)
f(fp,"Charles Levine     "+title,10);f(fp,"\t",10);pagefield(fp,"PAGE");f(fp," of ");pagefield(fp,'NUMPAGES')
def inline(pa,txt,sz=12,clr='000000',bold=False):
    for val in re.split(r'(\*\*[^*]+\*\*|\[[^\]]+\]\([^)]+\)|\$[^$]+\$)',txt):
        if not val:continue
        if val.startswith('**'):f(pa,val[2:-2],sz,True,clr)
        elif val.startswith('['):
            lab,ref=val[1:-1].split('](')
            tag=OxmlElement('w:hyperlink')
            tag.set(qn('r:id'),pa.part.relate_to(ref,RT.HYPERLINK,is_external=True))
            r=f(pa,lab,sz,bold,teal);r.underline=True;tag.append(r._r);pa._p.append(tag)
        elif val.startswith('$'):
            label={r'\theta':'θ',r'\lambda':'λ',r'\gamma':'γ','K':'K'}[val[1:-1]]
            r=f(pa,label,sz,bold,clr);r.italic=True
        else:f(pa,val,sz,bold,clr)
def table(txt):
    rows=[[c.strip() for c in l.strip('|').split('|')] for l in txt.splitlines()]
    align=[v.endswith(':') for v in rows[1]]
    key=rows[0][0]
    widths={'Stage':[1.15,2.05,3.30],'Quantity':[1.55,4.95],'Draft rule':[1.91,4.59],
            'What the model had to estimate':[4.95,1.55],'Purpose':[2.44,1.70,.89,1.47]}[key]
    tab=doc.add_table(rows=len(rows)-1,cols=len(widths));tab.autofit=False;tab.alignment=TA.CENTER
    for c,width in zip(tab.columns,widths):c.width=Inches(width)
    pad=w(tab._tbl.tblPr,'tblCellMar')
    for k,v in [('top',64),('bottom',64),('left',90),('right',90)]:w(pad,k,w=v,type="dxa")
    for i,rr in enumerate([rows[0]]+rows[2:]):
        row=tab.rows[i];rp=row._tr.get_or_add_trPr();w(rp,'cantSplit')
        if i==0:w(rp,'tblHeader')
        assert len(rr)==len(widths)
        for j,value in enumerate(rr):
            c=row.cells[j];c.width=Inches(widths[j]);c.vertical_alignment=VA.CENTER
            w(c._tc.get_or_add_tcPr(),'shd',val='clear',fill='1A4254' if not i else ('E9F1F3' if i%2 else 'F6F9F9'))
            cp=c.paragraphs[0];pf=cp.paragraph_format;pf.space_after=pf.space_before=Pt(0)
            pf.keep_with_next=i<len(rows)-2;pf.keep_together=True;pf.line_spacing=1.04
            cp.alignment=PA.RIGHT if align[j] else PA.LEFT
            inline(cp,value,11,ink if i else 'FFFFFF',i==0 or j==0)
for txt in re.split(r'\n\n+',p):
    if txt.startswith('# '):
        doc.add_paragraph(title,style='Title')
    elif txt.startswith('**Chapter 4 in plain English**'):
        pa=doc.add_paragraph();pa.paragraph_format.keep_with_next=True
        f(pa,"Chapter 4 in plain English",12,True,teal)
    elif txt.startswith('## '):
        pa=doc.add_paragraph(txt[3:],style="Heading 1")
    elif txt.startswith('|'):table(txt)
    elif txt.startswith('- '):
        for item in txt.splitlines():
            pa=doc.add_paragraph(style='List Bullet');inline(pa,item[2:])
    elif txt.startswith('> '):
        pa=doc.add_paragraph();pa.paragraph_format.left_indent=Inches(.18);inline(pa,txt[2:],12,teal,True)
    else:
        pa=doc.add_paragraph()
        if pa._p.getprevious() is not None and pa._p.getprevious().tag==qn("w:tbl"):pa.paragraph_format.space_before=Pt(7)
        if txt.startswith('['):inline(pa,txt,10.5)
        else:inline(pa,txt)
        if txt.startswith(("Opportunity matters","**Did pressure","**The question to carry","Keep three events","We also compared","The earlier data favored")):pa.paragraph_format.keep_together=True
        if txt.startswith("Keep three events"):pa.paragraph_format.keep_with_next=True
doc.save(args.stage/(args.source.stem+'.docx'))

