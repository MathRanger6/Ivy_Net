#!/bin/bash
# From the repository root run bash scripts/update_ch4_pdfs.sh [--notes-only]
# Regenerate PDFs from saved sources. No printer is invoked and no source is edited.
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
out="$root/5-Manuscript/04_Model/print"
case "${1:-}" in
  --notes-only|"") ;;
  *) echo "Usage: bash scripts/update_ch4_pdfs.sh [--notes-only]" >&2; exit 2;;
esac
mkdir -p "$out"
work="$(mktemp -d "$out/.refresh.XXXXXXXX")"
trap 'rm -rf -- "$work"' EXIT
export TMPDIR="$work"
net="${SPORTS_NET_BIN:-/opt/anaconda3/envs/sports_net/bin}"
"$net/python" - "$root" "$work" "$net" <<'PY'
from pathlib import Path
from playwright.sync_api import sync_playwright
from html import escape
import sys, subprocess
root,work,net=map(Path,sys.argv[1:])
m=root/'5-Manuscript'
notes=m/'04_Model/notes'
files=[m/'00_Project_wide/Dissertation_Desk_Guide.md',notes/'Chapter_4_Desk_Guide.md',notes/'Chapter_4_Open_Work_Checklist.md',root/'3-Master_Plan/Branch_Documents/Ch4-MODEL-01_fixed_rosters_and_selection.md']
css="""
@page {size:letter; margin: .67in .7in .72in;
 @bottom-left {content: __LABEL__;font:9pt Arial;color:#415362}
 @bottom-right {content:counter(page) ' / ' counter(pages);font:9pt Arial;color:#415362}}
body {margin:0; color:#182735; font:11.5pt/1.35 Georgia,serif; overflow-wrap:anywhere}
h1,h2,h3,h4,h5 {font-family:Arial,sans-serif;line-height:1.16;break-after:avoid;break-inside:avoid;color:#142f46}
h1 {font-size:19pt;margin:0 0 10pt} h2{font-size:14pt;border-bottom:1px solid #b2c1cb;padding-bottom:4pt}
h3{font-size:12pt} p,ul,ol {margin:0 0 7pt;orphans:2;widows:2}
li {margin:0 0 6pt} ul,ol {padding-left:18pt} li.task-list-item {list-style:none}
input[type=checkbox] {margin-left:-16pt;accent-color:#234964} a {color:#164c67;text-decoration:none}
table {border-collapse:collapse;width:100%;font:10.5pt/1.3 Arial;margin:8pt 0 12pt}
thead {display:table-header-group;break-after:avoid} th,td {padding:5pt;text-align:left;vertical-align:top;border-bottom:1px solid #b5c5cd}
th {background:#e3ebf1} tr,figure,blockquote{break-inside:avoid}
code,pre {font-size:9pt;white-space:pre-wrap;overflow-wrap:anywhere} img {max-height:7.75in;max-width:100%;object-fit:contain}
figure {margin:10pt 0;text-align:center} figcaption {font:10pt Arial}
"""
with sync_playwright() as pw:
 browser=pw.chromium.launch(headless=True)
 for src,label in zip(files,['Dissertation overview','Chapter 4 desk guide','Chapter 4 checklist','Chapter 4 exploration record']):
  html=subprocess.check_output([net/'pandoc',src,'--from=markdown+task_lists-raw_html','--to=html5','--math-method=mathml','--wrap=none'],text=True)
  page=browser.new_page()
  page.route('http://**/*',lambda r:r.abort())
  page.route('https://**/*',lambda r:r.abort())
  # Resolve local figure links relative to their source Markdown.
  local=work/(src.stem+'.html')
  style=css.replace('__LABEL__',"'"+label+"'")
  if src!=files[-1]:
   style+='li{break-inside:avoid} table{table-layout:fixed} colgroup{display:none} th:first-child{width:23%} body{font-size:11pt;line-height:1.28} table{font-size:10.25pt;line-height:1.24} td,th{padding:4pt} h2{margin:12pt 0 6pt}'
  if src==files[0]:style+='th:nth-child(2){width:42%}'
  if src==files[2]:style+='li{margin-bottom:4pt} p{margin-bottom:5pt}'
  local.write_text('<!doctype html><meta charset="utf-8"><base href="'+src.parent.as_uri()+'/"><title>'+escape(label)+'</title><style>'+style+'</style>'+html)
  page.goto(local.as_uri(),wait_until='load')
  page.emulate_media(media='print')
  page.evaluate('document.fonts.ready')
  broken=page.eval_on_selector_all('img','imgs=>imgs.filter(i=>!i.naturalWidth).map(i=>i.src)')
  if broken:raise RuntimeError(f'Missing images in {src.name}: {broken}')
  print(label, page.locator('img').count(),'images',flush=True)
  page.pdf(path=str(work/(src.stem+'.pdf')),prefer_css_page_size=True,print_background=True)
  page.close()
 browser.close()
PY
if [[ "${1:-}" != --notes-only ]]; then
  deps="$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies"
  source_doc="$root/5-Manuscript/04_Model/drafts/Ch4_Model_Shared_Working_Draft.docx"
  "$deps/python/bin/python3" - "$source_doc" "$work/Ch4_Model_Reading_Copy.docx" <<'PY'
# Display the revised text on a disposable copy only. Preserve saved REF field values
# because some bookmark ends are in earlier redlines in this Word comparison.
import sys
from lxml import etree as E
from zipfile import ZipFile
from copy import deepcopy
z=ZipFile(sys.argv[1])
d=E.fromstring(z.read('word/document.xml'));ns=d.nsmap
def allx(s):return d.xpath(s,namespaces=ns)
def clear(x):
 if x.getparent() is not None:x.getparent().remove(x)
for t in allx('//w:tbl'):
 for a in t.xpath('w:tr[w:trPr/w:del]',namespaces=ns):clear(a)
 if not t.xpath('w:tr',namespaces=ns):clear(t)
for p in allx('//w:body/w:p'):
 if not p.xpath('.//*[self::w:t or self::m:t or self::w:drawing or self::w:br][not(ancestor::w:del or ancestor::w:moveFrom)]',namespaces=ns) and p.xpath('.//w:del|.//w:moveFrom|.//w:moveFromRangeStart',namespaces=ns):clear(p)
for x in allx('//w:del|//w:moveFrom|//w:moveFromRangeStart|//w:moveFromRangeEnd|//w:moveToRangeStart|//w:moveToRangeEnd|//w:pPrChange|//w:rPrChange|//w:tblPrChange'):clear(x)
for a in reversed(allx('//w:ins|//w:moveTo')):
 for n in list(a):a.addprevious(n)
 clear(a)
# Keep saved display values of affected Word references for the print copy only.
for para in allx('//w:p[.//w:instrText]'):
 if any('REF ' in (t.text or '') for t in para.xpath('.//w:instrText',namespaces=ns)):
  for a in para.xpath('.//w:fldChar|.//w:instrText',namespaces=ns):clear(a)
with ZipFile(sys.argv[2],'w') as out:
 for o in z.infolist():out.writestr(deepcopy(o),E.tostring(d,encoding='UTF-8',xml_declaration=True,standalone=True) if o.filename=='word/document.xml' else z.read(o.filename))
PY
  "$deps/bin/override/soffice" "-env:UserInstallation=$( "$deps/python/bin/python3" -c 'from pathlib import Path; import sys;print(Path(sys.argv[1]).as_uri())' "$work/profile" )" --headless --convert-to pdf --outdir "$work" "$work/Ch4_Model_Reading_Copy.docx"
  test -s "$work/Ch4_Model_Reading_Copy.pdf"
fi
for file in "$work"/*.pdf; do
  [[ "$(head -c 5 "$file")" == "%PDF-" ]] || exit 1
done
for file in "$work"/*.pdf; do
  mv -f "$file" "$out/"
  printf 'Updated %s\n' "${file##*/}"
done
printf 'Ready in %s\n' "$out"
