import numpy as np
exec(open('slim2.py').read().split("halves=[]")[0])
from scipy.spatial import cKDTree
halves=[]
for Yv,u,l in S:
    m=(len(u)+1)//2; halves.append((u[:m], l[m-1:][::-1]))
def curvknots(curves,nc,k=3,a=0.6):
    # average curvature density over stations -> knot positions equalising (curvature^a)
    g=np.linspace(0,1,201); dens=np.zeros(201)
    for P in curves:
        P=rs(P,201); d1=np.gradient(P,axis=0); d2=np.gradient(d1,axis=0)
        kap=np.abs(d1[:,0]*d2[:,1]-d1[:,1]*d2[:,0])/(np.hypot(*d1.T)**3+1e-9)
        dens+=kap/ (kap.mean()+1e-9)
    dens=(dens/len(curves))**a+0.3; c=np.r_[0,np.cumsum((dens[1:]+dens[:-1])/2)]; c/=c[-1]
    inner=np.interp(np.linspace(0,1,nc-k+1)[1:-1],c,g)
    return np.r_[[0]*(k+1),inner,[1]*(k+1)]
def bfit2(P,kn,k=3):
    nc=len(kn)-k-1
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; t=s/s[-1]
    B=BSpline.design_matrix(np.clip(t,0,1-1e-12),kn,k).toarray()
    cx=np.zeros(nc); cz=np.zeros(nc); cx[0],cz[0]=P[0]; cx[-1],cz[-1]=P[-1]; cz[-2]=P[-1,1]
    fx=list(range(1,nc-1)); fz=list(range(1,nc-2))
    cx[fx]=np.linalg.lstsq(B[:,fx],P[:,0]-B[:,[0,-1]]@cx[[0,-1]],rcond=None)[0]
    cz[fz]=np.linalg.lstsq(B[:,fz],P[:,1]-B[:,[0,-2,-1]]@cz[[0,-2,-1]],rcond=None)[0]
    c=np.c_[cx,cz]; Q=BSpline(kn,c,k)(np.linspace(0,1,600)); return c,cKDTree(Q).query(P)[0].max()
for nc in (6,7,8,9):
    ku=curvknots([h[0] for h in halves],nc); kl=curvknots([h[1] for h in halves],nc)
    e=[max(bfit2(a,ku)[1],bfit2(b,kl)[1]) for a,b in halves]
    print("cp/half",nc,"worst",round(max(e),2),"median",round(float(np.median(e)),3),"worst Y",int(Y[int(np.argmax(e))]))
