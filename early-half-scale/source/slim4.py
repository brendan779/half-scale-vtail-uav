exec(open('slim3.py').read().split("for nc in")[0])
nc=9; ku=curvknots([h[0] for h in halves],nc); kl=curvknots([h[1] for h in halves],nc)
C=np.array([np.r_[bfit2(a,ku)[0],bfit2(b,kl)[0]] for a,b in halves])   # (40,18,2)
def ev(c):
    return np.r_[BSpline(ku,c[:nc],3)(np.linspace(0,1,300)),BSpline(kl,c[nc:],3)(np.linspace(0,1,300))]
sets={
 "A":[699,680,625,550,400,200,-100,-450,-800,-1140],
 "B":[699,690,650,575,450,250,0,-300,-600,-900,-1140],
 "C":[699,690,660,600,500,350,150,-150,-450,-750,-950,-1140],
}
for nm,ys in sets.items():
    idx=[]
    for y in ys:
        j=int(np.argmin(np.abs(Y-y))); idx.append(j)
    cs=CubicSpline(-Y[idx],C[idx],axis=0)
    es=[]
    for j,(a,b) in enumerate(halves):
        Q=ev(cs(-Y[j])); D=np.r_[a,b]; es.append(cKDTree(Q).query(D)[0].max())
    es=np.array(es); w=np.argsort(es)[-4:][::-1]
    print(nm,[int(Y[i]) for i in idx],"worst",es.max().round(2),"median",np.median(es).round(2),"worst at",[(int(Y[i]),es[i].round(2)) for i in w])
np.save('slimC.npy',C); pickle.dump((ku,kl),open('slimknots.pkl','wb'))
