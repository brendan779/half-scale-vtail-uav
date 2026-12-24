import json, pickle, numpy as np
from scipy.interpolate import make_lsq_spline
def fit(P, nc, k=3, index=False):
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; t=s/s[-1]
    if index: t=np.linspace(0,1,len(P))
    inner=np.linspace(0,1,nc-k+1)[1:-1]
    knots=np.r_[[0]*(k+1),inner,[1]*(k+1)]
    w=np.ones(len(t)); w[0]=w[-1]=1e4
    sp=make_lsq_spline(t,P,knots,k=k,w=w)
    tt=np.linspace(0,1,2000); C=sp(tt)
    from scipy.spatial import cKDTree
    err=cKDTree(C).query(P)[0].max()
    return sp.c, knots, err
if __name__=="__main__":
    import sys
    nc=int(sys.argv[1])
    T="/private/var/folders/jb/hrn_pf9j6fs1m5m1_z5wjkkc0000gn/T/solidcraft-mcp-30953-371f6f58/"
    d=json.load(open(T+"f2.json"))['commands']
    curves=[]; worst=0
    for c in d[1:]:
        if c['command']=='sketch.spline.fit_point':
            P=np.array(c['params']['points']); cp,kn,e=fit(P,nc); worst=max(worst,e); curves.append(e)
    print(nc,"worst err (half-scale mm)",round(worst,3),"median",round(float(np.median(curves)),3))
