from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from hashlib import sha256
import json,sys,os
from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
src,check,results=map(Path,sys.argv[1:])
fig=results/'heldout_comparison.png'
d=Document(src)
def para(start):
    p,=[p for p in d.paragraphs if p.text.startswith(start)]
    return p
def edit(p,old,new):
    r,=[x for x in p._p.xpath('.//w:t') if old in x.text]
    r.text=r.text.replace(old,new)
p=para("The completed fitting work used")
edit(p,"The completed fitting work","The historical Bernoulli fit")
p=para("There is also a coefficient-scale distinction")
edit(p,"No completed exact-","The exact-");edit(p,"refit to observed draft selections is reported here.","fit reported below estimates its coefficients directly from the sets of players selected.")
p=para("We also evaluated each fitted model")
edit(p,"Whether roster information improves prediction for held-out players with recorded draft outcomes remains open.","We next applied the same selection rule to recorded NBA draft outcomes.")
p=para("MOD-09 · Open dissertation prediction test.")
p.insert_paragraph_before("Predicting recorded draft outcomes for later college players",style="Heading 2")
p.insert_paragraph_before("Would knowing a player’s roster have helped us predict his draft outcome after accounting for his own scoring? We trained the models on 7,423 players whose final eligible college season in the Chapter 3 records fell in 2009–2013. Of these, 235 were drafted. We counted a selection from the calendar year of that season through the fourth year afterward, using draft records through 2025. All training outcomes were therefore observable by 2017. We evaluated the fitted models on 4,961 different players whose final seasons fell in 2018–2020. We examined 2021 separately because the college records end in that year, while some players continued their careers.")
p.insert_paragraph_before("The baseline model used each player’s scoring rate, measured in points per minute and standardized within season. The second model allowed a player’s score to fall with roster pressure. We set the contender threshold at the 90th percentile of training performance and fixed sharpness at γ = 2. We estimated temperature and the penalty from the identities of the players selected in each training cohort, given its number of selections. For the later cohorts, the training draft rate of 3.17% implied 157 places in total. This gave us a predicted selection probability for each player before using any of the later draft outcomes. In fact, 150 of these players were drafted.")
p.insert_paragraph_before("Own performance predicted substantial differences in draft prospects (Figure 4-10). Among the 932 later players in the highest scoring fifth, the model predicted an average draft probability of 11.6%. The observed share was 11.5% (107 of 932). To evaluate predictions for all players, we used the Brier score, the average squared difference between a player’s predicted probability and his outcome, coded 1 if drafted and 0 otherwise. A smaller score indicates more accurate predictions. Giving every player the training draft rate produced a score of 0.02932. Using individual scoring improved it to 0.02833.")
img=p.insert_paragraph_before(style="Illustration");img.alignment=WD_ALIGN_PARAGRAPH.CENTER
img.paragraph_format.keep_with_next=True;img.paragraph_format.line_spacing=1
shape=img.add_run().add_picture(str(fig),width=Inches(6.45))
shape._inline.docPr.set("descr","Observed and predicted draft shares by scoring fifth, and changes in held-out Brier score from adding roster information.")
cap=p.insert_paragraph_before(style="Caption");cap.paragraph_format.keep_together=True;cap.paragraph_format.keep_with_next=False
cap.add_run("Figure 4-")
field=OxmlElement("w:fldSimple");field.set(qn("w:instr")," SEQ Figure \\* ARABIC ");field.append(cap.add_run("10")._r);cap._p.append(field)
cap.add_run(". Draft prediction for held-out players.").bold=True
cap.add_run(" Left, scoring fifths use cutpoints from the training cohorts. Counts give the number of test players in each group. Right, positive values indicate improved accuracy over own scoring alone. Gains in Brier score are multiplied by 1,000 for display. The 95% intervals resample college teams with model coefficients held fixed.")
p.insert_paragraph_before("Why did the roster penalty add nothing? Consider two earlier players who scored at the same rate. A positive penalty would give the player on the more crowded roster a lower chance of being drafted. Applying that discount made the observed training selections less likely. Since the model allowed the discount to shrink all the way to zero, its best fit was λ = 0. It estimated the same temperature as the baseline (0.810) and gave every later player exactly the same probability. The tie in Figure 4-10 is exact, even before rounding.")
p.insert_paragraph_before("When we allowed the roster adjustment to go in either direction, the earlier data favored giving players on stronger rosters a higher score at a given level of own performance. Applying that adjustment to later players slightly worsened the Brier score, to 0.02885. The uncertainty interval for its gain over own scoring included zero. Using average teammate scoring likewise yielded no improvement (0.02886). For these cohorts, knowing a player’s roster did not improve average draft prediction beyond knowing his scoring rate. A completed test of predictive accuracy has narrower implications than a claim about how teammates affect players: the roster groups were observed, and the recovery experiment showed that a genuine penalty could be difficult to detect on these rosters.")
label,body=p._p.xpath('.//w:t')
label.text="MOD-09 · Open decision on predicting the contender threshold. "
note="The held-out basketball prediction test is complete (Figure 4-10). Its threshold was fixed at the training 90th percentile. Decide whether the dissertation will estimate θ or predict its location from scarcity, where that claim belongs, and how it will be evaluated on independent outcomes. The peak of a draft-rate curve is a separate prediction target."
body.text=note
hist=para("An exact-")
edit(hist,"No completed exact-","The later exact-")
edit(hist,"refit has been established in the verified record.","fit in Section 4.8 uses one observation per player and evaluates predictions on later cohorts.")
hist=para("The empirical bridge consequently")
edit(hist,"The empirical bridge consequently remains a separate methodological task. Before treating","Before treating")
edit(hist,"A refit or an explicit justification for using the earlier estimates is still required. This distinction allows the completed fitting work and mechanism experiments to be documented together while preserving the limits of what their combination currently establishes.","Section 4.8 estimates the held-out prediction models separately; the historical coefficients remain specific to their original fit.")
d.save('generated.docx')
with ZipFile(src) as s,ZipFile('generated.docx') as g,ZipFile('ready.docx','w',ZIP_DEFLATED) as out:
 fresh=set(g.namelist())-set(s.namelist())
 assert len(fresh)==1 and g.read(next(iter(fresh)))==fig.read_bytes()
 for f in s.infolist():
    out.writestr(f,(g if f.filename in ['word/document.xml','word/_rels/document.xml.rels'] else s).read(f.filename))
 for f in fresh:out.writestr(f,g.read(f))
lines=check.read_text().splitlines(True)
i,=[i for i,x in enumerate(lines) if x.startswith('- [ ] **MOD-09')]
assert lines[i+1].startswith('  - [ ] **MOD-09')
branch=src.parents[2].parent/'3-Master_Plan/Branch_Documents/Ch4-MODEL-01_fixed_rosters_and_selection.md'
assert branch.is_file()
href=os.path.relpath(branch,check.parent)
lines[i:i+2]=['- [ ] **MOD-09 · Open decision on predicting the contender threshold.** '+note+' [Fitting-methods review](Ch4_NVector_to_SVector_MLE_Bernoulli_response.md)\n',
'  - [x] **Held-out basketball prediction test.** §4.8 and Figure 4-10 report the exact-K training fit and chronological evaluation. The fitted penalty was zero. Own scoring and the penalty model gave identical predictions for all 4,961 primary test players. [Fit, figure and validation record]('+href+'#first-held-out-test-on-recorded-nba-draft-outcomes)\n']
Path('ready.md').write_text(''.join(lines))
Path('sources.json').write_text(json.dumps({str(p):sha256(p.read_bytes()).hexdigest() for p in [src,check]}))
with ZipFile('ready.docx') as z: assert z.testzip() is None
