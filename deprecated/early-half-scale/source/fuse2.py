import sys, json; sys.path.insert(0,'.')
from sec import *
from scipy.spatial import ConvexHull
from scipy.interpolate import UnivariateSpline, CubicSpline
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D=json.load(open('sections.json'))
FU=[0,18,25,62,134,137,145,146,240,258]
# ---------- keel ----------
M=np.load('mid.npy'); y=M[:,1]; z=M[:,2]
bins=np.arange(-1150,702,2.0); ky=[];kz=[]
gaps=[(588,634),(316,434),(-200,190),(-820,-790),(-1000,-930)]
for b in bins:
    s=(y>=b-1)&(y<b+1)&(z<0)
    if s.sum() and not any(a<=b<=c for a,c in gaps): ky.append(b); kz.append(z[s].min())
ky=np.array(ky); kz=np.array(kz)
ky=np.r_[ky,701.0]; kz=np.r_[kz,0.0]
keel=UnivariateSpline(ky,kz,s=len(ky)*0.3**2,k=3)
# ---------- stub airfoil at root (full scale) ----------
R=np.array(D['wing'][0]['pts'])*2   # (Y,Z) TE-up -> LE -> TE-low
iLE=np.argmax(R[:,0]); up=R[:iLE+1][::-1]; lo=R[iLE:]
up=up[np.argsort(up[:,0])]; lo=lo[np.argsort(lo[:,0])]
stubY=(R[:,0].min(),R[:,0].max())
def stub_zr(Y):
    return np.interp(Y,lo[:,0],lo[:,1]), np.interp(Y,up[:,0],up[:,1])
def turn(L,w):
    n=len(L); a=np.zeros(n)
    for i in range(n):
        p=L[i]; q=L[(i-w)%n]; r=L[(i+w)%n]; v1=p-q; v2=r-p
        a[i]=np.degrees(abs(np.arctan2(v1[0]*v2[1]-v1[1]*v2[0], v1@v2)))
    return a
def resample(P,n):
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; t=np.linspace(0,s[-1],n)
    return np.c_[np.interp(t,s,P[:,0]),np.interp(t,s,P[:,1])]
FY=[699,695,690,680,665,650,625,600,575,550,500,450,400,350,300,250,200,150,100,50,0,-50,-100,-150,-200,-250,-300,-350,-400,-500,-600,-700,-780,-830,-900,-950,-1000,-1050,-1100,-1140]
out=[]; info=[]
for Yv in FY:
    P=np.vstack([p for _,p in section(FU,'y',Yv,0.1)])[:,[0,2]]
    low=P[P[:,1]<60]; W=np.abs(low[:,0]).max()+0.5 if len(low) else 1e9
    P=P[np.abs(P[:,0])<=W]
    kz_=float(keel(Yv)); P=P[P[:,1]>=kz_-0.3]
    if stubY[0]-5<Yv<stubY[1]+5:
        zl,zu=stub_zr(Yv); P=P[~((np.abs(P[:,0])>95)&(P[:,1]>zl-2)&(P[:,1]<zu+2))]
    P=np.vstack([P,np.c_[P[:,0],P[:,1]]]); P=np.vstack([P,np.c_[-P[:,0],P[:,1]]])  # symmetrise
    h=ConvexHull(P); L=P[h.vertices]; L=np.vstack([L,L[:1]])
    L=resample(L,1200)[:-1]
    # chine: right side (X>0), max turning angle away from top/bottom
    zmin,zmax=L[:,1].min(),L[:,1].max(); hgt=zmax-zmin
    a=turn(L,max(2,int(len(L)*0.004)))
    cand=(L[:,0]>0.3*np.abs(L[:,0]).max())&(L[:,1]>zmin+0.12*hgt)&(L[:,1]<zmax-0.05*hgt)
    i=np.where(cand)[0][np.argmax(a[cand])]
    info.append((Yv,L[i,0],L[i,1],a[i]))
    out.append((Yv,L,i))
json.dump({"keel":[ky.tolist(),kz.tolist()]},open('keel.json','w'))
import pickle; pickle.dump(out,open('fuse2.pkl','wb'))
for r in info: print("Y %6.0f chine X %7.1f Z %7.1f angle %5.1f"%r)
fig,axs=plt.subplots(2,1,figsize=(26,14))
yy=np.linspace(-1150,701,800); axs[0].plot(M[:,1],M[:,2],'k.',ms=.5); axs[0].plot(yy,keel(yy),'r-'); axs[0].set_aspect('equal'); axs[0].set_ylim(-100,170)
I=np.array(info); axs[0].plot(I[:,0],I[:,2],'bo-'); axs[0].set_title('midplane, keel (red), chine Z (blue)')
axs[1].plot(I[:,0],I[:,3],'go-'); axs[1].set_title('chine corner angle (deg)'); axs[1].grid()
plt.tight_layout(); plt.savefig('d_chinepath.png',dpi=45)
