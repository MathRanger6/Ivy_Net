from pathlib import Path
import json,hashlib
import pandas as pd,numpy as np
O=Path(__file__).resolve().parent;D=O/'player_centroids_v1_20261211';A=D/'own_band_choice_20261211';A.mkdir(exist_ok=True)
S=D/'player_centroids.csv.gz';before=hashlib.sha256(S.read_bytes()).hexdigest()
c=pd.read_csv(S)
rows=[];bins=[]
candidates=[(.40,.45),(.45,.50),(.50,.55),(.40,.50),(.45,.55)]
for view,f in c.groupby('view',sort=False):
 for lo,hi in candidates:
  t=f[f.mean_game_ppm.ge(lo)&f.mean_game_ppm.lt(hi)]
  peers=t.mean_peer_ppm
  rows.append(dict(view=view,own_lower=lo,own_upper_exclusive=hi,players=len(t),recorded_draftees=int(t.Y_draft.sum()),draft_rate=float(t.Y_draft.mean()),share_of_795_draftees=float(t.Y_draft.sum()/795),own_median=float(t.mean_game_ppm.median()),own_rank_lower=float(f.mean_game_ppm.lt(lo).mean()),own_rank_upper=float(f.mean_game_ppm.lt(hi).mean()),peer_min=float(peers.min()),peer_p05=float(peers.quantile(.05)),peer_p25=float(peers.quantile(.25)),peer_median=float(peers.median()),peer_p75=float(peers.quantile(.75)),peer_p95=float(peers.quantile(.95)),peer_max=float(peers.max()),median_mean_minutes=float(t.mean_minutes.median()),mean_minutes_p10=float(t.mean_minutes.quantile(.1)),mean_minutes_p90=float(t.mean_minutes.quantile(.9)),min_games=int(t.n_games.min()),median_games=float(t.n_games.median()),players_under5_mean_minutes=int(t.mean_minutes.lt(5).sum())))
  # Coarse headcounts only, not draft-rate geometry, to inspect available peer support.
  for left,right in [(0,.25),(.25,.28),(.28,.31),(.31,.34),(.34,.37),(.37,float('inf'))]:
   b=t[t.mean_peer_ppm.ge(left)&t.mean_peer_ppm.lt(right)]
   bins.append(dict(view=view,own_lower=lo,own_upper_exclusive=hi,peer_lower=left,peer_upper_exclusive=right,players=len(b)))
pd.DataFrame(rows).to_csv(A/'candidate_band_accounting.csv',index=False)
pd.DataFrame(bins).to_csv(A/'candidate_peer_headcounts.csv',index=False)
# Own-performance marginal distribution by outcome, no peer-outcome curve evaluated.
summary=[]
for (view,y),f in c.groupby(['view','Y_draft'],sort=False):
 summary.append(dict(view=view,Y_draft=int(y),players=len(f),**{'p'+str(int(q*100)):float(f.mean_game_ppm.quantile(q)) for q in [.1,.25,.5,.75,.9]}))
pd.DataFrame(summary).to_csv(A/'own_performance_quantiles.csv',index=False)
assert hashlib.sha256(S.read_bytes()).hexdigest()==before
(A/'provenance.json').write_text(json.dumps(dict(date='2026-12-11',source=str(S),source_sha256=before,candidates=candidates,selection_basis='Narrow raw-PPM intervals near the recorded-draftee median; compare counts and peer support before plotting peer-specific draft rates.',peer_curve_evaluated=False,manuscript_changed=False),indent=2)+'\n')
print(pd.DataFrame(rows)[['view','own_lower','own_upper_exclusive','players','recorded_draftees','draft_rate','share_of_795_draftees','own_rank_lower','own_rank_upper','peer_p05','peer_p95','median_mean_minutes','mean_minutes_p10','mean_minutes_p90']].to_string(index=False))
print(pd.DataFrame(summary).to_string(index=False))
print(pd.DataFrame(bins).query('own_lower==.45 and own_upper_exclusive==.50').to_string(index=False))

