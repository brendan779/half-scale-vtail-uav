exec(open('wfair.py').read().split('print("corrections')[0].replace('print("quad','pass #').replace('print("coord','pass #'))
from scipy.interpolate import BSpline
from scipy.optimize import brentq
# target 3D points (world X,Y,Z) of LE and TE at all 15 original stations
LE3=np.array([[x,a[0],a[1]] for x,a in zip(spanA,LA)]); TE3=np.array([[x,a[2],a[3]] for x,a in zip(spanA,LA)])
def fitrail(P,nc,k=3):
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; t=s/s[-1]
    kn=np.r_[[0]*(k+1),np.linspace(0,1,nc-k+1)[1:-1],[1]*(k+1)]
    B=BSpline.design_matrix(np.clip(t,0,1-1e-12),kn,k).toarray()
    C=np.zeros((nc,3)); C[0]=P[0]; C[-1]=P[-1]; fr=list(range(1,nc-1))
    for d in range(3): C[fr,d]=np.linalg.lstsq(B[:,fr],P[:,d]-B[:,[0,-1]]@C[[0,-1],d],rcond=None)[0]
    return C,kn
def at_x(C,kn,X):
    b=BSpline(kn,C,3); f=lambda u: b(u)[0]-X; return b(brentq(f,0,1))
def check(C,kn,P,name):
    b=BSpline(kn,C,3); u=np.linspace(0,1,2000); Q=b(u)
    res=[np.linalg.norm(at_x(C,kn,p[0])[1:]-p[1:]) for p in P]
    # planform/height curvature reversals along X
    d1=b.derivative(1)(u); d2=b.derivative(2)(u)
    out=[]
    for j,nm in ((1,'plan'),(2,'height')):
        dy=d1[:,j]/d1[:,0]; dd=np.gradient(dy,Q[:,0]); sg=np.sign(dd[np.abs(dd)>1e-6]); out.append(int((np.diff(sg)!=0).sum()))
    print(name,"cp",len(C),"max dev from stations %.2f"%max(res),"devs",np.round(res,2).tolist(),"curv reversals plan/height",out, "monotone X", bool(np.all(np.diff(Q[:,0])<0)))
if __name__=="__main__":
    for nc in (6,7,8):
        C,kn=fitrail(LE3,nc); check(C,kn,LE3,"LE")
        C,kn=fitrail(TE3,nc); check(C,kn,TE3,"TE")
