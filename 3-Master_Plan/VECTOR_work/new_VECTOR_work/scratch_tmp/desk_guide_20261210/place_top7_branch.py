from pathlib import Path
import os, re

root = Path(__file__).resolve().parents[5]
walk = root / '3-Master_Plan/VECTOR_work/new_VECTOR_work/jazz_night/Jazz_Night_Experimental_Walkthrough.md'
folder = root / '3-Master_Plan/Branch_Documents'
dest = folder / 'MBB-TOP7-01_top7_naive_HERO_pair.md'
assert folder.is_dir(), folder
original = walk.read_text()
marker = '## 16. MBB-TOP7-01: recover the high-performance naive/HERO pair'
assert original.count(marker) == 1
before, section = original.split(marker)
assert '\n## 17.' not in section, 'Later sections require a narrower move'
assert not dest.exists(), 'Do not overwrite an existing branch record'
def relink(match):
    target = match.group(1)
    if '://' in target or target.startswith('#'): return match.group(0)
    target_path = (walk.parent / target).resolve()
    assert target_path.exists(), target_path
    return '](' + os.path.relpath(target_path, folder) + ')'
body = '# MBB-TOP7-01: recover the high-performance naive/HERO pair' + section
body = re.sub(r'\]\(([^)]+)\)', relink, body)
pointer = ('\n\n**Current branch record:** [MBB-TOP7-01 - top-7% naive/HERO recovery]('
           + os.path.relpath(dest, walk.parent) + ').\n\n'
           'The full record, recovered plots, verification, and next action now live in '
           '`3-Master_Plan/Branch_Documents/`. The top-7% HERO exists; its matching '
           'naive companion has not yet been located. This walkthrough retains the '
           'chronological pointer; update the linked record rather than a second copy.\n')
dest.write_text(body)
assert dest.read_text() == body
walk.write_text(before + marker + pointer)
for path in [dest, walk]:
    text = path.read_text()
    if path == walk: text = text.split(marker)[1]
    for link in re.findall(r'\]\(([^)]+)\)', text):
        if '://' not in link and not link.startswith('#'):
            assert (path.parent / link).exists(), (path, link)
print('Branch record saved:', dest)
print('Walkthrough replaced with a link; all moved links verified.')
