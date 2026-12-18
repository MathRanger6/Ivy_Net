from analyze import *
D,ro,local=read()
def load(name):
    with open(out/name) as f:return list(csv.DictReader(f))
rows=load('results.csv')
tests=load('endpoint_tests.csv')
assert len(rows)==378 and len(tests)==72
outrows=[]
for t,temp in enumerate(TEMP):
    for j,k in enumerate(K):
        data=[r for r in rows if float(r['temperature'])==temp and int(r['K'])==k]
        assert len(data)==len(ALPHA)
        for i,row in enumerate(data):
            for rule,index in [('median',60),('capacity',121+j),('optimized',np.argmax(D[:TRAIN,i,t,j,:121].sum(0))),('predicted',np.argmin(abs(GRID-local[:TRAIN,i,t,j,1].mean())))]:
                assert np.isclose(float(row[rule]),D[TRAIN:,i,t,j,index].sum()*100/(k*600))
        for rule in ['median','capacity','predicted','optimized']:
            test=next(x for x in tests if float(x['temperature'])==temp and int(x['K'])==k and x['rule']==rule)
            inner=1+np.argmax([float(x[rule+'_train']) for x in data[1:-1]])
            assert np.isclose(float(test['interior_a']),ALPHA[inner])
            for field,i in [('random',0),('interior',inner),('sorted',-1)]:
                assert np.isclose(float(test[field]),float(data[i][rule]))
        arow=dict(temperature=temp,K=k)
        for label in ['median','capacity','predicted','optimized']:
            arow[label]=np.mean([float(x[label]) for x in data])
        arow['ratio_of_means']=arow['predicted']/arow['optimized']
        outrows.append(arow)
        if k==81:print(arow)
save('prediction_check.csv',outrows)
print("Verified 378 scenarios and 72 pairs of comparisons")
