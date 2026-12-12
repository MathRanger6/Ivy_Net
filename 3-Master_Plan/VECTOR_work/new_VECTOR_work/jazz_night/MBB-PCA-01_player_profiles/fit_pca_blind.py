from pathlib import Path
import os,json,hashlib
P=Path(__file__).resolve().parent
os.environ.setdefault('MPLCONFIGDIR',str(P/'.mplcache'))
import numpy as np,pandas as pd,sklearn
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
S=P.parent/'MBB-TOP7-01_top7_pair/player_centroids_v1_20261211/player_centroids.csv.gz'
FEATURES=['mean_game_ppm','mean_minutes','mean_peer_ppm']
VIEWS=['Final eligible season','All seasons']
LABELS=['Own game PPM','Minutes per game','Same-game LOO peer PPM']
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert not (P/'fit_frozen.json').exists(), 'Existing frozen fit; use a new version to refit.'
(P/'decision_before_fit.md').write_text("""# MBB-PCA-01: initial specification — 11 December 2026

Question: Do performance, opportunity and peer environment organize players into interpretable dimensions before draft labels are revealed?

Use the complete existing centroid population, one row per player per view, without the preceding 0.45–0.50 band or top-7% restriction. Final eligible season is primary; all seasons is a separate comparison. Inputs are mean game PPM, mean minutes per game, and mean same-game LOO peer PPM. Each coordinate averages the same eligible positive-minute games. Existing eligibility remains; no new low-minute exclusion.

These three variables directly represent performance, opportunity, and realized peer production. Exclude raw point totals and additional PPM versions to avoid redundant representations; exclude game counts, career length and game variability initially to avoid mixing exposure/measurement coverage with the core profile. These may be examined later in explicit sensitivity branches. Exclude draft status, draft year/pick and IDs as features.

Standardize each input to zero mean and unit population variance separately in each view, then use deterministic full-SVD PCA, retaining all three components. No clipping, winsorization, imputation, logarithms or reweighting. Fix arbitrary component signs so the largest absolute coefficient is positive. Save the fit and unlabelled player scores before loading draft labels. The primary displayed projection is PC1 versus PC2, chosen by variance ordering, not outcomes; save all pair projections too.

This is exploratory visualization, not clustering, classification, causal identification or out-of-sample prediction. With three inputs, three components are a rotation of the standardized data and create no new information. LOO's algebraic dependence remains relevant. Do not force a number of clusters or name an inferred talent group from a visual cloud.
""")
df=pd.read_csv(S,usecols=['view','athlete_id']+FEATURES)
assert len(df)==56710 and not df.duplicated(['view','athlete_id']).any()
assert np.isfinite(df[FEATURES]).all().all()
models={};scoreparts=[];weights=[];explained=[];summaries=[];corrs=[];audit=[]
for view in VIEWS:
 g=df[df.view.eq(view)].sort_values('athlete_id').reset_index(drop=True)
 assert len(g)==28355
 X=g[FEATURES].to_numpy();sc=StandardScaler();Z=sc.fit_transform(X)
 pc=PCA(n_components=3,svd_solver='full',whiten=False).fit(Z)
 for j in range(3):
  if pc.components_[j,np.argmax(abs(pc.components_[j]))]<0:pc.components_[j]*=-1
 scores=pc.transform(Z)
 assert np.allclose(pc.components_@pc.components_.T,np.eye(3),atol=1e-12)
 assert np.allclose(pc.inverse_transform(scores),Z,atol=1e-12)
 assert np.allclose(np.mean(Z,axis=0),0,atol=1e-12) and np.allclose(Z.var(axis=0),1)
 rec=g[['view','athlete_id']].copy()
 for j in range(3):rec['PC'+str(j+1)]=scores[:,j]
 scoreparts.append(rec)
 models[view]={'features':FEATURES,'n':len(g),'means':sc.mean_.tolist(),'scales':sc.scale_.tolist(),'pca_center':pc.mean_.tolist(),'components':pc.components_.tolist(),'explained_variance_ratio':pc.explained_variance_ratio_.tolist(),'explained_variance':pc.explained_variance_.tolist(),'bounds':{}}
 for j in range(3):
  lo,hi=float(scores[:,j].min()),float(scores[:,j].max());pad=.04*(hi-lo)
  models[view]['bounds']['PC'+str(j+1)]=[lo-pad,hi+pad]
  explained.append({'view':view,'component':'PC'+str(j+1),'variance_share':pc.explained_variance_ratio_[j]})
  for k,f in enumerate(FEATURES):
   weights.append({'view':view,'component':'PC'+str(j+1),'feature':f,'coefficient_on_standardized_input':pc.components_[j,k],'correlation_with_component':np.corrcoef(Z[:,k],scores[:,j])[0,1]})
 for k,f in enumerate(FEATURES):
  summaries.append({'view':view,'feature':f,'n':len(g),'mean':X[:,k].mean(),'scale_population_sd':sc.scale_[k],'min':X[:,k].min(),'p01':np.quantile(X[:,k],.01),'median':np.median(X[:,k]),'p99':np.quantile(X[:,k],.99),'max':X[:,k].max()})
 for k,f in enumerate(FEATURES):
  for l,h in enumerate(FEATURES):corrs.append({'view':view,'feature1':f,'feature2':h,'correlation':np.corrcoef(Z[:,k],Z[:,l])[0,1]})
 rad=(Z**2).sum(axis=1);n=int(np.ceil(.01*len(g)))
 audit.append({'view':view,'largest_radius_players':n,'share_total_standardized_squared_distance':float(np.sort(rad)[-n:].sum()/rad.sum())})
scores=pd.concat(scoreparts,ignore_index=True)
scores.to_csv(P/'unlabelled_player_scores.csv.gz',index=False)
pd.DataFrame(weights).to_csv(P/'component_weights.csv',index=False)
pd.DataFrame(explained).to_csv(P/'explained_variance.csv',index=False)
pd.DataFrame(summaries).to_csv(P/'input_summary.csv',index=False)
pd.DataFrame(corrs).to_csv(P/'input_correlations.csv',index=False)
(P/'outlier_influence_description.json').write_text(json.dumps(audit,indent=2))
plt.rcParams.update({'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False})
fig,axs=plt.subplots(2,3,figsize=(15,10))
for row,view in enumerate(VIEWS):
 s=scores[scores.view.eq(view)]
 for col,(j,k) in enumerate([(1,2),(1,3),(2,3)]):
  ax=axs[row,col];ax.scatter(s['PC'+str(j)],s['PC'+str(k)],s=3,alpha=.16,c='#496575',rasterized=True)
  ax.set(xlim=models[view]['bounds']['PC'+str(j)],ylim=models[view]['bounds']['PC'+str(k)],xlabel=f'PC{j}',ylabel=f'PC{k}',title=f'{view} · PC{j} / PC{k}')
  ax.grid(alpha=.15)
fig.suptitle('Player profiles before revealing draft status',fontsize=20,y=.98)
fig.text(.06,.94,'Three standardized inputs: own game PPM, minutes per game, same-game LOO peer PPM · 28,355 players per view',fontsize=11)
fig.subplots_adjust(top=.88,bottom=.12,wspace=.25,hspace=.32)
fig.text(.06,.05,'Every player retained. Each view fitted separately; axes are combinations of the inputs, not talent scores or assigned clusters.',fontsize=11)
fig.savefig(P/'PCA_unlabelled_all_pairs.png',dpi=160);plt.close(fig)
fig,axs=plt.subplots(1,2,figsize=(13,5.8))
for ax,view in zip(axs,VIEWS):
 mat=np.array(models[view]['components']);im=ax.imshow(mat,cmap='RdBu_r',vmin=-1,vmax=1,aspect='auto')
 ax.set_xticks(range(3),['Own game\nPPM','Minutes\nper game','LOO peer\nPPM'])
 ax.set_yticks(range(3),[f'PC{j+1}: {v:.1%}' for j,v in enumerate(models[view]['explained_variance_ratio'])])
 ax.set_title(view)
 for j in range(3):
  for k in range(3):ax.text(k,j,f'{mat[j,k]:+.3f}',ha='center',va='center',color='white' if abs(mat[j,k])>.6 else 'black',fontsize=13)
fig.suptitle('What each principal component combines',fontsize=20)
fig.subplots_adjust(left=.12,right=.9,top=.83,bottom=.22,wspace=.45)
cax=fig.add_axes([.93,.23,.015,.60]);fig.colorbar(im,cax=cax,label='Coefficient')
fig.text(.06,.08,'Rows give variance captured and coefficients on standardized inputs. Signs are arbitrary; largest absolute coefficient is oriented positive.',fontsize=10)
fig.savefig(P/'PCA_component_weights.png',dpi=160);plt.close(fig)
manifest={'date':'2026-12-11','source':str(S),'source_sha256':sha(S),'sklearn_version':sklearn.__version__,'features':FEATURES,'models':models,'labels_read':False,'no_filters_added':True,'standardization':'Separate mean/SD scaling per view; population SD','sign_rule':'Largest absolute coefficient positive','all_components_retained':True,'clustering_performed':False,'fit_files_sha256':{f:sha(P/f) for f in ['decision_before_fit.md','unlabelled_player_scores.csv.gz','component_weights.csv','explained_variance.csv','PCA_unlabelled_all_pairs.png']}}
(P/'fit_frozen.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(pd.DataFrame(explained).to_string(index=False))
print(pd.DataFrame(weights).to_string(index=False))
print('Fit frozen WITHOUT loading draft status. Full reconstruction and uniqueness checks passed.')

