from pathlib import Path
import json,hashlib
doc,c,g=map(Path,json.loads(Path('sources.json').read_text()))
overview=doc.parents[2]/'00_Project_wide/Dissertation_Desk_Guide.md'
base=overview.read_text()
changed=base.replace('Begin with the model summary at the end of §4.4 (MOD-01).','The §4.4 summary and the §4.6 six-player example are complete. Next, check how §4.4 and the figures distinguish teammate performance from roster pressure (MOD-03).').replace('It includes mathematical results, simulations and a bridge to fitting.', 'It includes mathematical results, a fixed-roster replay, the six-player assignment example, synthetic recovery and a held-out basketball test.').replace('Section 4.8 introduces fitting. Historical basketball fits and a methods record exist.','Section 4.8 reports the held-out basketball test. The fitted roster penalty was zero, so adding roster pressure left predictions unchanged for the 4,961 test players.')
assert changed!=base
Path('overview.md').write_text(changed)
Path('overview.sha').write_text(hashlib.sha256(overview.read_bytes()).hexdigest())
p=Path('check.md')
p.write_text(p.read_text().replace('Verify the §4.6 pointer against the final Levine–Gates section in Chapter 5. ','').replace('Preserve the repository references for reproducibility.','Preserve the repository references for reproducibility.\n  - [ ] Verify the §4.6 pointer against the final Levine–Gates section in Chapter 5.'))
s=Path('../ch4_bernoulli_move/install.py').read_text()
s=s.replace('paths=[doc,check,guide]',"""overview=doc.parents[2]/'00_Project_wide/Dissertation_Desk_Guide.md'
expected[str(overview)]=Path('overview.sha').read_text()
paths=[doc,check,guide,overview]
extra=[(Path('Ch4_to_Ch5_Assignment_Math.md'),check.parent/'Ch4_to_Ch5_Assignment_Math.md'),(Path('update_ch4_pdfs.sh'),doc.parents[3]/'scripts/update_ch4_pdfs.sh')]
for f,target in extra:assert not target.exists() or target.read_bytes()==f.read_bytes(),target
assert ZipFile('ready.docx').testzip() is None""")
s=s.replace('for p in paths: shutil.copy2(p,"before_"+p.name)','''for p in paths:
    backup=Path('before_'+p.name)
    if not backup.exists():shutil.copy2(p,backup)
    assert digest(backup)==digest(p)''')
s=s.replace('    replace(Path("ready.docx"),doc)','''    archive=doc.parents[1]/"backups/20261214_Ch4_Model_before_assignment_revision.docx"
    if not archive.exists():shutil.copy2(doc,archive)
    assert digest(archive)==digest(doc)
    for f,target in extra:
        replace(f,target)
        assert digest(f)==digest(target)
    replace(Path("overview.md"),overview)
    assert digest(overview)==digest(Path("overview.md"))
    replace(Path("ready.docx"),doc)''').replace('in three targets','in Chapter 4 and overview')
Path('install.py').write_text(s)
