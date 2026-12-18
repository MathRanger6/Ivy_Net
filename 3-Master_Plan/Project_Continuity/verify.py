"""Check the installed continuity folder without writing files. Use python3 verify.py."""
from pathlib import Path
import csv, re, json, hashlib
from urllib.parse import unquote
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def verify(here,root):
    failed=[]
    changed=[]
    count=0
    anchors=0
    def read_csv(name):
        with (here/'evidence'/name).open(encoding='utf-8-sig',newline='') as f:
            return list(csv.DictReader(f))
    def require(p):
        if not p.exists():
            failed.append(str(p))
            return False
        return True
    def target(path):
        return root/path[6:] if path.startswith('../../') else here/path
    for file in here.glob('*.md'):
        for u in re.findall(r'\]\(([^)]+)\)',file.read_text(encoding='utf8')):
            ref,_,anchor=u.partition('#')
            p=target(unquote(ref))
            count+=1
            if require(p) and anchor:
                anchors+=1
                hd=re.findall(r'^#{1,6}\s+(.+)$',p.read_text(encoding='utf8'),re.M)
                if unquote(anchor) not in [re.sub(r'[^\w\- ]','',h.lower()).replace(' ','-') for h in hd]:
                    changed.append('Check heading in '+p.name+'   '+anchor)
    html=(here/'Search.html').read_text(encoding='utf8')
    catalog=json.loads(html.split('id="data">',1)[1].split('</script>',1)[0])
    for row in catalog:
        if target(unquote(row[-1]))!=root/row[0]:failed.append('Catalog URL '+row[0])
        require(root/row[0])
    for file in read_csv('selected_sources.csv'):
        p=root/file['path']
        if require(p) and file['sha256_or_directory']!='directory' and digest(p)!=file['sha256_or_directory']:
            changed.append(file['path'])
    for line in (here/'SHA256SUMS').read_text(encoding='utf8').splitlines():
        sig,name=line.split('  ',1)
        if require(here/name) and sig!=digest(here/name):changed.append('Handoff file '+name)
    print('Markdown links',count,'· heading checks',anchors,'· search paths',len(catalog))
    print('Missing or invalid',len(failed),'· changed or needs review',len(changed))
    for err in (failed+changed)[:35]:print(err)
    return int(bool(failed or changed))
if __name__=='__main__':
    here=Path(__file__).resolve().parent
    raise SystemExit(verify(here,here.parents[1]))
