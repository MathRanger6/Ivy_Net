from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from hashlib import sha256
from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
import sys
src,fig=map(Path,sys.argv[1:])
d=Document(src)
p,=[p for p in d.paragraphs if p.text.startswith("The nine-player example identifies the crossing")]
p.insert_paragraph_before("Recovering a known roster penalty from simulated selections",style="Heading 2")
p.insert_paragraph_before("Before fitting recorded draft outcomes, we asked whether we could recover a roster penalty of known size from the identities of the players selected. We generated two kinds of simulated drafts. In one, selection depended on own performance alone (λ = 0). In the other, roster pressure reduced each player’s selection score (λ = 1). For each draft, we gave the fitting procedure the players’ performance, their roster pressure and the unordered list of winners. It estimated both the penalty and selection temperature. We fixed the definition of roster pressure throughout: the contender threshold was the 90th percentile, sharpness was γ = 2, and the temperature used to generate selections was 0.7.")
p.insert_paragraph_before("We first constructed teams with appreciable differences in scoring strength and selected 4,559 of 22,795 candidates (20%). We then reduced the number of places to 615 (2.7%) on exactly those teams. Finally, keeping the same number of candidates and places, we substituted the scoring records and roster pressures of the college basketball players. All three comparisons used simulated winners. We ran 200 independent drafts under each pressure rule in each setting.")
para=p.insert_paragraph_before(style="Illustration");para.alignment=WD_ALIGN_PARAGRAPH.CENTER;para.paragraph_format.keep_with_next=True;para.paragraph_format.line_spacing=1
shape=para.add_run().add_picture(str(fig),width=Inches(6.45))
shape._inline.docPr.set("descr","Known-penalty recovery. At 2.7% selection a positive penalty was detected in 200 of 200 drafts on manufactured rosters and 110 of 200 on basketball rosters.")
cap=p.insert_paragraph_before(style="Caption");cap.paragraph_format.keep_together=True;cap.paragraph_format.keep_with_next=False
cap.add_run("Figure 4-")
field=OxmlElement('w:fldSimple');field.set(qn('w:instr'),' SEQ Figure \\* ARABIC ');field.append(cap.add_run('9')._r);cap._p.append(field)
cap.add_run(". Recovery of a known roster penalty.").bold=True
cap.add_run(" The left panel shows the median and middle 80% of penalty estimates across drafts. The right panel shows how often a one-sided likelihood-ratio test detected positive pressure at the 5% level. Detection under λ = 0 is a false positive. Whiskers in the right panel give 95% Wilson intervals for the proportion of simulated drafts yielding a detection.")
p.insert_paragraph_before("When the teams were manufactured, we detected the planted penalty in all 200 drafts at each selection rate (Figure 4-9). When we kept the 2.7% rate and used the basketball inputs, we detected it in 110 of 200 drafts (55%). One reason the manufactured case was easier is that players of comparable scoring ability could face quite different roster penalties. Across candidates, the standard deviation of roster pressure was 0.157 on the manufactured teams and 0.049 on the basketball teams. When pressures are similar, subtracting them from players’ scores does less to change their relative standing. The resulting list of winners then offers fewer clues about whether pressure entered the decision. The two sets of rosters also differed in how scores and teammates were arranged, so this comparison cannot isolate how much of the decline came from the narrower spread alone.")
p.insert_paragraph_before("Across the 200 basketball-input drafts with pressure present, the median estimate of λ was 1.04, close to the value of 1 used to generate them. Yet the middle 80% of estimates ranged from 0.36 to 1.76. A single draft could therefore give weak evidence about an effect that was present by construction. When the true penalty was zero, the test signaled pressure in 9 of 200 basketball-input drafts (4.5%), compared with 12 of 200 (6%) in each manufactured-roster setting.")
nodes=p._p.xpath('.//w:t');assert len(nodes)==1
nodes[0].text="We also evaluated each fitted model on a fresh simulated draft of the same players. With basketball inputs and pressure present, the roster-adjusted model assigned a higher probability to the new set of winners than the performance-only model in 142 of 200 comparisons (71%). This checks prediction in a setting where the selection rule is known. Whether roster information improves prediction for held-out players with recorded draft outcomes remains open."
old,=next(para for para in d.paragraphs if para.text.startswith('There is also a coefficient-scale distinction'))._p.xpath('.//w:t[starts-with(text()," refit has been established in the verified record.")]')
old.text=old.text.replace('refit has been established in the verified record','refit to observed draft selections is reported here')
d.save('generated.docx')
with ZipFile(src) as source,ZipFile('generated.docx') as gen,ZipFile('ready.docx','w',ZIP_DEFLATED) as out:
 new=set(gen.namelist())-set(source.namelist())
 assert len(new)==1 and gen.read(next(iter(new)))==fig.read_bytes()
 for info in source.infolist():
  out.writestr(info,(gen if info.filename in ('word/document.xml','word/_rels/document.xml.rels') else source).read(info.filename))
 for name in new: out.writestr(name,gen.read(name))
Path('source.sha256').write_text(sha256(src.read_bytes()).hexdigest())
with ZipFile('ready.docx') as z: assert not z.testzip()
