from pathlib import Path
import hashlib,json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
R=Path('/Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE')
source=R/'5-Manuscript/03_Data_and_Empirics/notes/outputs/20261209_ch3_ppm_by_position/CH3_20261209_ppm_by_position_player_values.csv'
d=pd.read_csv(source); positions=['guard','forward','center']; colors=['#285A83','#23796F','#A65437']
m=d.position_main.isin(positions); assert len(d)==22795 and m.sum()==22199 and d.loc[m,'Y_draft'].sum()==590
v=d.perf_z; lo=min(v.min(),np.percentile(v,.1)-.5); old=np.arange(lo,np.percentile(v,99.9)+.5+.3,.15)
bins=lo+np.arange(int(np.ceil((v.max()-lo)/.15))+1)*.15
stem='Ch3_ppm_by_position_dissertation_20261209'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11})
fig,axes=plt.subplots(3,3,figsize=(12,10),sharex=True,sharey=True)
counts=[]
for c,(label,mask) in enumerate([('All players',m),('Recorded draft selection',m & d.Y_draft.eq(1)),('No recorded draft selection',m & d.Y_draft.eq(0))]):
 for r,pos in enumerate(positions):
  a=axes[r,c]; g=d.loc[mask & d.position_main.eq(pos),'perf_z']; h,_=np.histogram(g,bins); assert h.sum()==len(g)
  old_h,_=np.histogram(g,old); assert np.array_equal(old_h,h[:len(old_h)])
  a.hist(g,bins=bins,weights=np.ones(len(g))*100/len(g),color=colors[r],edgecolor='white',linewidth=.25)
  a.axvline(g.median(),color='#333333',linestyle='--',linewidth=1.1)
  a.text(.97,.94,f'n = {len(g):,}\nMedian = {g.median():.2f}',ha='right',va='top',transform=a.transAxes,fontsize=10)
  a.grid(axis='y',alpha=.2); a.set_axisbelow(True); a.set_xlim(bins[0],bins[-1]);a.set_xticks([-3,-1,1,3,5])
  if r==0:a.set_title(label,fontsize=11,pad=12)
  if c==0:a.set_ylabel(pos.title()+'s\nPlayers (%)',fontsize=11)
  if r==2:a.set_xlabel('Standardized points per minute (z)',fontsize=10)
  counts.append({'position':pos,'group':label,'n':len(g),'histogram_n':int(h.sum())})
fig.suptitle('Scoring performance by player position and draft status',fontsize=17,y=.98)
fig.text(.5,.935,'Final eligible observed college seasons, 2009–2021',ha='center',fontsize=12)
fig.text(.5,.02,'22,199 players shown; 596 with hybrid or other position labels omitted.\nEqual-width bins of 0.15 standard deviations; dashed lines indicate medians.',ha='center',fontsize=10,color='#444444')
fig.subplots_adjust(left=.085,right=.99,bottom=.11,top=.86,hspace=.12,wspace=.08)
fig.savefig(stem+'.png',dpi=300,facecolor='white'); fig.savefig(stem+'.svg',facecolor='white'); fig.savefig('preview.png',dpi=100,facecolor='white');plt.close(fig)
caption='''**Figure X.X. Scoring performance by player position and draft status.** Rows distinguish guards, forwards, and centers; columns show all players, players with a recorded NBA draft selection through 2021, and players without a recorded selection. The figure includes 22,199 players: 12,215 guards, 8,329 forwards, and 1,655 centers. Of these, 590 have recorded draft selections (288 guards, 258 forwards, and 44 centers). The underlying analysis sample contains 22,795 players and 615 recorded draftees; 596 players with hybrid or other position labels, including 25 recorded draftees, are omitted from this position comparison. Each player contributes his final eligible observed team-season from 2009–2021, subject to more than ten recorded team games and at least 20 total minutes of playing time. Points per minute is standardized within season using all qualifying player–team–season records before selecting each player's final observation. Position is taken from the ESPN records for that team-season. Bar heights show the percentage of players within each position-and-draft-status group in bins of 0.15 standard deviations; dashed lines indicate medians. Absence of a recorded draft selection refers to the available draft register through 2021.'''
Path(stem+'.caption.md').write_text(caption+'\n')
Path(stem+'.verification.json').write_text(json.dumps({'source':str(source),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'changes':'Reader-facing labels; corrected caption; original 0.15-bin edges extended to include six formerly out-of-range observations. All original bin counts unchanged. No cohort or score changes.','counts':counts,'bin_min':bins[0],'bin_max':bins[-1]},indent=2)+'\n')
print('Verified: all 22,199 players included; existing bin counts preserved. PNG, SVG, caption and verification saved.')
