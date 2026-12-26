exec(open('rails2.py').read().rsplit('if __name__=="__main__":',1)[0])
from scipy.optimize import minimize
KN6=np.r_[[0]*4,1/3,2/3,[1]*4]
def build(P,x):
    inn=P[:10]; c=inn.mean(0); d=np.linalg.svd(inn-c)[2][0]; d=d if d[0]<0 else -d
    P0=P[0]; L=lambda s: c+d*((P0-c)@d+s)
    f1,f2,f3=np.cumsum(np.abs(x[:3]))
    C=np.array([P0,L(f1),L(f2),L(f3),x[3:6],P[-1]]); return C
def cost(x,P):
    C=build(P,x); e=0
    for p in P[6:-1]:
        q=at_x(C,KN6,p[0]); e+=np.sum((q[1:]-p[1:])**2)
    return e
def design(P):
    inn=P[:10]; span_len=np.linalg.norm(P[9]-P[0])
    x0=np.r_[span_len*0.35,span_len*0.35,span_len*0.3, P[-1]+np.r_[-5,(P[11]-P[-1])[1]*1.2,-(P[-1][2]-P[11][2])*0.5]]
    r=minimize(cost,x0,args=(P,),method='Nelder-Mead',options={'maxiter':6000,'xatol':1e-3,'fatol':1e-4})
    return build(P,r.x)
if __name__=="__main__":
    out={}
    for nm,P in (("LE",LE3),("TE",TE3)):
        C=design(P); d=dev(C,KN6,P); out[nm]=C
        print(nm,"reversals plan/side",rev(C,KN6),"dev inner max %.2f, tip devs"%max(d[:10]),d[9:]); print("  CPs",np.round(C,2).tolist())
    np.save('railsC.npy',np.array([out["LE"],out["TE"]]))
