from pathlib import Path
import pandas as pd, numpy as np,hashlib
from score import OUT,P,F,sha
r=pd.read_csv(OUT/'MBB_player_scores.csv',float_precision='round_trip')
p=pd.read_csv(P,float_precision='round_trip')
pd.testing.assert_frame_equal(r[p.columns],p)
a=r.A_i.to_numpy()
np.testing.assert_allclose(2*a-r.C_j-r.C_LOO_raw,r.S_i,atol=1e-12,rtol=0)
full=pd.read_pickle(F)
# Recompute the mean directly after removing each focal ID, without group subtraction.
teams={(team,season):x.set_index('athlete_id').perf for (team,season),x in full.groupby(['team_id','season'])}
L=np.array([teams[row.team_id,row.season].drop(row.athlete_id).mean() for row in r.itertuples()])
np.testing.assert_allclose(r.C_LOO_raw,L,atol=1e-11,rtol=0)
for field in ['S_i_Q16','S_i_EW16','S_i_p90_Q16','A_i_Q16']:
    tab=pd.read_csv(OUT/(field+'.csv'))
    grp=r.groupby(field).Y_draft.agg(['size','sum']).reindex(range(1,17),fill_value=0)
    np.testing.assert_array_equal(tab.n,grp['size'])
    np.testing.assert_array_equal(tab.drafted,grp['sum'])
print('Passed, all original columns retained, all peer means and rates verified.')
