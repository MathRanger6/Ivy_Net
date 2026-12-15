from pathlib import Path
import re,json
doc,c,g=map(Path,json.loads(Path('sources.json').read_text()))
check,n=re.subn(r'^- \[ \] \*\*MOD-10 · Group formation\.\*\*[^\n]+\n\n','',c.read_text(),flags=re.M)
assert n==1
check=check.replace('## Completed in the working draft\n','''## Completed in the working draft

- [x] **MOD-10 · Group formation.** Section 4.6 keeps Figure 4-6, explains the six-player draw and distinguishes preference for similarity from the sorting that results. Section 4.6.4 introduces the two comparisons in §4.7. Appendix 4A.6 retains the random-assignment derivation. The [Levine–Gates handoff](Ch4_to_Ch5_Assignment_Math.md) preserves the assignment equations and variance decomposition for Chapter 5. Integration in Chapter 5 is separate from this placement decision.
''')
check=check.replace('Add scholarly sources for the choice and assignment models.', 'Verify the §4.6 pointer against the final Levine–Gates section in Chapter 5. Add scholarly sources for the choice and assignment models.')
s=g.read_text()
for a,b in [
('Next, review how much of the artificial team-assignment procedure §4.6 needs for the comparisons in §4.7 (MOD-10).','Figure 4-6 now connects the six-player assignment to the experiments in §4.7. On the next read, check whether the distinction between average teammate performance and roster pressure is clear in §4.4 and the figures (MOD-03).'),
('Retain enough assignment detail to make that test intelligible.','In §4.7 the contender threshold stays at the season’s 99th percentile even when the number of advancement places changes.'),
('Keep one intelligible example of changing teammates. If the Levine–Gates chapter owns assignment mechanics, move the algorithm detail there and cite it here.', 'Follow P6 into Group 2, then see how it fills. Exchanging P1 and P6 would reduce the share of performance variation between teams from about 77% to about 1%. Section 4.7 first changes the penalty on fixed teams, then changes who plays together under a fixed scoring rule. The [Levine–Gates handoff](Ch4_to_Ch5_Assignment_Math.md) preserves the mathematical details for Chapter 5. MOD-10 is closed.'),
('whether predicting θ is a dissertation claim (MOD-09), how much group formation belongs here (MOD-10), and where','whether predicting θ is a dissertation claim (MOD-09) and where')]:
 assert a in s; s=s.replace(a,b)
Path('guide.md').write_text(s);Path('check.md').write_text(check)
