import csv,os
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from pypdf import PdfReader
os.chdir(Path(__file__).resolve().parents[2])
for k,font in [('R','Verdana'),('B','Verdana Bold'),('T','Georgia Bold')]:
    pm.registerFont(TTFont(k,'/System/Library/Fonts/Supplemental/'+font+'.ttf'))
def rows(name):
    with open('../20261217_assortativity/'+name+'.csv') as f: return list(csv.DictReader(f))
series=[[r for r in rows('results') if r['K']=='81' and float(r['temperature'])==t] for t in [0,.7]]
assert [len(l) for l in series]==[21,21]
check=[r for r in rows('endpoint_tests') if r['rule']=='median' and float(r['temperature'])==0]
assert len(check)==9 and all(r['clears_both']=='1' for r in check)
r=next(r for r in check if r['K']=='81')
assert [round(float(r[k])*0.81,1) for k in ('random','interior','sorted')]==[6.5,11.5,0]
v=next(r for r in rows('prediction_check') if r['K']=='81' and float(r['temperature'])==0)
assert [round(float(v[k]),2) for k in ['capacity','predicted','optimized']]==[9.83,13.45,13.48]
path='tmp/pdfs/section6.pdf'
c=Canvas(path,pagesize=(612,792))
c.setTitle('The scarcity of positive distinction | Talking points for Alex')
ink='#142C40';green='#006B58';orange='#B44914';gray='#40596B';grid='#D2DFE2'
def txt(x,y,s,font='R',size=10,color=ink,align='left'):
    w=pm.stringWidth(s,font,size)
    assert (x+w if align=='left' else x if align=='right' else x+w/2)<600,(s,w)
    c.setFillColor(HexColor(color));c.setFont(font,size)
    {'left':c.drawString,'right':c.drawRightString,'center':c.drawCentredString}[align](x,792-y,s)
def line(x,y,x2,y2,color=grid,w=.7):
    c.setLineWidth(w);c.setStrokeColor(HexColor(color));c.line(x,792-y,x2,792-y2)
txt(39,31,'CHAPTER 4    /    TALKING POINTS FOR ALEX','B',9,green)
txt(573,31,'18 DECEMBER 2026','B',9,gray,'right')
line(39,42,573,42,green,1.3)
y=70
idx=0
for s in Path("Ch4_Alex_Talking_Points.md").read_text().strip().split('\n\n'):
    s=s.strip()
    if s.startswith('# '):
        txt(39,y,s[2:],'T',22.7)
        y+=23
    elif s.startswith('## '):
        idx+=1
        y+=5
        txt(39,y,str(idx).zfill(2),'B',12.5,green)
        txt(68,y,s[3:],'T',14.1)
        y+=19
    else:
        emph=s.startswith('**')
        if emph:s=s.strip('*')
        x=68 if idx else 39
        font='B' if emph else 'R'
        size=10.6 if idx else 10.7
        lead=14.1 if idx else 14.4
        for l in simpleSplit(s,font,size,573-x):
            txt(x,y,l,font,size,green if emph else ink)
            y+=lead
        y+=7
    print(idx, y)
line(39,752,573,752)
txt(39,769,'Ch4-MODEL-02    /    Simulated selection results and an Army question for Vantage','R',8.5,gray)
c.showPage()
txt(39,31,'CHAPTER 4    /    TALKING POINTS FOR ALEX','B',9,green)
txt(573,31,'18 DECEMBER 2026','B',9,gray,'right')
line(39,42,573,42,green,1.3)
txt(39,72,'Why did more places change hands as overlap fell?','T',19.2)
txt(39,95,'3,000 simulated players    /    250 teams of 12    /    81 places    /    600 independent check trials','R',10,gray)
def para(y,s,size=10.45,lead=14.2,col=ink):
    for l in simpleSplit(s,'R',size,534):
        txt(39,y,l,'R',size,col);y+=lead
    print('last',y-lead)
para(119,'Start with random teams on the left of each plot. As we move right, we group players of similar ability together. At full sorting, the best 12 form one team, the next 12 form another, and so on.')
cols=[green,orange,ink]
def marker(x,y,i,r=2.1):
    c.setFillColor(HexColor(cols[i]))
    if i==0:c.circle(x,792-y,r,fill=1,stroke=0)
    else:c.rect(x-r,792-y-r,2*r,2*r,fill=1,stroke=0)
for i,(x,label) in enumerate([(39,'Highest scores win'),(202,'Weighted draw'),(349,'All players (right plot only)')]):
    if i==2:c.setDash([5,3])
    line(x,161,x+22,161,cols[i],1.9)
    c.setDash([])
    if i<2:marker(x+11,161,i,2.7)
    txt(x+29,164,label,'B',9.3,cols[i])
def plot(left,right,right_plot):
    top,base=221,388
    X=lambda h:left+(float(h)-.065)/.945*(right-left)
    Y=lambda a:base-(base-top)*float(a)/(235 if right_plot else 16.5)
    txt(left-2,196,'Other teams spanning the score' if right_plot else 'Places changing hands','B',11.6)
    for y in ([0,50,100,150,200] if right_plot else [0,4,8,12,16]):
        line(left,Y(y),right,Y(y))
        txt(left-7,Y(y)+3,str(y)+('' if right_plot else '%'),'R',9,gray,'right')
    for h,l in [(.083,'.08'),(.2,'.20'),(.4,'.40'),(.6,'.60'),(.8,'.80'),(1,'1.00')]:
        txt(X(h),405,l,'R',8.65,gray,'center')
    txt((left+right)/2,423,'Realized sorting','B',9.5,gray,'center')
    for i in range(3 if right_plot else 2):
        data=series[i%2]
        key=('all_other' if i==2 else 'margin_other') if right_plot else 'median'
        points=[(X(row['H']),Y(row[key])) for row in data]
        if not right_plot:
            c.setFillColor(HexColor(['#c2e0d6','#f3d5be'][i]))
            poly=[(X(row['H']),792-Y(row['median_lo'])) for row in data]+[(X(row['H']),792-Y(row['median_hi'])) for row in reversed(data)]
            p=c.beginPath();p.moveTo(*poly[0])
            for pt in poly[1:]:p.lineTo(*pt)
            p.close();c.drawPath(p,fill=1,stroke=0)
        if i==2:c.setDash([5,3])
        for a,b in zip(points,points[1:]):line(*a,*b,cols[i],1.8)
        c.setDash([])
        if i!=2:
            for a,b in points:marker(a,b,i,1.95)
        if not right_plot:
            row=next(j for j in data if float(j['a'])==[.6,.925][i])
            xx,yy=X(row['H']),Y(row[key])
            c.setFillColor(HexColor('#ffffff'));c.circle(xx,792-yy,5,fill=1,stroke=0)
            marker(xx,yy,i,3.6)
            txt(xx,yy-10,f"{float(row[key]):.2f}%",'B',9.3,cols[i],'center')
            if i==0:
                x0,y0=points[0]
                line(x0+2,y0-1,x0+20,y0-14,green,.7)
                txt(x0+22,y0-14,'8.05%','B',9.3,green)
        else:
            xx,yy=points[0]
            txt(xx+2,yy-9,f"{float(data[0][key]):.1f}",'B',9.5,cols[i])
            if i==0:
                row=next(j for j in data if float(j['a'])==.6)
                xx,yy=X(row['H']),Y(row[key])
                c.setFillColor(HexColor('#ffffff'));c.circle(xx,792-yy,5,fill=1,stroke=0)
                marker(xx,yy,i,3.6)
                txt(xx,yy-11,f"{float(row[key]):.1f}",'B',9.5,green,'center')
plot(68,286,False)
plot(346,565,True)
line(39,440,573,440)
txt(39,462,'Read the green curves together','T',14.1)
para(482,'The left plot shows the share of 81 places that changed hands when we applied roster pressure. For the right plot, take the 10 players on each side of the original cutoff. Count how many other teams span each player’s performance, then average those 20 counts.',10.25,13.7)
para(534,'A player at 1.5 falls inside a team’s range of 1.0 to 1.8, even if nobody on that team scores exactly 1.5.',10,13.6,gray)
txt(39,564,'Overlap fell from 69.3 to 49.8 teams. Replacements rose from 8.05% to 14.25%.','B',11.1,green)
txt(39,592,'Why the middle matters','T',14.1)
para(612,'Random teams overlap widely, but players near the cutoff face fairly similar pressure. At full sorting, teams differ sharply, but players 81 and 82 are on the same team. They face exactly the same penalty. Both green curves reach zero.',10.3,13.7)
para(665,'At intermediate sorting, there is enough overlap for similarly talented players to land on different teams, and enough variation in pressure to change who wins the last place. This could explain the inverted U. We still need to test overlap independently of sorting.',10.3,13.7)
para(724,'Large markers show settings chosen in 600 separate search trials. Shading shows pointwise 95% intervals. The threshold is the population median. Penalty strength λ = 1, sharpness γ = 2 and draw temperature = 0.7.',8.65,11.7,gray)
line(39,752,573,752)
txt(39,769,'Ch4-MODEL-02    /    Sorting and overlap    /    21 sorting settings along each curve','R',8.5,gray)
c.save()
pdf=PdfReader(path)
assert len(pdf.pages)==2 and '13.45%' in pdf.pages[0].extract_text() and '69.3' in pdf.pages[1].extract_text()
