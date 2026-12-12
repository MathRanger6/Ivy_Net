from pathlib import Path
import os
import pandas as pd
import numpy as np
P=Path(__file__).resolve().parent
os.environ.setdefault('MPLCONFIGDIR',str(P.parent/'.mplcache'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
src=P.parents[1]/'MBB-TOP7-01_top7_pair/game3d_opportunity_performance_peer_v1_20261211_game_membership.csv.gz'
f=pd.read_csv(P.parent/'high_rate_low_minutes_peers_20261211/final_season_membership.csv.gz')
target=f[f.target_high_rate_low_minutes].set_index('athlete_id')
assert len(target)==436
keys=['season','team_id','game_id']
cols=keys+['game_date','athlete_id','final_season','x_minutes','points','game_ppm','peer_ppm','explicit_dnp','plottable']
g=pd.read_csv(src,usecols=cols)
games=g.groupby(keys,as_index=False).agg(date=('game_date','first'),n=('game_ppm','count'),total=('game_ppm','sum'))
games['team_rate']=games.total/games.n.replace(0,np.nan)
team=games.groupby(keys[:2]).team_rate.mean()
ref=team.groupby(level='season').median()
players=g[g.athlete_id.isin(target.index)&g.final_season]
roster=players[['athlete_id',*keys[:2]]].drop_duplicates()
assert len(roster)==436 and roster.athlete_id.is_unique
hist=roster.merge(games,on=keys[:2]).merge(players.drop(columns=['game_date','final_season']),on=['athlete_id',*keys],how='left',validate='one_to_one',indicator=True)
absent=hist._merge.eq('left_only')
played=hist.game_ppm.notna()&hist.x_minutes.gt(0)&hist.plottable.eq(True)
status=np.select([played,absent,hist.x_minutes.eq(0)&(hist.points.fillna(0).eq(0))],['played','no player row','recorded zero or DNP'],default='unresolved row')
hist['status']=status
hist['peers']=(hist.total-hist.game_ppm.fillna(0))/(hist.n-hist.game_ppm.notna().astype(int)).replace(0,np.nan)
assert np.allclose(hist.loc[played,'peers'],hist.loc[played,'peer_ppm'])
hist['season_reference']=hist.season.map(ref)
hist.to_csv(P/'paired_game_history.csv.gz',index=False)
rows=[]
for ident,h in hist.groupby('athlete_id'):
 on=h[h.status.eq('played')].peers.dropna()
 off=h[h.status.isin(['recorded zero or DNP','no player row'])].peers.dropna()
 assert len(on)==target.loc[ident,'n_games'] and np.isclose(on.mean(),target.loc[ident,'mean_peer_ppm'])
 r=h.season_reference.iloc[0]
 rows.append(dict(athlete_id=ident,season=h.season.iloc[0],team_id=h.team_id.iloc[0],observed_games=len(h),on_games=len(on),off_games=len(off),on_ppm=on.mean(),off_ppm=off.mean(),season_loo_ppm=pd.concat([on,off]).mean(),difference=on.mean()-off.mean(),on_median=on.median(),off_median=off.median(),reference=r,recorded_zero_ppm=h.loc[h.status.eq('recorded zero or DNP'),'peers'].mean(),no_row_ppm=h.loc[h.status.eq('no player row'),'peers'].mean()))
d=pd.DataFrame(rows);d.to_csv(P/'player_paired_summaries.csv',index=False)
t=d.dropna(subset=['on_ppm','off_ppm'])
print('Statuses',hist.status.value_counts().to_dict(),'missing peers',hist.peers.isna().sum(),'teams',len(roster.drop_duplicates(keys[:2])))
print('paired',len(t),'no off',sum(d.off_games==0),'positive',sum(t.difference>1e-12),'ties',sum(t.difference.abs()<=1e-12))
print(t.drop(columns=['athlete_id','season','team_id']).quantile([.25,.5,.75]).T)
print('above season reference, on/off/both',sum(t.on_ppm>t.reference),sum(t.off_ppm>t.reference),sum((t.on_ppm>t.reference)&(t.off_ppm>t.reference)))
for col in ['recorded_zero_ppm','no_row_ppm']:
 u=t.dropna(subset=[col]); print(col,len(u),'median difference',np.median(u.on_ppm-u[col]) if len(u) else None)
print('all',d[['season_loo_ppm','observed_games','on_games','off_games']].median().to_dict(),'all above ref',sum(d.season_loo_ppm>d.reference))
fig,ax=plt.subplots(figsize=(7.8,6),layout='constrained')
lo=min(t.on_ppm.min(),t.off_ppm.min())-.01;hi=max(t.on_ppm.max(),t.off_ppm.max())+.01
ax.plot([lo,hi],[lo,hi],'--',color='gray',lw=1)
ax.scatter(t.off_ppm,t.on_ppm,s=18,alpha=.55,color='#63529b')
ax.set(xlim=(lo,hi),ylim=(lo,hi),aspect='equal',xlabel='Games without recorded positive minutes · teammate PPM',ylabel='Games the player played · teammate PPM',title='Teammate scoring across the same team’s season')
ax.grid(alpha=.15)
fig.text(.5,-.025,f'One point per player with both game types (n = {len(t)}). Above the line, teammates scored faster in appearances.',ha='center',fontsize=9)
fig.savefig(P/'paired_peer_scoring.png',dpi=160,bbox_inches='tight')

