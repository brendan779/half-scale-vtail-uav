import sys, pickle, json, numpy as np; sys.path.insert(0,'.')
from rootfillet import *
xb,tops=pickle.load(open('roottop.pkl','rb'))
R_LE,R_TE=5.0,6.0
topf={}
ks=sorted(tops)
Bm={};Om={};Fm={}
for k in ks:
    O,F=tops[k]; Oref=O[xb>=80].mean(); Bm[k]=np.maximum(0,O-Oref); Om[k]=O; Fm[k]=F
# smooth bump along chord
Bs={}
for k in ks:
    w=[];acc=0
    for j,wt in zip(range(k-2,k+3),[1,2,3,2,1]):
        if 0<=j<=ks[-1] and abs(j-iLE)>=abs(k-iLE)-10: acc=acc+wt*Bm[j]; w.append(wt)
    Bs[k]=acc/sum(w)
xdk={}
for k in ks:
    O,F=Om[k],Fm[k]; xd=None
    for i in range(len(xb)-1,-1,-1):
        if Bs[k][i]>0.3 and O[i]-F[i]<=1.0: xd=xb[i]; break
    xdk[k]=xd
vals=np.array([xdk[k] if xdk[k] is not None else np.nan for k in ks])
g=~np.isnan(vals); vs=np.interp(np.arange(len(ks)),np.arange(len(ks))[g],vals[g])
vs=np.convolve(np.pad(vs,3,mode='edge'),np.ones(7)/7,'valid')
for k,xd in zip(ks,vs):
    v=A[k,1]; T=v+Bs[k]
    Td=np.interp(xd,xb,T)
    T=np.where(xb<xd,np.maximum(v,Td-2.0*(xd-xb)),T)
    topf[k]=T
def section2(x):
    P=section_at(x)                       # lower fillets + plan fillets (top fillet from rolling ball replaced below)
    for k in range(iLE+1):
        P[k,1]=np.interp(x,xb,topf[k]) if x>=xb[0] else topf[k][0]
    # LE point shared: keep as top value; ensure lower side not above upper
    return P
# re-define plan fillets with larger radii
import rootfillet as rf
rf.R_LE, rf.R_TE = R_LE, R_TE
def section_at_plan(x):
    P=A.copy()
    for k,(u,v) in enumerate(A):
        if k<=iLE or pre[k] is None or pre[k][1] is None: continue
        upper,(xt,xc,zt)=pre[k]; r=R_BOT; xx=max(x,xt)
        if xx<xc: P[k,1]=v-(r-np.sqrt(max(r*r-(xc-xx)**2,0)))
    for k in range(iLE+1): P[k,1]=np.interp(x,xb,topf[k]) if x>=xb[0] else topf[k][0]
    eL=circ(x,xsLE,R_LE); eT=circ(x,xsTE,R_TE)
    fr=(A[:,0]-uTE)/c
    sm=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
    wL=sm((fr-0.85)/0.15); wT=sm((0.15-fr)/0.15)
    P[:,0]=A[:,0]+eL*wL-eT*wT
    return P
if __name__=="__main__":
    xs=list(np.round(np.arange(44,82.0,1.0),3))+[0.0,20.0,35.0]
    xs=sorted(set(xs))
    rr=lambda a:[[round(float(q),4) for q in p] for p in a]
    bad=0
    secs=[]
    for x in xs:
        P=section_at_plan(x)
        # sanity: thickness positive
        up=P[:iLE+1]; lo=P[iLE:]
        o1=np.argsort(up[:,0]); o2=np.argsort(lo[:,0]); uu=np.linspace(P[:,0].min()+0.5,P[:,0].max()-0.5,200)
        th=np.interp(uu,up[o1,0],up[o1,1])-np.interp(uu,lo[o2,0],lo[o2,1])
        if th.min()<0.05: bad+=1; print("thin/neg at x",x,th.min())
        if np.any(np.diff(up[:,0])<=0) or np.any(np.diff(lo[:,0])>=0): print("u reversal at",x)
        secs.append((x,P))
    pickle.dump(secs,open('rootsecs.pkl','wb')); print("sections",len(xs),"bad",bad)
