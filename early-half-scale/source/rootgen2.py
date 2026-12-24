import sys, pickle, json, numpy as np; sys.path.insert(0,'.')
import rootgen as RG
from rootfillet import A, iLE, uTE, uLE, c, contour, dense, circ, xsLE, xsTE
R_TOP,R_BOT,R_LE,R_TE=6.0,4.0,5.0,6.0
xb=RG.xb; topf=RG.topf
SH=np.linspace(0,6,7)
def solve(C,z0,r,up):
    s=1 if up else -1; cz=z0+s*r
    def dist(xc): return np.min(np.hypot(C[:,0]-xc,C[:,1]-cz))
    xs=np.linspace(120,0,240); d=np.array([dist(x) for x in xs]); k=np.argmax(d<r)
    if k==0: return None
    a,b=xs[k-1],xs[k]
    for _ in range(30):
        m=(a+b)/2
        if dist(m)>=r: a=m
        else: b=m
    xc=a; i=np.argmin(np.hypot(C[:,0]-xc,C[:,1]-cz)); return (C[i,0],xc)
fr=(A[:,0]-uTE)/c
sm=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
wL=sm((fr-0.85)/0.15); wT=sm((0.15-fr)/0.15)
cache={}
def table(k):
    if k in cache: return cache[k]
    u,v=A[k]; up=k<iLE; r=R_TOP if up else R_BOT; out=[]
    for s in SH:
        uu=u+s*wL[k]-s*wT[k] if True else u
        out.append(solve(dense(contour(uu),2000),v,r,up))
    cache[k]=out; return out
def wO(k):            # weight of original-shoulder top
    if k>=iLE: return 0.0
    return float(sm((k-10)/4)*sm((32-k)/4))
def section_final(x):
    eL=circ(x,xsLE,R_LE); eT=circ(x,xsTE,R_TE)
    P=A.copy(); P[:,0]=A[:,0]+eL*wL-eT*wT
    for k in range(len(A)):
        if k==iLE: continue
        u,v=A[k]; up=k<iLE; r=R_TOP if up else R_BOT; sgn=1 if up else -1
        s=eL*wL[k]+eT*wT[k]; sh=eL if wL[k]>0 else eT
        tb=table(k); j=min(int(round(sh)),6)
        z_rb=v
        if tb[j] is not None:
            xt,xc=tb[j]; xx=max(x,xt)
            if xx<xc: z_rb=v+sgn*(r-np.sqrt(max(r*r-(xc-xx)**2,0)))
        if up:
            w=wO(k); z_o=np.interp(x,xb,topf[k])
            P[k,1]=w*z_o+(1-w)*z_rb
        else: P[k,1]=z_rb
    return P
if __name__=="__main__":
    import time; t=time.time()
    for k in range(len(A)):
        if k!=iLE: table(k)
    pickle.dump(cache,open('rt2cache.pkl','wb')); print("tables",round(time.time()-t,1),"s")
    xs=[35.0]+list(np.round(np.arange(44,82.0,1.0),3)); bad=0
    for x in xs:
        P=section_final(x); upc=P[:iLE+1]; lo=P[iLE:]
        if np.any(np.diff(upc[:,0])<=0) or np.any(np.diff(lo[:,0])>=0): print("u reversal",x); bad+=1
        o1=np.argsort(upc[:,0]); o2=np.argsort(lo[:,0]); uu=np.linspace(P[:,0].min()+0.3,P[:,0].max()-0.3,300)
        th=np.interp(uu,upc[o1,0],upc[o1,1])-np.interp(uu,lo[o2,0],lo[o2,1])
        if th.min()<0.05: print("thin",x,th.min()); bad+=1
    print("bad",bad)
