import csv,os
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from pypdf import PdfReader
os.chdir(Path(__file__).resolve().parent)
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
path='output/pdf/Ch4_Alex.pdf'
c=Canvas(path,pagesize=(612,792))
c.setTitle('When does roster pressure change who advances?')
ink='#142C40';green='#006B58';orange='#B44914';gray='#40596B';grid='#D2DFE2'
def txt(x,y,s,font='R',size=10,color=ink,align='left'):
    w=pm.stringWidth(s,font,size)
    assert (x+w if align=='left' else x if align=='right' else x+w/2)<600,(s,w)
    c.setFillColor(HexColor(color));c.setFont(font,size)
    {'left':c.drawString,'right':c.drawRightString,'center':c.drawCentredString}[align](x,792-y,s)
def line(x,y,x2,y2,color=grid,w=.7):
    c.setLineWidth(w);c.setStrokeColor(HexColor(color));c.line(x,792-y,x2,792-y2)
def para(y,s,size=10.35,lead=14.3,font='R',col=ink):
    for l in simpleSplit(s,font,size,532):
        txt(40,y,l,font,size,col);y+=lead
    print(y-lead)
txt(40,34,'CHAPTER 4     /     SCARCITY OF DISTINCTION','B',9,green)
txt(572,34,'18 DECEMBER 2026     /     DISCUSSION WITH ALEX','B',8.2,gray,'right')
line(40,44,572,44,green,1.1)
txt(40,74,'When does roster pressure change who advances?','T',20)
para(98,'The magnitude of roster pressure and the consequences of roster pressure are two different things.',11.7,16,'B',green)
para(138,'Imagine the players ranked 81st and 82nd competing for the last place. Give both the same large penalty and their order stays the same. The player in 82nd moves ahead only if the leader’s extra penalty exceeds the performance gap between them.')
txt(40,201,'How many of the 81 places changed hands?','B',13.1)
para(220,'We grouped 3,000 simulated players into teams of 12. We selected 81 (2.7%) twice, first on performance alone, then after subtracting a team penalty. We gave stronger contenders more weight and averaged those weights over the full team to get its penalty. Each replacement counts once.',9.9,13.5)
txt(40,277,'Mean share of places changing hands','B',9.2,gray)
for x,lab,co in [(281,'Highest scores win',green),(437,'Weighted draw',orange)]:
    line(x,274,x+20,274,co,2.3)
    txt(x+25,277,lab,'B',8.8,co)
X=lambda h:75+(h-.08)/.92*482
Y=lambda p:420-p*7.65
for p in range(0,17,4):
    line(75,Y(p),557,Y(p))
    txt(66,Y(p)+3,f'{p}%','R',8.7,gray,'right')
for h,lab,align in [(.083,'0.08   Random','left'),(.25,'0.25','center'),(.5,'0.50','center'),(.75,'0.75','center'),(1,'1.00   Fully sorted','right')]:
    txt(X(h),435,lab,'R',8.5,gray,align)
for group,co in zip(series,[green,orange]):
    pts=[(X(float(r['H'])),Y(float(r['median']))) for r in group]
    c.setDash([] if co==green else [4,2.2])
    for a,b in zip(pts,pts[1:]): line(*a,*b,co,1.95)
    c.setDash([])
    c.setFillColor(HexColor(co))
    for x,y in pts:c.circle(x,792-y,2.1,fill=1,stroke=0)
txt(76,340,'8.05%','B',9,green)
txt(249,291,'14.25%','B',9,green,'center')
txt(555,402,'0%','B',9,green,'right')
txt(554,310,'12.26%','B',9,orange,'right')
txt(316,453,'Sorting by performance  /  Share of performance variation between teams','B',9,gray,'center')
para(471,'Each dot averages 600 check trials. The contender threshold was the population median. Penalty strength λ = 1, transition sharpness γ = 2 and draw temperature = 0.7. We paired draws and used 600 separate trials to choose comparison settings.',8.25,11.5,'R',gray)
line(40,505,572,505)
txt(40,526,'The selection rule changes the answer','B',12.3)
para(545,'When the highest scores won, pressure changed 6.5 names on average on random teams, 11.5 at intermediate sorting and zero at full sorting. An intermediate setting beat both extremes at all nine capacities. In a weighted draw, higher scores give better odds. Pressure can narrow score gaps and change those odds even if ranks hold. At full sorting, about 10 of 81 places still changed hands.',10,13.6)
txt(40,616,'Can we anticipate where pressure will matter most?','B',12.3)
para(635,'For the highest-score rule, we set the contender threshold using the average teammate performance of players ranked 72 to 91. Across 21 sorting settings, 13.45% of places changed hands, versus 13.48% using a search over 121 thresholds and 9.83% using capacity alone. The rule came close to the search in how many places changed hands. It did not predict who won.',10,13.6)
txt(40,705,'Where should we look for the effect in the Army?','B',12.3)
para(724,'A captain’s record may already reflect local competition for recognition. Among captains with similar prior records, does stronger competition help predict the next top rating, promotion to major, or both? We can test those outcomes separately in Vantage.',10,13.6)
line(40,760,572,760)
txt(40,772,'Source   /   Ch4-MODEL-02     •     17 December sorting and threshold simulations     •     Army tests pending','R',8.1,gray)
c.save()
pdf=PdfReader(path)
assert len(pdf.pages)==1 and '13.45%' in pdf.pages[0].extract_text()
