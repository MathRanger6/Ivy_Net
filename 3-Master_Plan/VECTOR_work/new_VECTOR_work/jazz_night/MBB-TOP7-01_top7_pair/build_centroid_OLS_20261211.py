from pathlib import Path
import json,hashlib
import numpy as np
import pandas as pd
O=Path(__file__).resolve().parent
D=O/'player_centroids_v1_20261211'
source=D/'player_centroids.csv.gz'
c=pd.read_csv(source)
preserved={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in [source,*D.glob('*.png'),D/'player-centroids.html',D/'explorer_template.html']}
fits=[]
for view,f in c.groupby('view',sort=False):
 for status,t in f.groupby('Y_draft'):
  x=t.mean_peer_ppm.to_numpy(); y=t.mean_game_ppm.to_numpy()
  design=np.column_stack([np.ones(len(x)),x]); beta=np.linalg.lstsq(design,y,rcond=None)[0]
  predicted=design@beta
  assert np.isclose((y-predicted).mean(),0,atol=1e-10)
  assert np.isclose(np.cov(x,y,ddof=0)[0,1]/np.var(x),beta[1])
  r2=1-np.sum((y-predicted)**2)/np.sum((y-y.mean())**2)
  fits.append(dict(view=view,Y_draft=int(status),n_players=len(t),intercept=float(beta[0]),slope=float(beta[1]),r_squared=float(r2),x_min=float(x.min()),x_max=float(x.max())))
pd.DataFrame(fits).to_csv(D/'peer_own_OLS_coefficients.csv',index=False)
(D/'peer_own_OLS_coefficients.json').write_text(json.dumps(fits,indent=2)+'\n')
# Reuse unchanged point layers/axes and append the four full-sample OLS fits.
code=(O/'build_centroid_peer_overlay_20261211.py').read_text()
code=code.replace('fig.suptitle(', 'fit_rows=json.loads((D/"peer_own_OLS_coefficients.json").read_text())\nfig.suptitle(',1)
code=code.replace("ax.grid(alpha=.17);ax.set_axisbelow(True)", """ax.grid(alpha=.17);ax.set_axisbelow(True)
    for status,color in [(0,'#2874a6'),(1,'#d55e00')]:
        r=next(r for r in fit_rows if r['view']==view and r['Y_draft']==status)
        xx=[r['x_min'],r['x_max']]
        yy=[r['intercept']+r['slope']*v for v in xx]
        ax.plot(xx,yy,color='white',lw=3.5,zorder=5)
        ax.plot(xx,yy,color=color,lw=2.5,ls=':',zorder=6)
    info=[r for r in fit_rows if r['view']==view]
    ax.text(.025,.97,'OLS slope: blue %.3f | orange %.3f' % (info[0]['slope'],info[1]['slope']),transform=ax.transAxes,va='top',fontsize=10,bbox=dict(facecolor='white',edgecolor='none',alpha=.9))""")
code=code.replace("marker='o',ls=''","marker='o',ls=':'")
code=code.replace('centroids_overlay_peer_own_ppm_all_and_final.png','centroids_overlay_peer_own_ppm_OLS_all_and_final.png')
code=code.replace('Blue filled dots and orange open circles distinguish overlapping groups; orange is drawn last for visibility.','Dotted lines: separate ordinary least squares fits with intercepts; each player has equal weight within his outcome group.')
code=code.replace('All players remain. Opacity and marker style aid viewing; colored area is not a normalized density or a draft probability.','Fits use all players in each group and run only across that group’s observed peer-PPM range. No confidence bands are shown.')
code=code.replace('Peer PPM is the mean of same-game leave-one-out teammate rates. Minutes and own performance are not held fixed.','These are unadjusted own-versus-peer performance trends within outcome groups, not draft probabilities or causal peer effects.')
exec(compile(code,str(O/'build_centroid_peer_overlay_20261211.py'),'exec'))
# Preserve the prior no-fit browser version; add an optional checkbox for this projection.
(D/'player-centroids-before-OLS.html').write_bytes((D/'player-centroids.html').read_bytes())
(D/'explorer_template_before_OLS.html').write_bytes((D/'explorer_template.html').read_bytes())
t=(D/'explorer_template.html').read_text()
assert 'id="ols"' not in t
t=t.replace('<p class="note">','<p><label><input id="ols" type="checkbox" checked> Show dotted OLS fits for peer PPM vs game PPM</label></p><p id="olsNote" class="small"></p><p class="note">',1)
t=t.replace("const data=JSON.parse(document.getElementById('data').textContent),$=id=>document.getElementById(id);","const data=JSON.parse(document.getElementById('data').textContent),$=id=>document.getElementById(id);")
t=t.replace("function render(){pending=false;","function render(){pending=false;$('ols').disabled=state.projection!=='zy';const showFits=$('ols').checked&&state.projection==='zy';$('olsNote').textContent=showFits?'Separate equal-player OLS fits with intercepts, within observed group x-ranges. No confidence bands; no adjustment for minutes. These lines do not estimate draft probability.':'';")
needle="const chosen=rr.find(r=>r[0]===picks[status]);"
replace="""if(showFits){for(const fit of data.ols.filter(f=>f.view===state.cohort&&(status===2||f.Y_draft===status))){const p=project([0,fit.intercept+fit.slope*fit.x_min,fit.x_min]),q=project([0,fit.intercept+fit.slope*fit.x_max,fit.x_max]);ctx.save();ctx.beginPath();ctx.rect(55,35,w-90,h-90);ctx.clip();ctx.strokeStyle='white';ctx.lineWidth=3.8;ctx.setLineDash([]);line(p,q);ctx.strokeStyle=colors[fit.Y_draft];ctx.lineWidth=2.5;ctx.setLineDash([2,5]);line(p,q);ctx.restore()}}
 const chosen=rr.find(r=>r[0]===picks[status]);"""
assert needle in t;t=t.replace(needle,replace)
t=t.replace("function schedule(){","$('ols').addEventListener('change',()=>schedule());\nfunction schedule(){",1)
# Default to the requested overlaid peer–own view, while retaining every previous mode.
t=t.replace('<option value="xy" selected>','<option value="xy">').replace('<option value="zy">','<option value="zy" selected>').replace("projection:'xy',layout:","projection:'zy',layout:")
payload=json.loads((D/'interactive_data.json').read_text());payload['ols']=fits
(D/'interactive_data_with_OLS.json').write_text(json.dumps(payload,separators=(',',':')))
(D/'explorer_template.html').write_text(t)
html=t.replace('__PAYLOAD__',json.dumps(payload,separators=(',',':')))
(D/'player-centroids.html').write_text(html);(O/'explorer_browser/player-centroids.html').write_text(html)
for p,h in preserved.items():
 if Path(p).name not in ['player-centroids.html','explorer_template.html']:assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
(D/'peer_own_OLS_provenance.json').write_text(json.dumps(dict(source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),model='mean_game_ppm = intercept + slope * mean_peer_ppm; separate by view and recorded draft status',weights='One equal observation per player; no game-count weighting',confidence_intervals='None drawn; no inferential claims',line_range='Observed min to max x within each fitted group',fits=fits,preserved_before_sha256=preserved),indent=2)+'\n')
print(pd.DataFrame(fits).to_string(index=False))

