from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256
from copy import deepcopy
from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_COLOR_INDEX
from docx.shared import Inches, Pt
from docx.table import Table
from docx.text.paragraph import Paragraph
from lxml import etree
import json, os
out=Path(__file__).resolve().parent
root=out.parents[4]
model=root/'5-Manuscript/04_Model'
src=model/'drafts/Ch4_Model_Shared_Working_Draft.docx'
check=model/'notes/Chapter_4_Open_Work_Checklist.md'
plots=root/'3-Master_Plan/VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters'
doc=Document(src)
def locate(exact):
    hits=[p for p in doc.paragraphs if p.text==exact]
    assert len(hits)==1,exact
    return hits[0]
sec6=locate("Generating artificial groups with controlled sorting")
app=locate("Technical qualifications and the historical fitting record")
def body(text):
    return sec6.insert_paragraph_before(text)
def figure(filename,letter,title,caption):
    para=sec6.insert_paragraph_before(style="Illustration")
    para.alignment=WD_ALIGN_PARAGRAPH.CENTER
    para.paragraph_format.keep_with_next=True
    para.paragraph_format.line_spacing=1
    inline=para.add_run().add_picture(str(plots/filename),width=Inches(6.45))
    inline._inline.docPr.set("descr",title)
    para=sec6.insert_paragraph_before(style="Caption")
    para.paragraph_format.keep_together=True
    para.paragraph_format.keep_with_next=False
    para.add_run("Figure 4-")
    field=OxmlElement("w:fldSimple")
    field.set(qn("w:instr")," SEQ Figure \\c ")
    run=para.add_run("5")
    field.append(run._r)
    para._p.append(field)
    para.add_run(letter+". "+title+".").bold=True
    para.add_run(" "+caption)
heading=sec6.insert_paragraph_before("Selection on fixed basketball rosters",style="Heading 2")
body("We returned to the 2009–2021 cohort from Chapter 3 to ask whether the same players would receive the available places if roster pressure entered the selection decision. Each of the 22,795 candidates appears once, in his final eligible season, with his observed scoring rate and teammates. We awarded 615 places across the pooled cohort, matching the total number of recorded draft selections. We followed two groups of scorers particularly closely: the 3,342 players who scored between one and two standard deviations above their season’s mean points per minute and the 733 who scored between two and three. Within each band, eight equal-width intervals group players by the average standardized scoring rate of their teammates, excluding the focal player.")
body("We replayed selection first using own performance alone (λ = 0), then applying a roster penalty (λ = 0.5 or 1). The penalty used the average competitive relevance of the entire team, including the focal player. We set the relevance midpoint at the 90th percentile of candidate performance, sharpness at γ = 2 and selection temperature at 0.7. Within each replay, each player received the same random draw under all three rules. Thus a change in the list of winners can be traced to the change in scoring rule. We repeated this comparison 12,000 times, drawing anew for each replay.")
figure("20261214_lambda/fixed_roster_lambda_EW8.png","a","Roster pressure and selection on fixed teams","Upper panels show the observed draft shares and mean simulated selection rates. Lower panels give the paired percentage-point change from λ = 0. Counts below each bin give observed selections and players. Whiskers are pointwise 95% Wilson intervals for observed shares. Shading gives 95% Monte Carlo intervals for simulated means at the stated settings.")
body("Applying the full reference penalty (λ = 1) changed who received an average of 16.39 of the 615 places. Yet the selection rates of the two strongest-peer groups in the upper scoring band ended almost level (Figure 4-5a). In the next-to-last bin, the modeled rate fell from 23.33% to 20.36%. In the last bin it fell from 24.40% to 20.26%. Both groups lost ground. Their final rates describe the difference between two groups, whereas the number of places changing hands records the consequences for individual players across the whole field.")
body("Selection temperature determines how reliably that score adjustment affects advancement. We held the rosters, the contender rule and the 615 places fixed and repeated the comparison with pressure off and on at each of three temperatures (Figure 4-5b). Counting pressure changed about 23 winners at the lowest temperature, 16 at the reference temperature and 5 at the highest. For the 25 upper-band players in the strongest peer environment, the corresponding reductions in modeled selection were 11.13, 4.13 and 0.39 percentage points. The same roster adjustment carried more weight when selection followed scores more closely.")
figure("20261214_temperature/paired_temperature_effect_EW8.png","b","Sensitivity of the roster penalty to selection temperature","Each curve gives the change in modeled selection rate when pressure is introduced (λ = 1 versus λ = 0) at the indicated temperature. Positive values indicate a gain in selection probability. Bands, peer bins and player counts are the same as in Figure 4-5a. Shading gives pointwise 95% Monte Carlo intervals for the paired means.")
lead=body("Three further comparisons varied one aspect of competition at a time. Each used the same players and teams, allowing us to trace which changes affected the number of places awarded and which changed how players competed for them.")
lead.paragraph_format.keep_with_next=True
rows=[("Setting varied","Consequence for selection"),("Contender threshold (θ)","Raising the threshold from the 80th to the 98th percentile reduced pressure on every team. Among 2–3 SD scorers, the modeled selection gap from the weakest to the strongest peer group narrowed from 6.66 to 2.26 percentage points."),("Transition sharpness (γ)","With the threshold fixed, moving from γ = 2 to either 0.5 or 8 changed about ten winners per replay. The last two upper-band peer groups remained within one-third of a percentage point at all three settings."),("Places available (K)","At 308, 615 and 1,230 pooled places, pressure changed about 9, 16 and 30 winners, respectively. The share of places changing hands fell from 2.80% to 2.45% as capacity expanded.")]
tbl=doc.add_table(rows=len(rows),cols=2)
sec6._p.addprevious(tbl._tbl)
tbl.autofit=False
for j,w in enumerate([1.52,4.93]):
    tbl.columns[j].width=Inches(w)
for i,values in enumerate(rows):
    tbl.rows[i]._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
    for j,t in enumerate(values):
        cell=tbl.cell(i,j);cell.width=tbl.columns[j].width
        para=cell.paragraphs[0];f=para.paragraph_format;f.space_before=Pt(3);f.space_after=Pt(3);f.line_spacing=1.05
        f.keep_with_next=(i==0)
        run=para.add_run(t);run.bold=(i==0);run.font.size=Pt(10)
        if i==0:
            shading=OxmlElement('w:shd');shading.set(qn('w:fill'),'E7EBEE');cell._tc.get_or_add_tcPr().append(shading)
tbl.rows[0]._tr.get_or_add_trPr().append(OxmlElement('w:tblHeader'))
body("The replay demonstrates how the scarcity of distinction can change who advances. Its empirical limit is visible in the last two peer groups of the upper scoring band. At low temperature, pressure reduced selection for the same 25 players by 11.13 percentage points. With pressure applied to both groups, however, the modeled rate declined by only 1.20 points from the next-to-last bin to the last. The observed decline was 15.26 points, from 10 selections among 43 players to 2 among 25. The latter group’s 8% draft share has a 95% interval of 2.2% to 25.0%, and median playing time differed between the groups (892 and 340 season minutes). The replay establishes a mechanism that can change winners. How well it predicts actual selections remains an empirical question.")
# Update the one later sentence that described the newly completed replay as outstanding.
matches=doc.element.body.xpath('.//w:t[starts-with(text(),". It should not be mistaken for a completed systematic simulation")]')
assert len(matches)==1
matches[0].text=". The fixed-roster replay in Section 4.5 follows those changes through to selection within the two observed performance bands. It varies one setting at a time. Interactions among the parameters and prediction on new observations remain open."
scope="MOD-09 · Open dissertation prediction test"
note="Does roster pressure improve prediction of actual draft selections beyond own performance alone? Define the eligible pool, capacity and evaluation measure in advance. Estimate the performance-only and roster-adjusted models on training data using selection without replacement. Compare their predicted inclusion probabilities on the same held-out players or cohorts with complete draft follow-up. Record where the test will be reported. The replay in Section 4.5 demonstrates the mechanism under specified settings."
para=app.insert_paragraph_before()
label=para.add_run(scope+". ");label.bold=True;label.font.highlight_color=WD_COLOR_INDEX.YELLOW
para.add_run(note)
doc.save(out/'generated.docx')
# Preserve original package parts verbatim except the edited body and image relationships.
from zipfile import ZIP_DEFLATED
with ZipFile(src) as before, ZipFile(out/'generated.docx') as after, ZipFile(out/'ready.docx','w',ZIP_DEFLATED) as dest:
    fresh=set(after.namelist())-set(before.namelist())
    assert len(fresh)==2 and all(x.startswith('word/media/') for x in fresh)
    for item in before.infolist():
        name=item.filename
        dest.writestr(item,(after if name in ('word/document.xml','word/_rels/document.xml.rels') else before).read(name))
    for name in sorted(fresh): dest.writestr(name,after.read(name))
original=check.read_text()
tag='- [ ] **MOD-09 · '
lines=original.splitlines(keepends=True);i=next(i for i,x in enumerate(lines) if x.startswith(tag))
lines[i+1:i+1]=['  - [ ] **'+scope+'.** '+note+'\n']
text=''.join(lines).replace('The draft itself flags the stochastic, fixed-own-performance comparison as a separate task.','The stochastic, fixed-roster comparison now appears in §4.5 with Figures 4-5a and 4-5b, alongside the threshold, sharpness and capacity sensitivities.')
(out/'ready.md').write_text(text)
(out/'sources.json').write_text(json.dumps({str(f):sha256(f.read_bytes()).hexdigest() for f in [src,check]}))
print(src)
