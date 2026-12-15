from pathlib import Path
p=Path('update_ch4_pdfs.sh')
s=p.read_text().replace("'--mathml'","'--math-method=mathml'").replace("if src!=files[-1]:style+='li{break-inside:avoid} table{table-layout:fixed} th:first-child{width:23%}'","""if src!=files[-1]:
   style+='li{break-inside:avoid} table{table-layout:fixed} colgroup{display:none} th:first-child{width:23%} body{font-size:11pt;line-height:1.28} table{font-size:10.25pt;line-height:1.24} td,th{padding:4pt} h2{margin:12pt 0 6pt}'
  if src==files[0]:style+='th:nth-child(2){width:42%}'
  if src==files[2]:style+='li{margin-bottom:4pt} p{margin-bottom:5pt}'""")
p.write_text(s)
