exec(open('wslim4.py').read().split('for n in (12')[0])
from scipy.interpolate import UnivariateSpline
kW=["W00","W02","W04","W06","W08","W09","W10","W11","W12","W13","W14"]
S=[s for s in W if s[0] in kW]; span=np.array([s[1] for s in S])
SA=W; spanA=np.array([s[1] for s in SA])
def lete(p):
    D=interp(p,6000); te=(p[0]+p[-1])/2; iL=int(np.argmax(np.hypot(*(D-te).T))); return D[iL],te
LT=np.array([np.r_[lete(p)[0],lete(p)[1]] for *_,p in S])   # LEy LEz TEy TEz
LA=np.array([np.r_[lete(p)[0],lete(p)[1]] for *_,p in SA])
o=np.argsort(spanA); xs=spanA[o]; w=np.where(np.abs(xs)>=940,8.0,1.0)
F=np.zeros_like(LT)
for j in range(4):
    sp=UnivariateSpline(xs,LA[o,j],w=w,k=3,s=len(xs)*0.3**2); F[:,j]=sp(span)
    print("coord",j,"resid all",np.round(sp(spanA)-LA[:,j],2).tolist())
inn=np.abs(spanA)<=915; ik=np.abs(span)<=915
for j in range(4):
    q=np.polyfit(spanA[inn],LA[inn,j],2); F[ik,j]=np.polyval(q,span[ik])
    print("quad coord",j,"max resid on all inner stations %.2f"%np.abs(np.polyval(q,spanA[inn])-LA[inn,j]).max())
print("corrections (LEy LEz TEy TEz):"); 
for s,a,b in zip(S,LT,F): print(s[0],(b-a).round(2))
def cosres(P,n):
    D=interp(P,6000); te=(D[0]+D[-1])/2; iL=int(np.argmax(np.hypot(*(D-te).T)))
    g=(1-np.cos(np.linspace(0,np.pi,n)))/2
    def side(Q):
        s=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))]; t=g*s[-1]
        return np.c_[np.interp(t,s,Q[:,0]),np.interp(t,s,Q[:,1])]
    up=side(D[:iL+1][::-1])[::-1]; lo=side(D[iL:]); return np.r_[up,lo[1:]]
for n in (13,15,17): print("cos pts/side",n,"worst fit",round(max(fiterr(p,cosres(p,n)) for *_,p in S),3))
def fair(p,a,b):
    L0,T0=a[:2],a[2:]; L1,T1=b[:2],b[2:]
    z0=complex(*(T0-L0)); z1=complex(*(T1-L1)); m=z1/z0
    q=(p[:,0]-L0[0])+1j*(p[:,1]-L0[1]); q=q*m
    return np.c_[q.real+L1[0],q.imag+L1[1]]
FAIRED={s[0]:fair(s[3],a,b) for s,a,b in zip(S,LT,F)}
if __name__=="__main__":
    r=lambda a:[[round(float(x),4),round(float(y),4)] for x,y in a]
    cmds=[{"command":"timeline.delete","params":{"features":["Wing L tip","Wing R mirror","Wing L loft"]+kW}}]
    for name,off,_,p in S:
        Q=cosres(FAIRED[name],17)
        cmds+=[{"command":"sketch.create","params":{"plane":"YZ","offset":f"{off:.3f} mm","name":name}},
               {"command":"sketch.spline.fit_point","params":{"points":r(Q)}},
               {"command":"sketch.line","params":{"points":r([Q[-1],Q[0]])}},{"command":"sketch.finish","params":{}}]
    cmds+=[{"command":"solid.loft","params":{"sections":[{"sketch":k} for k in kW],"name":"Wing L loft","body_name":"Wing L"}},
     {"command":"solid.loft","params":{"sections":[{"sketch":"W14"},{"sketch":"Wing tip point","point":"p1"}],"name":"Wing L tip","operation":"join","targets":["Wing L"]}},
     {"command":"solid.mirror","params":{"bodies":["Wing L"],"plane":"YZ","body_name":"Wing R","name":"Wing R mirror"}},
     {"command":"measure","params":{"summary":True}}]
    json.dump({"commands":cmds},open(T+"wfair.json","w")); print("cmds",len(cmds))
