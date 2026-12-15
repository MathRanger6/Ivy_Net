import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
import csv,sys
with open(sys.argv[1]) as f: rows=list(csv.DictReader(f))
def vals(k):return np.array([float(r[k]) for r in rows])
x=vals('bin');obs=vals('draft_rate');assert len(x)==16 and sum(vals('n'))==22795 and sum(vals('drafted'))==sum(vals('topK_selected'))==615
fig,ax=plt.subplots(figsize=(6.35,3.35),layout='constrained')
ax.bar(x-.17,obs,.32,label='Observed draft rate',color='#327c9d',zorder=2)
ax.errorbar(x-.17,obs,yerr=[np.maximum(0,obs-vals('ci_low')),vals('ci_high')-obs],fmt='none',ecolor='#333333',elinewidth=.85,capsize=2,zorder=3)
ax.bar(x+.17,vals('topK_rate'),.32,label='Highest 615 scorers selected',color='#dd842a',zorder=2)
for col,t,color,ls,marker in [('t0p25','0.25','#286b40','-','o'),('t0p7','0.7','#74419e','--','s'),('t2p5','2.5','#17647b','-.','^')]:
 ax.plot(x,vals('gibbs_rate_'+col),label='Temperature '+t,color=color,ls=ls,marker=marker,ms=3,lw=1.6,zorder=4)
ax.set(xticks=x,xlim=(.45,16.55),ylim=(0,.5),xlabel='Performance bin (1 = lowest, 16 = highest)',ylabel='Share drafted or selected')
ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0));ax.legend(frameon=False,loc='upper left',fontsize=8.5)
ax.grid(axis='y',alpha=.23);ax.spines[['right','top']].set_visible(False);ax.tick_params(labelsize=8.5)
fig.savefig('figure.png',dpi=320)
