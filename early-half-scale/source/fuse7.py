import pickle, json, numpy as np
from scipy.interpolate import UnivariateSpline, CubicSpline
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
out=pickle.load(open('fuse2.pkl','rb'))
FY=np.array([o[0] for o in out],float); det={Yv:L[i] for Yv,L,i in out}
WZ=lambda y: -340<y<140                      # wing zone (bridged data)
# ---- smooth chine
Yg=np.array(sorted(y for y in FY if not WZ(y))); Xg=np.array([det[y][0] for y in Yg]); Zg=np.array([det[y][1] for y in Yg])
w=np.ones(len(Yg)); w[Yg>=690]=5; w[Yg<=-900]=1.0
sX=UnivariateSpline(Yg,Xg,w=w,s=len(Yg)*0.8,k=4); sZ=UnivariateSpline(Yg,Zg,w=w,s=len(Yg)*0.8,k=4)
_ty=np.array([y for y in Yg if -1140<=y<=-780 and y!=-1100]); _tz=np.array([det[y][1] for y in _ty])
_pq=np.polyfit(_ty,_tz,2)
def chZ(y):
    if y>=699: return det[699][1]
    if y>-780: return float(sZ(y))
    if y>-880: t=(y+880)/100; return t*float(sZ(y))+(1-t)*float(np.polyval(_pq,y))
    return float(np.polyval(_pq,y))
# ---- split each hull at chine height, halves resampled
def split(L,zt):
    n=len(L); best=None
    for k in range(n):
        a,b=L[k],L[(k+1)%n]
        if (a[1]-zt)*(b[1]-zt)<=0 and a[1]!=b[1] and (a[0]+b[0])>0:
            t=(zt-a[1])/(b[1]-a[1]); p=a+(b-a)*t
            if best is None or p[0]>best[1][0]: best=(k,p)
    k,p=best; return np.vstack([L[:k+1],p,L[k+1:]]),k+1
def halves(L,i):
    n=len(L)
    def walk(step):
        k=i; o=[L[k]]
        while True:
            k=(k+step)%n
            if L[k,0]<=0:
                a,b=L[(k-step)%n],L[k]; t=a[0]/(a[0]-b[0]); o.append(a+(b-a)*t); return np.array(o)
            o.append(L[k])
    return walk(1),walk(-1)
def rs(P,n):
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; t=np.linspace(0,s[-1],n)
    return np.c_[np.interp(t,s,P[:,0]),np.interp(t,s,P[:,1])]
M=50
UP={};LO={};TOP={};BOT={}
for Yv,L,i0 in out:
    if Yv>=699: L2,i=L,i0
    else: L2,i=split(L,chZ(Yv))
    u,l=halves(L2,i)
    if u[:,1].mean()<l[:,1].mean(): u,l=l,u
    UP[Yv]=rs(u,M); LO[Yv]=rs(l,M); UP[Yv][-1,0]=0; LO[Yv][-1,0]=0
    TOP[Yv]=UP[Yv][-1,1]; BOT[Yv]=LO[Yv][-1,1]
# ---- interpolate wing-zone (and leg cut-out lower halves) from clean stations
def fill(D,bad):
    ys=np.array(sorted(y for y in D if not bad(y) and y<699))
    arr=np.array([D[y] for y in ys])
    cs=CubicSpline(ys,arr,axis=0)
    for y in list(D):
        if bad(y): D[y]=cs(y)
fill(UP,WZ); fill(LO,lambda y: WZ(y) or y in (400,350))
# match genuine top centre (wing zone) with a correction fading to zero at the chine
for y in UP:
    if WZ(y):
        d=TOP[y]-UP[y][-1,1]; s=np.linspace(0,1,M); UP[y][:,1]+=d*s**2
    UP[y][-1,0]=0; LO[y][-1,0]=0
# ---- assemble
secs=[]; ch=[]
for Yv in FY:
    m=26 if Yv>=690 else M
    u=rs(UP[Yv],m); l=rs(LO[Yv],m); u[-1,0]=0; l[-1,0]=0; l[0]=u[0]
    upper=np.vstack([u,u[-2::-1]*[-1,1]]); lower=np.vstack([l*[-1,1],l[-2::-1]])
    secs.append((int(Yv),upper*0.5,lower*0.5)); ch.append((Yv,*u[0]))
pickle.dump(secs,open('fuse7h.pkl','wb')); ch=np.array(ch)
# ---- checks / plots
fig,ax=plt.subplots(3,1,figsize=(18,16))
ax[0].plot(Yg,Zg,'rx'); ax[0].plot(ch[:,0],ch[:,2],'b.-'); ax[0].axvspan(-340,140,alpha=.15); ax[0].grid(); ax[0].set_ylabel('chine Z')
ax[1].plot(Yg,Xg,'rx'); ax[1].plot(ch[:,0],ch[:,1],'b.-'); ax[1].axvspan(-340,140,alpha=.15); ax[1].grid(); ax[1].set_ylabel('chine X')
for k in range(0,M,5):
    ax[2].plot(FY,[UP[y][k,1] for y in FY],'-',lw=.8); ax[2].plot(FY,[UP[y][k,0] for y in FY],'--',lw=.8)
    ax[2].plot(FY,[LO[y][k,0] for y in FY],':',lw=.8)
ax[2].axvspan(-340,140,alpha=.15); ax[2].grid(); ax[2].set_title('longitudinal lines')
plt.tight_layout(); plt.savefig('d_chine7.png',dpi=55)
fig,axs=plt.subplots(1,2,figsize=(26,13))
for Yv,u,l in secs:
    if -450<=Yv<=300:
        for ax in axs: ax.plot(u[:,0]*2,u[:,1]*2,'-',lw=.8); ax.plot(l[:,0]*2,l[:,1]*2,'-',lw=.8)
axs[0].set_xlim(0,140); axs[1].set_xlim(95,140); axs[1].set_ylim(60,160)
for ax in axs: ax.set_aspect('equal'); ax.grid()
plt.savefig('d_wingzone7.png',dpi=50)
# chine curvature smoothness: 2nd differences of chine Z/X on the uniform-ish wing zone stations
z=ch[(ch[:,0]<=300)&(ch[:,0]>=-500)]
print(z.round(1).tolist())
