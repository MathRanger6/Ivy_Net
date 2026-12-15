from inventory import *
import shutil,json
target=[txt(e) for e in body if txt(e).startswith('For this comparison, we retain the 22,795 players')]
assert len(target)==1 and target[0]==json.loads(Path('../ch4_432_transition/text.json').read_text())[-1]
p1='For this comparison, we return to the 22,795 players in the 2009–2021 basketball sample described in Chapter 3. Individual performance is measured using each player’s season points per minute, standardized within season. We divide the population into 16 approximately equal-sized groups ordered by individual performance and examine the distribution of actual NBA draft selections across these groups. Of the 615 players drafted, 228 belonged to the highest-performing group, while the remaining 387 were distributed across the other fifteen.'
p2='We now conduct a hypothetical selection experiment using this same population. We retain each player’s measured performance and treat the 615 observed draft selections as the total number of advancement places available across the population. We then allow each of the two selection mechanisms developed above to determine who receives those places. Under deterministic selection, all 615 places are awarded to individuals in the highest-performing group. Under stochastic selection, we repeatedly simulate the selection of 615 individuals at several temperatures and examine how the resulting distribution of advancement compares with that observed in the actual draft outcomes.'
Path('text.json').write_text(json.dumps([target[0],p1,p2],ensure_ascii=False))
shutil.copy2(doc,'before.docx')
guide=doc.parents[1]/'notes'/'Chapter_4_Desk_Guide.md'
shutil.copy2(guide,'before.md')
s=guide.read_text()
anchor='3. Introduce the example or population. Say what we vary, what we hold fixed and which outcomes we compare.'
insert='3. Introduce the example or population. Describe what we observed. When the analysis turns to a hypothetical experiment, mark that transition explicitly. Identify which inputs come from the data, what stays fixed, what changes and which outcomes the model generates.'
example='In §4.3.2, the same 22,795 players compete for 615 places under two selection rules.'
example2='In §4.3.2, we first describe where the 615 actual draftees fell among the 16 scoring groups. We then introduce a hypothetical experiment. We keep the same 22,795 players, their scores and the number of places fixed. Each rule determines who receives those places.'
assert s.count(anchor)==s.count(example)==1
Path('guide.md').write_text(s.replace(anchor,insert).replace(example,example2))
