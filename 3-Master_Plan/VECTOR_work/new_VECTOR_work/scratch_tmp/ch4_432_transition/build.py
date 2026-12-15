from inventory import *
import json
from shutil import copy2
prev=[txt(x) for x in body if txt(x).startswith("Among the 615 players drafted from")]
assert len(prev)==1
p1='Having established how uncertainty affects the relationship between individual performance and selection, we now return to the collegiate basketball data introduced in Chapter 3 to examine how the two selection rules compare with observed advancement outcomes. At this stage, individual performance remains the sole determinant of an individual’s relative likelihood of selection. We ask whether introducing uncertainty alone can reproduce the distribution of advancement observed across different levels of individual performance.'
p2='For this comparison, we retain the 22,795 players in the original 2009–2021 basketball sample and use each player’s points per minute, standardized within season, as the measure of individual performance. We divide the population into 16 approximately equal-sized groups ordered by performance and hold the number of available advancement places fixed at 615, corresponding to the number of players in the sample with recorded NBA draft selections. Of those 615 players, 228 belonged to the highest-performing group, while the remaining 387 were distributed across the other fifteen. Deterministic selection based solely on performance would allocate all 615 places to individuals in the highest-performing group. Introducing uncertainty allows selections to extend across a broader range of performance levels while preserving an advantage for stronger performers.'
Path('text.json').write_text(json.dumps([prev[0],p1,p2],ensure_ascii=False))
copy2(doc,'before.docx')
guide=doc.parents[1]/'notes'/'Chapter_4_Desk_Guide.md'
copy2(guide,'before.md')
s=guide.read_text()
section="""## How to connect the model to the evidence

At each transition between mathematics and data, give the reader a reason for the next step.

1. Explain the mechanism and what changes when we introduce it.
2. State the question the mechanism lets us investigate.
3. Introduce the example or population. Say what we vary, what we hold fixed and which outcomes we compare.
4. Explain what the comparison shows and what it leaves unresolved.
5. Use the unresolved question to motivate the next development of the model.

In §4.3.2, the same 22,795 players compete for 615 places under two selection rules. Allowing uncertainty spreads selections across more scoring groups. Players with identical scores still have equal chances. Section 4.4 asks how their teammates might change those chances.

"""
anchor='## The argument in reading order'
assert s.count(anchor)==1 and section not in s
Path('guide.md').write_text(s.replace('14 December 2026 ·','15 December 2026 ·',1).replace(anchor,section+anchor))
