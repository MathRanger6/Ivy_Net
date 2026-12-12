from pathlib import Path
import json,hashlib,os
O=Path(__file__).resolve().parent;D=O/'player_centroids_v1_20261211';A=D/'LOO_construction_audit_20261211';A.mkdir(exist_ok=True)
os.environ.setdefault('MPLCONFIGDIR',str(O/'.matplotlib_cache'))
import pandas as pd,numpy as np
S=O/'game3d_opportunity_performance_peer_v1_20261211_game_membership.csv.gz'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
protected={str(p):sha(p) for p in [S,D/'player_centroids.csv.gz',*D.glob('*.png'),D/'player-centroids.html']}
cols=['athlete_id','season','team_id','game_id','plottable','final_season','x_minutes','y_points','peer_ppm','peer_n','Y_draft']
raw=pd.read_csv(S,usecols=cols);g=raw[raw.plottable & raw.x_minutes.gt(0)].copy()
g['own']=g.y_points/g.x_minutes
keys=['season','team_id','game_id']
grp=g.groupby(keys,sort=False)
g['full_n']=grp.own.transform('size')
g['shared']=grp.own.transform('mean')
assert np.array_equal(g.full_n.to_numpy(),g.peer_n.to_numpy()+1)
rebuild=(g.shared*g.full_n-g.own)/g.peer_n
assert np.allclose(rebuild,g.peer_ppm,atol=1e-12)
g['correction']=(g.shared-g.own)/g.peer_n
assert np.allclose(g.peer_ppm,g.shared+g.correction,atol=1e-12)
allc=[];rows=[];gamestats=[]
cov=lambda a,b:float(np.mean((a-a.mean())*(b-b.mean())))
for view,f in [('All seasons',g),('Final eligible season',g[g.final_season])]:
 c=f.groupby('athlete_id',sort=True).agg(Y_draft=('Y_draft','first'),games=('own','size'),own=('own','mean'),loo=('peer_ppm','mean'),shared=('shared','mean'),correction=('correction','mean'),mean_peer_n=('peer_n','mean')).reset_index()
 c['view']=view
 orig=pd.read_csv(D/'player_centroids.csv.gz')
 chk=c.merge(orig[orig.view.eq(view)],on='athlete_id',validate='one_to_one')
 assert len(chk)==28355 and np.allclose(chk.own,chk.mean_game_ppm) and np.allclose(chk.loo,chk.mean_peer_ppm)
 assert np.allclose(c.loo,c.shared+c.correction)
 for status,t in c.groupby('Y_draft'):
  y=t.own.to_numpy();l=t.loo.to_numpy();m=t.shared.to_numpy();d=t.correction.to_numpy()
  cy_l=cov(y,l);cy_m=cov(y,m);cy_d=cov(y,d);vl=np.var(l)
  assert np.isclose(cy_l,cy_m+cy_d,atol=1e-12)
  def fit(x):
   b=cov(x,y)/np.var(x);a=y.mean()-b*x.mean()
   return float(a),float(b),float(cov(x,y)**2/(np.var(x)*np.var(y)))
  al,bl,rl=fit(l);am,bm,rm=fit(m)
  rows.append(dict(view=view,Y_draft=int(status),players=len(t),games=int(t.games.sum()),loo_intercept=al,loo_slope=bl,loo_r2=rl,shared_intercept=am,shared_slope=bm,shared_r2=rm,cov_own_loo=cy_l,cov_own_shared=cy_m,cov_own_correction=cy_d,loo_variance=float(vl),shared_variance=float(np.var(m)),shared_contribution_to_loo_slope=cy_m/vl,correction_contribution_to_loo_slope=cy_d/vl,negative_correction_to_net_cov_ratio=cy_d/cy_l,mean_peer_n=float(t.mean_peer_n.mean())))
  # Supporting decomposition is game-weighted and explicitly distinct from the centroid analysis.
  h=f[f.Y_draft.eq(status)]
  hgroup=h.groupby(keys,sort=False)
  ys=h.own.to_numpy();ls=h.peer_ppm.to_numpy()
  yg=hgroup.own.transform('mean').to_numpy();lg=hgroup.peer_ppm.transform('mean').to_numpy()
  between=cov(yg,lg);within=float(np.mean((ys-yg)*(ls-lg)));total=cov(ys,ls)
  identity=-float(np.mean((ys-yg)**2/h.peer_n.to_numpy()))
  assert np.isclose(within,identity,atol=1e-12) and np.isclose(total,between+within,atol=1e-12)
  gamestats.append(dict(view=view,Y_draft=int(status),game_rows=len(h),team_games=hgroup.ngroups,total_game_cov=total,between_team_game_cov=between,within_team_game_cov=within,within_identity=identity))
 allc.append(c)
c=pd.concat(allc,ignore_index=True);c.to_csv(A/'player_membership_and_components.csv.gz',index=False)
pd.DataFrame(rows).to_csv(A/'centroid_covariance_decomposition.csv',index=False)
pd.DataFrame(gamestats).to_csv(A/'game_level_within_between_decomposition.csv',index=False)
(A/'preservation_manifest.json').write_text(json.dumps(protected,indent=2))
assert all(sha(Path(p))==h for p,h in protected.items())
print(pd.DataFrame(rows).to_string(index=False))
print('\nSupporting GAME-WEIGHTED decomposition (not centroid OLS):')
print(pd.DataFrame(gamestats).to_string(index=False))
print('PASS exact LOO reconstruction, unchanged centroids, covariance identities, preserved inputs/figures.')

