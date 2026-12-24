import pickle, json, numpy as np, sys
sys.path.insert(0,'.')
from scipy.interpolate import UnivariateSpline
from bsfit import fit
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
T="/private/var/folders/jb/hrn_pf9j6fs1m5m1_z5wjkkc0000gn/T/solidcraft-mcp-30953-371f6f58/"
out=pickle.load(open('fuse2.pkl','rb'))
det={Yv:L[i] for Yv,L,i in out}
exec(open('gen2.py').read().split("W=D['wing']")[0])
A=norm_airfoil(D['wing'][0]['pts'])*2
iL=np.argmax(A[:,0]); up=A[:iL+1]; lo=A[iL:]; up=up[np.argsort(up[:,0])]; lo=lo[np.argsort(lo[:,0])]
YLE,YTE=A[iL,0],A[:,0].min()
cam=lambda Y:(np.interp(Y,up[:,0],up[:,1])+np.interp(Y,lo[:,0],lo[:,1]))/2
# chine control points (Y,Z), full scale
pts=[(Y,det[Y][1]) for Y in det if Y>=250]
pts+=[(YLE,A[iL,1])]+[(Y,cam(Y)) for Y in np.linspace(YLE-20,YTE+20,10)]+[(YTE,cam(YTE+0.5))]
pts+=[(Y,det[Y][1]) for Y in det if -1140<=Y<=-350 and Y!=-1100]
pts=np.array(sorted(pts)); 
w=np.ones(len(pts)); w[(pts[:,0]<=YLE)&(pts[:,0]>=YTE)]=3
sp=UnivariateSpline(pts[:,0],pts[:,1],w=w,s=len(pts)*0.8,k=3)
def split(L,zt):
    n=len(L); best=None
    for k in range(n):
        a,b=L[k],L[(k+1)%n]
        if (a[1]-zt)*(b[1]-zt)<=0 and a[1]!=b[1] and (a[0]+b[0])>0:
            t=(zt-a[1])/(b[1]-a[1]); p=a+(b-a)*t
            if best is None or p[0]>best[1][0]: best=(k,p)
    k,p=best; L2=np.vstack([L[:k+1],p,L[k+1:]]); return L2,k+1
def resample(P,n):
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; t=np.linspace(0,1,n)
    return np.c_[np.interp(t*s[-1],s,P[:,0]),np.interp(t*s[-1],s,P[:,1])]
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
secs=[]; chine=[]
for Yv,L,i0 in out:
    zt=float(sp(Yv)) if Yv<699 else det[699][1]
    if Yv>=699: L2,i=L,i0
    else: L2,i=split(L,zt)
    u,l=halves(L2,i)
    if u[:,1].mean()<l[:,1].mean(): u,l=l,u
    m=26 if Yv>=690 else 50
    u=resample(u,m); l=resample(l,m); u[-1,0]=0; l[-1,0]=0
    upper=np.vstack([u,u[-2::-1]*[-1,1]]); lower=np.vstack([l*[-1,1],l[-2::-1]])
    secs.append((Yv,upper*0.5,lower*0.5)); chine.append((Yv,*L2[i]))
chine=np.array(chine)
pickle.dump(secs,open('fuse4h.pkl','wb')); np.save('chine4.npy',chine)
fig,ax=plt.subplots(2,1,figsize=(16,8))
c0=np.array([(Y,*det[Y]) for Y in sorted(det)])
ax[0].plot(c0[:,0],c0[:,2],'rx',label='raw detections'); ax[0].plot(chine[:,0],chine[:,2],'b.-',label='new chine Z'); ax[0].axvspan(YTE,YLE,alpha=.15); ax[0].legend()
ax[1].plot(c0[:,0],c0[:,1],'rx'); ax[1].plot(chine[:,0],chine[:,1],'b.-'); ax[1].set_ylabel('X')
plt.savefig('d_chine4.png',dpi=60)
print(chine.round(1).tolist())
