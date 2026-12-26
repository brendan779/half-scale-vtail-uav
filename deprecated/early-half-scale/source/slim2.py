import pickle,numpy as np
from scipy.interpolate import CubicSpline, BSpline
exec(open('slim.py').read().split("keep={0")[0].replace("from bsfit import fit",""))
def bfit(P,nc,k=3):
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; t=s/s[-1]
    kn=np.r_[[0]*(k+1),np.linspace(0,1,nc-k+1)[1:-1],[1]*(k+1)]
    B=BSpline.design_matrix(np.clip(t,0,1-1e-12),kn,k).toarray()
    # constraints: c0=P0, c[-1]=P[-1], c[-2].z=P[-1].z (horizontal tangent at centreline)
    cx=np.zeros(nc); cz=np.zeros(nc); cx[0],cz[0]=P[0]; cx[-1],cz[-1]=P[-1]
    fx=list(range(1,nc-1)); fz=list(range(1,nc-2)); cz[-2]=P[-1,1]
    rx=P[:,0]-B[:,[0,-1]]@cx[[0,-1]]; cx[fx]=np.linalg.lstsq(B[:,fx],rx,rcond=None)[0]
    rz=P[:,1]-B[:,[0,-2,-1]]@cz[[0,-2,-1]]; cz[fz]=np.linalg.lstsq(B[:,fz],rz,rcond=None)[0]
    c=np.c_[cx,cz]; Q=BSpline(kn,c,k)(np.linspace(0,1,400))
    from scipy.spatial import cKDTree
    return c,kn,cKDTree(Q).query(P)[0].max()
halves=[]
for Yv,u,l in S:
    m=(len(u)+1)//2; halves.append((u[:m], l[m-1:][::-1]))   # both: chine -> centreline (right side)
for nc in (5,6,7,8):
    e=[max(bfit(a,nc)[2],bfit(b,nc)[2]) for a,b in halves]; print("cp/half",nc,"worst",round(max(e),2),"median",round(float(np.median(e)),3),"worst at Y",int(Y[int(np.argmax(e))]))
for tol in (0.5,0.75,1.0):
    keep={0,len(S)-1}
    while True:
        e=err(keep); e[list(keep)]=0; i=int(e.argmax())
        if e[i]<tol: break
        keep.add(i)
    print("tol",tol,len(keep),[int(Y[i]) for i in sorted(keep)])
