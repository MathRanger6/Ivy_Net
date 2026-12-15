from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from copy import deepcopy
import hashlib,json,sys
m=Path(sys.argv[1]);ch=m/'04_Model';doc=ch/'drafts/Ch4_Model_Shared_Working_Draft.docx';ck=ch/'notes/Chapter_4_Open_Work_Checklist.md';gd=ck.with_name('Chapter_4_Desk_Guide.md')
Path('sources.json').write_text(json.dumps({str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in (doc,ck,gd)}))
with ZipFile(doc) as z:d=E.fromstring(z.read('word/document.xml'))
ns=d.nsmap
def xp(p,s):return p.xpath(s,namespaces=ns)
ps=xp(d,'//w:body/w:p')
def txt(p):return ''.join(xp(p,'.//w:t/text()'))
def pick(t):
 a=[p for p in ps if txt(p).startswith(t)];assert len(a)==1,t;return a[0]
def edit(p,old,new):
 a=[n for n in xp(p,'.//w:t') if old in n.text];assert len(a)==1,old;a[0].text=a[0].text.replace(old,new)
def w(n):return '{'+ns['w']+'}'+n
def newpara(template,t):
 p=E.Element(w('p'));p.append(deepcopy(template.find(w('pPr'))));E.SubElement(E.SubElement(p,w('r')),w('t')).text=t;return p
setup=pick('We can also examine selection within');img=setup.getnext();cap=img.getnext();assert xp(img,'.//w:drawing') and txt(cap).startswith('Figure 4-5 Draft')
note=cap.getnext();assert 'MOD-05' in txt(note)
# Keep the bookmarked historical caption and all figure references stable on field refresh.
seq=xp(cap,'.//w:instrText')[0];seq.text=seq.text.replace('SEQ Figure','SEQ AppendixHistoricalFigure '+chr(92)+'r 5')
six=pick('Figure 4-6.');seq=xp(six,'.//w:instrText')[0];seq.text=seq.text.replace('SEQ Figure','SEQ Figure '+chr(92)+'r 6')
app=pick('Sources for the equations');heading=newpara(pick('Why a shared penalty cancels'),'Draft outcomes in the historical player-season sample')
app.addprevious(heading)
for el in (setup,img,cap,note):app.addprevious(el)
edit(setup,'We can also examine selection within two differently defined bands of strong individual performance. ','An earlier basketball analysis used the player-season as its unit of observation. ')
edit(setup,'This illustration uses a different population from the preceding figure: it includes','The historical sample includes')
p=pick('The nine-player example shows');edit(p,'The nine-player example shows how a change in standing can cost someone the last available place. To examine how often this occurs on actual rosters under the model, we returned to the 2009–2021 basketball cohort from Chapter 3.','Figure 4-4 shows how often players in different peer environments were drafted. To ask whether roster pressure could change who received a place, we held each player’s scoring rate and teammates fixed and replayed selection with and without a roster penalty. We used the same 2009–2021 basketball cohort from Chapter 3.')
edit(p,'had a recorded draft selection.','had a draft selection recorded through 2021.')
old='Review the corrected stochastic benchmark and decide placement of Figures 4-3 through 4-5 and 4-7 through 4-8.';new='Review the corrected stochastic benchmark and decide placement of Figures 4-3, 4-4, 4-7 and 4-8.'
edit(pick('Decision for Charles and Alex (MOD-08)'),old,new)
check=ck.read_text().replace(old,new).replace('§4.5, Figure 4-5.','Appendix 4A, historical Figure 4-5.');guide=gd.read_text()
a='First candidate to move is the historical **4-5**. It switches to repeated 2011–2021 player-seasons on teams with a draftee. Keep **4-5a** for the fixed-roster pressure comparison and **4-5b** for temperature. They return to the same 22,795-player cohort.'
assert a in guide
guide=guide.replace(a,'Historical **4-5** is in Appendix 4A with its sample definition and caption. Section 4.5 proceeds directly from **4-4** to **4-5a** (fixed-roster pressure comparison) and **4-5b** (temperature) on the original 22,795-player cohort.')
link='../..'+'/03_Data_and_Empirics/notes/20261210_Ch3_NVECTOR_epoch_9_25_exploratory.md'
cohort='The fixed-roster figures use 22,795 players from 2009–2021 and 615 draft selections recorded through 2021. For Figure 4-10, the same college records were linked to draft outcomes through 2025, yielding 688 selections across the full cohort before training and test restrictions. The separate 2009–2025 college sample contains 28,355 players and 795 recorded selections. Its recent final seasons have incomplete draft follow-up.'
guide=guide.replace('## Figure and back-matter','## Which basketball data are in the figures?\n\n'+cohort+' The expanded college sample is available for a later sensitivity comparison. [Expanded-sample handoff]('+link+')\n\n## Figure and back-matter')
check=check.replace('## Evidence already in hand','- [x] **MOD-08 · Historical Figure 4-5 placement.** The player-season figure and its caption are in Appendix 4A. Figures 4-5a and 4-5b remain in §4.5.\n\n## Basketball data scope\n\n'+cohort+' A rerun on the expanded college seasons is an optional extension under MOD-12. If pursued, specify how recent players with incomplete follow-up enter the comparison. [Expanded-sample handoff]('+link+')\n\n## Evidence already in hand')
Path('guide.md').write_text(guide);Path('check.md').write_text(check)
with ZipFile(doc) as src,ZipFile('ready.docx','w') as dst:
 for ob in src.infolist():dst.writestr(ob,E.tostring(d,encoding='UTF-8',xml_declaration=True,standalone=True) if ob.filename=='word/document.xml' else src.read(ob))
assert cap.getprevious() is img and img.getprevious() is setup
assert (gd.parent/link).resolve().exists()
