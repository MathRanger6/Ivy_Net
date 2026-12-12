from pathlib import Path
import os,json,hashlib
OUT=Path(__file__).resolve().parent
D=OUT/'player_centroids_v1_20261211'
os.environ.setdefault('MPLCONFIGDIR',str(OUT/'.matplotlib_cache'))
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
source=D/'player_centroids.csv.gz'
original_hash=hashlib.sha256(source.read_bytes()).hexdigest()
c=pd.read_csv(source)
fig,axes=plt.subplots(1,2,figsize=(15,7),sharex=True,sharey=True)
fig.suptitle('Player centroids: minutes and scoring rate, with draft groups overlaid',fontsize=19,y=.97)
fig.text(.075,.91,'One dot per player · same centroid definitions, players and axis limits as the separate views',fontsize=11)
for ax,view in zip(axes,['All seasons','Final eligible season']):
    f=c[c.view.eq(view)]; a=f[f.Y_draft.eq(0)]; b=f[f.Y_draft.eq(1)]
    assert len(a)==27560 and len(b)==795
    ax.scatter(a.mean_minutes,a.mean_game_ppm,s=9,c='#4b86b4',alpha=.35,linewidths=0)
    ax.scatter(b.mean_minutes,b.mean_game_ppm,s=12,facecolors='none',edgecolors='#d55e00',alpha=.85,linewidths=.6)
    ax.set(xlim=(0,45),ylim=(0,1.4),xlabel='Mean minutes per game',title=view)
    ax.grid(alpha=.17);ax.set_axisbelow(True)
axes[0].set_ylabel('Mean game points per minute (PPM)')
fig.legend(handles=[Line2D([0],[0],marker='o',ls='',color='#4b86b4',label='No recorded draft by 2025 · 27,560 players'),
                    Line2D([0],[0],marker='o',ls='',markerfacecolor='none',color='#d55e00',label='Recorded drafted by 2025 · 795 players')],loc='upper center',bbox_to_anchor=(.5,.88),ncol=2,frameon=False)
fig.subplots_adjust(left=.075,right=.975,top=.78,bottom=.21,wspace=.09)
fig.text(.075,.13,'Blue filled dots and orange open circles distinguish overlapping groups; orange is drawn last for visibility.',fontsize=10)
fig.text(.075,.095,'All players remain. Opacity and marker style aid viewing; colored area is not a normalized density or a draft probability.',fontsize=10)
fig.text(.075,.06,'This projection averages over each player’s peer environments; it does not hold peer performance constant.',fontsize=10)
fig.savefig(D/'centroids_overlay_minutes_ppm_all_and_final.png',dpi=160);plt.close(fig)
assert hashlib.sha256(source.read_bytes()).hexdigest()==original_hash
t=(D/'explorer_template.html').read_text()
assert 'id="layout"' not in t
(D/'explorer_template_separate_preserved.html').write_text(t)
(D/'player-centroids-separate.html').write_bytes((D/'player-centroids.html').read_bytes())
(OUT/'explorer_browser/player-centroids-separate.html').write_bytes((D/'player-centroids.html').read_bytes())
t=t.replace('<label for="projection">View</label>','<label for="layout">Draft groups</label><select id="layout"><option value="overlay" selected>Overlaid 2D</option><option value="separate">Separate panels</option></select><label for="projection">View</label>')
t=t.replace('<option value="xy">','<option value="xy" selected>')
t=t.replace('<div class="grid"><section>','<div class="grid" id="separate"><section>')
t=t.replace('<p class="small">Games have equal weight', '<section id="overlay"><h2>Draft groups overlaid</h2><p class="small"><span style="color:#4b86b4">● No recorded draft by 2025: 27,560 players</span> &nbsp; <span style="color:#d55e00">○ Recorded drafted by 2025: 795 players</span></p><p id="count2" class="small"></p><canvas id="plot2" aria-label="Overlaid player centroids" role="img"></canvas><div id="readout2" class="readout">Select a player to see his values.</div><p class="small">Orange open circles are drawn over blue dots so both groups remain visible. Colors are not normalized densities or draft probabilities.</p></section><p class="small">Games have equal weight')
t=t.replace("projection:'3d',yaw:","projection:'xy',layout:'overlay',yaw:")
t=t.replace('let picks=[null,null],hit=[[],[]]','let picks=[null,null,null],hit=[[],[],[]]')
t=t.replace("for(let status=0;status<2;status++){\n const rr=data.rows[state.cohort].filter(r=>r[2]===status)", "$('separate').style.display=state.layout==='separate'?'grid':'none';$('overlay').hidden=state.layout!=='overlay';\nfor(let status=0;status<3;status++){\n if(status===2&&state.layout!=='overlay'||status<2&&state.layout!=='separate')continue;\n const rr=data.rows[state.cohort].filter(r=>status===2||r[2]===status).slice().sort((a,b)=>a[2]-b[2])")
old="for(const r of rr){const p=project(r.slice(3,6));ctx.beginPath();ctx.arc(...p,1.7,0,2*Math.PI);ctx.fill();hit[status].push({p,r})}"
new="for(const r of rr){const p=project(r.slice(3,6));ctx.beginPath();ctx.arc(...p,status===2&&r[2]===1?2.3:1.7,0,2*Math.PI);ctx.fillStyle=colors[r[2]];ctx.strokeStyle=colors[r[2]];ctx.globalAlpha=status===2&&r[2]===1?.85:.4;if(status===2&&r[2]===1){ctx.lineWidth=.8;ctx.stroke()}else ctx.fill();hit[status].push({p,r})}"
assert old in t;t=t.replace(old,new)
t=t.replace("chosen[1]+' (ESPN '","chosen[1]+(chosen[2]?' — recorded drafted':' — no recorded draft')+' (ESPN '")
t=t.replace("for(let key of ['cohort','projection'])$(key).addEventListener('change',()=>{state[key]=$(key).value;schedule()});","for(let key of ['cohort','projection','layout'])$(key).addEventListener('change',()=>{state[key]=$(key).value;if(key==='layout'&&state.layout==='overlay'&&state.projection==='3d'){state.projection='xy';$('projection').value='xy'}if(key==='projection'&&state.projection==='3d'){state.layout='separate';$('layout').value='separate'}schedule()});")
t=t.replace("picks[found[0][2]]=found[0][0];schedule()","picks[found[0][2]]=found[0][0];picks[2]=found[0][0];schedule()")
t=t.replace("picks[r[2]]=r[0];schedule()","picks[r[2]]=r[0];picks[2]=r[0];schedule()")
t=t.replace("for(let status=0;status<2;status++){let canvas=","for(let status=0;status<3;status++){let canvas=")
t=t.replace("Prior game-level figures and data remain unchanged.","Prior game-level figures and data remain unchanged. <a href=\"player-centroids-separate.html\">Original separate-panel explorer</a>.")
(D/'explorer_template.html').write_text(t)
h=t.replace('__PAYLOAD__',(D/'interactive_data.json').read_text())
(D/'player-centroids.html').write_text(h);(OUT/'explorer_browser/player-centroids.html').write_text(h)
note='''

## Overlay addition — 11 December 2026

Charles requested a common 2D plot to see where recorded draftee and other-player centroids overlap. Added [minutes–PPM overlays for both season views](centroids_overlay_minutes_ppm_all_and_final.png) and an “Overlaid 2D / Separate panels” selector to the existing explorer. All 28,355 players, equal-game centroids, positive-minute eligibility and full axis limits are unchanged. The overlay can also show the other two planar projections.

Blue filled dots denote no recorded draft through 2025; orange open circles denote recorded draftees and are drawn last for visibility. Marker treatment differs deliberately; colored area is not normalized density, sample proportion or draft probability. The minutes–PPM projection averages over each player's peer environments; it does not fix peer performance.

The plotted groups overlap in minutes–PPM space, with recorded draftees concentrated toward higher minutes and scoring rates. Overlap in a two-coordinate projection does not mean identical third-coordinate peer exposure or identical game histories. The overlay is a descriptive aid, not a test of conditional selection.

All separate PNGs and data remain intact. The earlier browser version is also preserved as [original separate-panel explorer](player-centroids-separate.html); the updated explorer retains its separate-panel mode and 90-degree elevation.
'''
with (D/'README.md').open('a') as f:f.write(note)
(D/'overlay_branch_addition.md').write_text(note)
(D/'overlay_provenance.json').write_text(json.dumps({'date':'2026-12-11','centroid_source_sha256':original_hash,'changed':'Display layout only; no data or eligibility change','players_per_view':28355,'drafted_per_view':795,'preserved':'Separate PNGs, source data, and standalone original explorer','xy_limits':[0,45,0,1.4]},indent=2)+'\n')
print('Saved overlay PNG, interactive selector, preserved separate version, and comparison notes.')

