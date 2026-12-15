from inventory import *
v=Path.cwd().parents[1]
wanted={sha(z.read('word/'+rel[k])):rel[k] for k in xp(body,'.//a:blip[not(ancestor::w:del or ancestor::w:moveFrom)]/@r:embed')}
sizes={len(z.read('word/'+s)) for s in wanted.values()}
for a in ['jazz_night','manuscript_figures','assort_analysis/outputs','scratch_tmp/ch4_jn03_insert']:
 for p in (v/a).rglob('*.png'):
  if p.stat().st_size in sizes:
   h=sha(p.read_bytes())
   if h in wanted:print(wanted[h],p.relative_to(v))
for i in [473,500,509,517]:print([txt(e)[:210] for e in list(body)[i+1:i+3]])
