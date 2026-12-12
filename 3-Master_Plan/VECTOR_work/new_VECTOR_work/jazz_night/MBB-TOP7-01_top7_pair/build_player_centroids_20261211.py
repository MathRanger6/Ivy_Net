from pathlib import Path
import os, json, hashlib
OUT=Path(__file__).resolve().parent
DEST=OUT/'player_centroids_v1_20261211'
DEST.mkdir(exist_ok=True)
os.environ.setdefault('MPLCONFIGDIR',str(OUT/'.matplotlib_cache'))
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

SOURCE=OUT/'game3d_opportunity_performance_peer_v1_20261211_game_membership.csv.gz'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
protected={str(p):sha(p) for p in OUT.glob('*.png')}
source_sha=sha(SOURCE)
d=pd.read_csv(SOURCE,low_memory=False)
good=d[d.plottable & d.x_minutes.gt(0)].copy()
good['game_ppm']=good.y_points/good.x_minutes
assert np.isfinite(good[['x_minutes','game_ppm','peer_ppm']]).all().all()
assert not good.duplicated(['athlete_id','team_id','game_id']).any()
assert good.groupby('athlete_id').Y_draft.nunique().max()==1
frames=[]; accounting=[]
for view,raw in [('All seasons',d),('Final eligible season',d[d.final_season])]:
    f=good if view=='All seasons' else good[good.final_season]
    expected=1858857 if view=='All seasons' else 701840
    assert len(f)==expected
    f=f.copy(); f['ppm_peer_product']=f.game_ppm*f.peer_ppm
    f['minutes_ppm_product']=f.x_minutes*f.game_ppm
    c=f.groupby('athlete_id',sort=True).agg(
        name=('athlete_display_name','first'),Y_draft=('Y_draft','first'),
        n_games=('game_id','size'),n_seasons=('season','nunique'),
        first_season=('season','min'),last_season=('season','max'),
        mean_minutes=('x_minutes','mean'),mean_game_ppm=('game_ppm','mean'),
        mean_peer_ppm=('peer_ppm','mean'),mean_points=('y_points','mean'),
        total_minutes=('x_minutes','sum'),total_points=('y_points','sum'),
        sd_minutes=('x_minutes','std'),sd_game_ppm=('game_ppm','std'),sd_peer_ppm=('peer_ppm','std'),
        mean_peer_n=('peer_n','mean'),min_game_minutes=('x_minutes','min'),max_game_minutes=('x_minutes','max'),
        n_under5=('x_minutes',lambda v:int(v.lt(5).sum())),
        n_peer_quality_flag=('team_game_bad_zero_min_points','sum'),
        mean_ppm_peer_product=('ppm_peer_product','mean'),mean_minutes_ppm_product=('minutes_ppm_product','mean')
    ).reset_index()
    c['pooled_points_per_minute']=c.total_points/c.total_minutes
    c['game_mean_minus_pooled_ppm']=c.mean_game_ppm-c.pooled_points_per_minute
    c['within_player_cov_ppm_peer_population']=c.mean_ppm_peer_product-c.mean_game_ppm*c.mean_peer_ppm
    c['within_player_cov_minutes_ppm_population']=c.mean_minutes_ppm_product-c.mean_minutes*c.mean_game_ppm
    c['source_records']=c.athlete_id.map(raw.groupby('athlete_id').size())
    c['records_without_complete_positive_minute_coordinate']=c.source_records-c.n_games
    c['view']=view
    assert len(c)==28355 and c.Y_draft.sum()==795 and c.athlete_id.is_unique
    assert c.n_games.sum()==len(f)
    # Check means independently for a deterministic sample, including scarce appearances.
    check_ids=set(c.sample(12,random_state=11).athlete_id)|set(c.nsmallest(5,'n_games').athlete_id)
    for aid in check_ids:
        a=f[f.athlete_id.eq(aid)]; b=c[c.athlete_id.eq(aid)].iloc[0]
        assert np.allclose(a[['x_minutes','game_ppm','peer_ppm']].to_numpy().sum(axis=0)/len(a),[b.mean_minutes,b.mean_game_ppm,b.mean_peer_ppm])
    for status,t in c.groupby('Y_draft'):
        accounting.append(dict(view=view,Y_draft=int(status),players=len(t),game_records=int(t.n_games.sum()),
            median_games=float(t.n_games.median()),min_games=int(t.n_games.min()),max_games=int(t.n_games.max()),
            median_mean_minutes=float(t.mean_minutes.median()),median_mean_game_ppm=float(t.mean_game_ppm.median()),
            median_mean_peer_ppm=float(t.mean_peer_ppm.median()),players_with_under5_games=int(t.n_under5.gt(0).sum()),
            median_pooled_ppm=float(t.pooled_points_per_minute.median()),
            median_game_mean_minus_pooled_ppm=float(t.game_mean_minus_pooled_ppm.median())))
    frames.append(c)
c=pd.concat(frames,ignore_index=True)
assert set(frames[0].athlete_id)==set(frames[1].athlete_id)
c.to_csv(DEST/'player_centroids.csv.gz',index=False)
summary=pd.DataFrame(accounting); summary.to_csv(DEST/'summary.csv',index=False)
limits=[float(np.ceil(c.mean_minutes.max()/5)*5),float(np.ceil(c.mean_game_ppm.max()*10)/10),float(np.ceil(c.mean_peer_ppm.max()*10)/10)]
colors=['#4b86b4','#d55e00']; statuses=['No recorded draft by 2025','Recorded drafted by 2025']
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig=plt.figure(figsize=(16,14))
fig.suptitle('One player, one centroid of his game experiences',fontsize=22,y=.975)
fig.text(.06,.942,'2009–2025 · equal weight per eligible game · separate draft groups · identical axes in all four panels',fontsize=12)
for row,view in enumerate(['All seasons','Final eligible season']):
    for status in [0,1]:
        t=c[c.view.eq(view)&c.Y_draft.eq(status)]
        ax=fig.add_subplot(2,2,row*2+status+1,projection='3d')
        ax.scatter(t.mean_minutes,t.mean_game_ppm,t.mean_peer_ppm,s=5,alpha=.42,c=colors[status],depthshade=False,linewidths=0)
        ax.set(xlim=(0,limits[0]),ylim=(0,limits[1]),zlim=(0,limits[2]))
        ax.set_xlabel('Mean minutes per game',labelpad=10);ax.set_ylabel('Mean game PPM',labelpad=10)
        ax.set_zlabel('Mean same-game peer PPM',labelpad=10)
        ax.view_init(elev=24,azim=-55)
        ax.set_title(f'{view} | {statuses[status]}\n{len(t):,} players · {t.n_games.sum():,} contributing games',fontsize=12,pad=8)
fig.subplots_adjust(left=.025,right=.94,top=.89,bottom=.12,hspace=.18,wspace=.08)
notes=[
'Every eligible player appears once per view; all 28,355 players (795 recorded draftees) are retained in each view. No dot sampling.',
'Coordinates average minutes, individual game PPM and the leave-one-out same-game teammate mean over the same positive-minute games.',
'Low-minute games remain. Zero-minute PPM is undefined and is not assigned a zero; excluded-coordinate counts are saved for every player.',
'Mean game PPM differs from total points ÷ total minutes. Final season uses the existing final eligible team-season choice.',
'A centroid summarizes location, not variability or timing. Peer production is not fitted roster pressure; recorded draft status is not a causal effect.'
]
for j,t in enumerate(notes):fig.text(.06,.092-j*.016,t,fontsize=9)
fig.savefig(DEST/'centroids_3D_all_and_final.png',dpi=155);plt.close(fig)

# Readable planar projections, each with separate draft-status rows and matched axes.
for view,slug in [('All seasons','all_seasons'),('Final eligible season','final_season')]:
    fig,axes=plt.subplots(2,3,figsize=(17,10))
    fig.suptitle(f'Player centroids — {view.lower()}',fontsize=22,y=.97)
    fig.text(.07,.925,'One dot per player · arithmetic means across eligible games · common limits between draft groups and season views',fontsize=11)
    pairs=[('mean_minutes','mean_game_ppm',limits[0],limits[1],'Mean minutes per game','Mean game PPM'),
           ('mean_peer_ppm','mean_game_ppm',limits[2],limits[1],'Mean same-game peer PPM','Mean game PPM'),
           ('mean_peer_ppm','mean_minutes',limits[2],limits[0],'Mean same-game peer PPM','Mean minutes per game')]
    for status in [0,1]:
        t=c[c.view.eq(view)&c.Y_draft.eq(status)]
        for k,(x,y,xlim,ylim,xlab,ylab) in enumerate(pairs):
            ax=axes[status,k]; ax.scatter(t[x],t[y],s=5,alpha=.35,c=colors[status],linewidths=0)
            ax.set(xlim=(0,xlim),ylim=(0,ylim),xlabel=xlab,ylabel=ylab)
            ax.set_title(f'{statuses[status]} · n = {len(t):,}',fontsize=11);ax.grid(alpha=.16);ax.set_axisbelow(True)
    fig.subplots_adjust(left=.07,right=.98,top=.86,bottom=.15,hspace=.35,wspace=.25)
    for j,t in enumerate(notes[1:]):fig.text(.07,.095-j*.02,t,fontsize=9)
    fig.savefig(DEST/f'centroids_projections_{slug}.png',dpi=150);plt.close(fig)

# Compact input for an offline browser explorer; every player is present, with identity and number of games.
payload=dict(limits=limits,rows={})
for view,frame in c.groupby('view',sort=False):
    payload['rows'][view]=[[int(t.athlete_id),str(t.name),int(t.Y_draft),float(t.mean_minutes),float(t.mean_game_ppm),float(t.mean_peer_ppm),int(t.n_games),int(t.first_season),int(t.last_season),float(t.pooled_points_per_minute)] for t in frame.itertuples()]
(DEST/'interactive_data.json').write_text(json.dumps(payload,separators=(',',':')))
meta=dict(date='2026-12-11',source=str(SOURCE),source_sha256=source_sha,
    definition='Per athlete arithmetic means of minutes, game points/minutes and same-game LOO peer PPM, using identical positive-minute plottable games in every coordinate.',
    all_seasons='All retained eligible games across 2009–2025; games equally weighted, not season means equally weighted.',
    final_season='Existing final eligible player-team-season flag, unchanged; no new final-season selector.',
    selection='Existing mg10/min20 eligibility and recorded draft outcome through 2025 unchanged. No new filter, sampling or winsorization.',
    peer='Original same-game equal-weight individual teammate PPM, focal excluded; peers computed before final-season and outcome grouping.',
    interpretation='Centroid is location only. Within-player SD, population covariances, counts and source records retained; it does not recover the joint distribution or timing.',
    pooled_ppm='Saved for comparison only; not used as the centroid performance coordinate.',
    limits=limits,summary=accounting,preserved_prior_pngs=protected,manuscript_changed=False)
assert sha(SOURCE)==source_sha and all(sha(Path(p))==h for p,h in protected.items())
(DEST/'provenance.json').write_text(json.dumps(meta,indent=2)+'\n')
print(summary.to_string(index=False));print('limits:',limits);print('PASS: game accounting, one dot per player, sampled centroid identities, preserved source and prior plots.')
