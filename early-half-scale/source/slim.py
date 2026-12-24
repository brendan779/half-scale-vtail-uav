import pickle,numpy as np,sys; sys.path.insert(0,'.')
from scipy.interpolate import CubicSpline
from bsfit import fit
S=pickle.load(open('fuse7h.pkl','rb'))
def rs(P,n):
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; t=np.linspace(0,s[-1],n)
    return np.c_[np.interp(t,s,P[:,0]),np.interp(t,s,P[:,1])]
N=61
Y=np.array([s[0] for s in S],float)
U=np.array([rs(u,N) for _,u,l in S]); L=np.array([rs(l,N) for _,u,l in S])
A=np.concatenate([U,L],axis=1)              # (40, 2N, 2) half-scale
def err(keep):
    keep=sorted(keep,key=lambda i:-Y[i]); ys=-Y[keep]
    cs=CubicSpline(ys,A[keep],axis=0); P=cs(-Y)
    return np.abs(P-A).max(axis=(1,2))
keep={0,len(S)-1}
while True:
    e=err(keep); e[list(keep)]=0; i=int(e.argmax())
    if e[i]<0.35: break
    keep.add(i)
keep=sorted(keep)
print(len(keep),"stations, Y full:",[int(Y[i]) for i in keep]," max err half-mm",err(keep).max().round(3))
for nc in (6,7,8,9,10,12):
    w=max(max(fit(u,nc)[2],fit(l,nc)[2]) for _,u,l in [S[i] for i in keep]); print("cp",nc,"fit err half-mm",round(w,3))
pickle.dump(keep,open('slim_keep.pkl','wb'))
