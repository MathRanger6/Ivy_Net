from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from hashlib import sha256
import json
root=Path.cwd().parents[4]
doc=root/'5-Manuscript/04_Model/drafts/Ch4_Model_Shared_Working_Draft.docx'
record=root/'3-Master_Plan/Branch_Documents/Ch4-MODEL-01_fixed_rosters_and_selection.md'
with ZipFile(doc) as z:
    xml=E.fromstring(z.read('word/document.xml'))
    ns={'w':xml.nsmap['w']}
    def change(begin,prior,new):
        nodes=xml.xpath('//w:t[starts-with(.,$s)]',namespaces=ns,s=begin)
        assert len(nodes)==1
        node=nodes[0]
        assert node.text.count(prior)==1
        node.text=node.text.replace(prior,new)
    change(' increases, with three selection places','Crossings between groups can change rankings, but they change the selected set only when someone gains or loses a place. The lower panel shows that distinction directly.','Follow the third and final place in the lower panel. As the penalty increases, P7 overtakes P2 and takes that place. Farther along, P4 overtakes P1 while both remain among the top three. The first crossing changes who advances. The second changes only the order of two people already selected.')
    change('We returned to the 2009','We returned to the 2009–2021 cohort from Chapter 3 to ask whether the same players would receive the available places if roster pressure entered the selection decision. Each of the 22,795 candidates appears once, in his final eligible season, with his observed scoring rate and teammates. We awarded 615 places across the pooled cohort, matching the total number of recorded draft selections.','The nine-player example shows how a change in standing can cost someone the last available place. To examine how often this occurs on actual rosters under the model, we returned to the 2009–2021 basketball cohort from Chapter 3. Each of the 22,795 players appears once, in his final eligible season, with his observed scoring rate and teammates. Only 615 players (2.7%) had a recorded draft selection. We therefore awarded 615 places in each simulated selection from the pooled cohort.')
    change('Applying the full reference penalty','the consequences for individual players across the whole field.','the changes in simulated selection across the whole field.')
    n=xml.xpath('//w:t[starts-with(.,"The replay demonstrates how the scarcity")]',namespaces=ns)
    assert len(n)==1
    n[0].text='The distinction between a modeled penalty and an observed draft outcome is clearest among the 2–3 SD scorers. At low temperature, switching pressure on lowered the simulated selection rate for the same 25 players in the strongest peer bin by 11.13 percentage points. Comparing two different groups with pressure on gives a much smaller difference: the modeled rate fell by 1.20 points from the next-to-last peer bin to the last.'
    para=E.Element('{%s}p'%ns['w']);run=E.SubElement(para,'{%s}r'%ns['w']);t=E.SubElement(run,'{%s}t'%ns['w'])
    t.text='In the recorded draft outcomes, the corresponding shares were 10 of 43 players (23.26%) and 2 of 25 (8.00%). One additional draftee in the last bin would have raised its share from 8% to 12%. The 95% interval for that group’s share spans 2.2% to 25.0%. Even within this scoring band, median playing time declined from 892 minutes in the next-to-last bin to 340 in the last. The observed decline is suggestive, but these groups provide little precision about its size or its cause. The replay shows how a roster penalty could change selections on these teams. Whether knowing a player’s roster improves prediction of his actual draft outcome is a separate empirical question.'
    n[0].xpath('ancestor::w:p',namespaces=ns)[-1].addnext(para)
    n=xml.xpath('//w:t[starts-with(.,"The model chapter therefore establishes")]',namespaces=ns);assert len(n)==1
    n[0].text='The nine-player example identifies the crossing that changes a winner. The basketball replay measures how often such changes occur on observed rosters under specified selection rules. To establish predictive value, the next comparison must ask whether knowing a player’s roster improves prediction of his recorded draft outcome beyond what his own performance predicts. That comparison requires a defined eligible population, complete outcome follow-up and a selection likelihood consistent with the number of places awarded.'
    with ZipFile('ready.docx','w') as out:
        for info in z.infolist():
            out.writestr(info,E.tostring(xml,encoding='UTF-8',xml_declaration=True,standalone=True) if info.filename=='word/document.xml' else z.read(info))
old=record.read_text()
head='## What basketball can tell us before the prediction test'
assert head not in old
entry="""## What basketball can tell us before the prediction test

**14 December 2026. Why we revisited the chapter.** Charles asked whether the 2.7% draft rate was making a general idea look like a marginal result. Two things could look similar on the page: a small effect and a comparison with too few selections to tell us the size of the effect. The last basketball bins do not let us distinguish those explanations reliably.

- **Where the reader should see the mechanism.** Use the nine people competing for three places in Figure 4-2. Follow P2 as P7 passes him for the last place. Then watch P4 pass P1 while both still advance. All four keep their own performances and teammates. The location of a crossing relative to the cutoff determines whether anyone loses an opportunity.
- **What we learn by using real rosters.** The recorded scoring rates and teammates give the replay a realistic field of competitors. At the reference settings, switching roster pressure on changes about 16 of 615 winners on average across paired replays. Both of the strongest peer groups in the upper band lose ground and finish nearly level. Those replacements are simulated. We cannot identify a real player who missed the draft because of his teammates from this calculation.
- **Why the basketball curve is hard to read.** Of 22,795 players, 615 were drafted. The full cohort shows that higher scorers were drafted more often. The narrower question divides similar scorers into eight different teammate environments. At the upper end the observed comparison rests on 10 picks out of 43 and 2 out of 25. A single additional selection would take the last group from 8% to 12%. The 2.2–25.0% interval applies to its 8% share. Playing time also differed, with median season minutes of 892 and 340. The visible drop gives us a question to investigate, and does not settle the size or cause of a peer effect.
- **Why a rare outcome alone cannot explain the model result.** Doubling simulated capacity from 615 to 1,230 raised the strongest-peer upper band’s penalty from 4.13 to 6.45 percentage points at the reference temperature. That experiment moves the selection cutoff. It supplies no additional observed picks and cannot improve the precision of the original comparison.
- **Writing decision and return point.** Let the nine-player example explain how distinction can cost someone a place. Let basketball show what the model does on observed rosters and how much the actual records can support. The next empirical question is whether roster information improves predictions for held-out players beyond own performance alone. MOD-09 stays open. Further searches for a more dramatic curve are unnecessary for the mechanism claim.
"""
new=old.replace('\n\n**14 December 2026. Latest result:', '\n\n[How to interpret the 2.7% draft rate before prediction](#what-basketball-can-tell-us-before-the-prediction-test).\n\n**14 December 2026. Latest result:',1)
assert new!=old
Path('ready.md').write_text(new.rstrip()+'\n\n'+entry)
Path('sources.json').write_text(json.dumps({str(f):sha256(f.read_bytes()).hexdigest() for f in [doc,record]}))
with ZipFile('ready.docx') as new,ZipFile(doc) as old:
    assert new.testzip() is None and [i for i in old.namelist() if new.read(i)!=old.read(i)]==['word/document.xml']
print('Verified revised text and preserved package parts.')
