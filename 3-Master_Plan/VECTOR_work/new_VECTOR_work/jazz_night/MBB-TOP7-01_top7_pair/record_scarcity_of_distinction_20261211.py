from pathlib import Path
import hashlib,json
OUT=Path(__file__).resolve().parent
ROOT=next(p for p in OUT.parents if (p/'datasets/mbb').is_dir())
BRANCH=ROOT/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md'
heading='### 11 December 2026 — scarcity of distinction: retaining low-minute players'
old=BRANCH.read_text()
assert heading not in old, 'Discussion already recorded.'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
protected={str(p):sha(p) for p in OUT.iterdir() if p.suffix in ['.png','.svg','.csv','.gz','.json']}
entry=heading+'''

**Why this discussion matters:** The game-coverage audit led us to discuss whether low recorded minutes undermine the usefulness of a player's final season. NVECTOR initially interpreted Charles's concern as a reason to exclude a player whose final season failed eligibility, rather than substitute an earlier season. Charles explicitly rejected that interpretation. Players who score efficiently in limited minutes among highly talented peers may be precisely the people whose opportunity to become distinguishable is constrained. Automatically eliminating them could remove the phenomenon the dissertation is trying to understand.

**Charles's central point:** A player who scores ten points in five minutes has delivered an excellent observed scoring performance. Greater exposure may give a more precise estimate of a repeatable scoring rate, but it does not retroactively diminish that showing or establish that the low-minute player has less talent than a player with similar PPM over 800 minutes. Charles's analogy to football kickers emphasizes that chances to demonstrate performance are unequally available. This is a conceptual analogy, not a new analysis of football.

#### The organizing idea: scarcity of distinction

Charles returned to the cross-domain idea that individuals face a **scarcity of distinction**. The research concerns how performance becomes sufficiently visible and differentiating to receive recognition or selection. We will keep three connected processes distinct:

- **Opportunity:** Access to playing minutes, appearances, consequential assignments, responsibility or exposure. Basketball minutes are an observed measure of participation, though recorded totals can also reflect data coverage. They are not a complete measure of the quality or importance of opportunities.
- **Performance:** What the person accomplishes with those opportunities. Our current basketball measure is recorded season points divided by recorded season minutes. It captures scoring efficiency, not every dimension of performance, ability or contribution.
- **Recognition:** Whether the person's performance distinguishes him enough to receive evaluations, promotion, selection or other rewards. Recorded NBA draft selection is the outcome in this basketball comparison, not a complete inventory of recognition.

Peer environments may be associated with any or all of these processes. A player could perform efficiently when used, yet have fewer opportunities to accumulate a substantial visible record or stand out among strong teammates. That is a research hypothesis worth investigating; the existing plots do not establish that it caused the limited minutes or nonselection of the players we audited. Describing a peer environment remains distinct from specifying a score and the rule by which scarce selections are allocated.

#### Three issues that must not be conflated

1. **Genuinely limited participation:** Potentially central to the research question. Low minutes alone do not make the observation invalid or the player uninteresting.
2. **Uncertainty about repeatable performance:** A rate calculated from a small number of scoring events has less evidence behind its generalization to future play. This concerns what we can infer beyond the observed showing; it is not evidence of inferior talent and is not, by itself, an exclusion rule.
3. **Incorrect or incomplete records:** A separate data-quality problem. The eight-point, zero-minute Berze game remains flagged for source verification. Retaining low-opportunity players does not require accepting erroneous denominators or inventing replacement minutes.

“Clutch” performance remains a possibility, not something we have identified from season totals. Ten points in five minutes establishes scoring production and rate; whether those minutes were decisive or high pressure requires game context. Season PPM cannot distinguish a decisive short contribution, repeated efficient brief appearances, and scoring in less consequential situations. That limitation motivates inspecting context where feasible rather than dismissing limited-minute performances or labeling all of them clutch.

#### Working decision before any filter changes

**Retain the low-minute players currently in our exploratory sample. Do not raise a minutes threshold or discard a final season merely to obtain more exposure or a more precise PPM estimate.** Keep recorded minutes visible as a characteristic to investigate. Similar PPM over different amounts of participation may be part of the result we seek to understand.

This decision preserves the present plots and sample. It does **not** silently remove the existing 20-minute eligibility rule, reinstate previously excluded sub-20-minute seasons, or change the final-eligible-season selection order. Those implementation choices remain explicitly open. The earlier suggestion to drop players with an inadequate final season was not accepted and was not implemented.

The preceding audit's proposal to decide on a higher participation requirement should therefore be read in light of this clarification: source verification remains warranted, but imposing a stricter minutes cutoff is not the agreed next step. The under-200-minute label remains only a way to organize that audit, not an eligibility standard.

We also should not automatically adjust away minutes in a model. If the peer environment affects playing opportunities, conditioning on minutes can change the question and remove part of the relationship we intended to study. Conversely, observing a minutes difference alone does not show that peers caused it. The descriptive stage should make opportunity, scoring performance and outcomes visible before deciding what a later model is intended to estimate.

**Working language for the research discussion:**

> These players achieved similar observed scoring rates with substantially different amounts of playing opportunity. That difference may itself be relevant to how performance becomes distinction and, ultimately, selection.

Where used with the current data, “playing opportunity” refers to recorded participation and must retain the coverage qualification established by the audit.

#### Options discussed, with no implementation yet

- Retain the final-season scoring record and describe minutes alongside it, distinguishing limited opportunity from faulty data. A genuinely zero-minute season cannot supply a PPM estimate, although the player's presence or lack of recorded participation can still be documented.
- Use earlier performance as additional evidence of the player’s demonstrated scoring, while keeping the later season for environment and opportunity. This would answer a different temporal question and is not an adopted replacement for final-season PPM.
- Examine efficiency and opportunity jointly, including participation across games or minutes per appearance where useful. These are potential descriptions, not newly imposed filters.

**The next unresolved conceptual question:** Should the final season provide both the performance measure and the peer environment, or should earlier performance help characterize the player while the final season describes environment and opportunity? Charles paused that choice to clarify the scarcity-of-distinction rationale. It remains unanswered; no choice should be inferred from this note.

**Return point:** Low-minute players remain central to the investigation. Preserve their observed performances, verify identifiable record errors separately, and distinguish opportunity, performance and recognition before changing filters or defining BOE boundaries. This discussion does not establish a causal mechanism or require an inverted U as the only meaningful empirical result. No data, plotted version, filter, peer definition, outcome or manuscript was changed in recording it.
'''
backup=OUT/'branch_record_before_scarcity_of_distinction_20261211.md'
if backup.exists():assert backup.read_text()==old
else:backup.write_text(old)
new=old.replace('**Latest exploration update — 11 December 2026:**','**Previous exploration update — 11 December 2026:**',1)
pos=new.index('\n')+1
pointer='\n**Latest exploration update — 11 December 2026:** Scarcity of distinction is the organizing rationale for retaining low-minute players. Opportunity, performance and recognition are now explicitly separated in the newest section; low exposure alone is not grounds for exclusion. Final-season rules remain open, and all current filters and plots are unchanged.\n'
new=new[:pos]+pointer+new[pos:]+'\n\n'+entry+'\n'
BRANCH.write_text(new)
assert BRANCH.read_text()==new
assert all(sha(Path(p))==h for p,h in protected.items())
print(json.dumps({'updated':str(BRANCH),'preserved_artifacts':len(protected),'added_words':len(entry.split()),'saved':True},indent=2))

