exec(open('rails.py').read().split('if __name__')[0])
def fitrail2(P,nc,inner,k=3):
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; t=s/s[-1]
    kn=np.r_[[0]*(k+1),inner,[1]*(k+1)]
    B=BSpline.design_matrix(np.clip(t,0,1-1e-12),kn,k).toarray()
    nc=len(kn)-k-1; C=np.zeros((nc,3)); C[0]=P[0]; C[-1]=P[-1]; fr=list(range(1,nc-1))
    for d in range(3): C[fr,d]=np.linalg.lstsq(B[:,fr],P[:,d]-B[:,[0,-1]]@C[[0,-1],d],rcond=None)[0]
    return C,kn,t
def rev(C,kn):
    b=BSpline(kn,C,3); u=np.linspace(0,1,4000); d1=b.derivative(1)(u); d2=b.derivative(2)(u); out=[]
    for j in (1,2):
        kap=d1[:,0]*d2[:,j]-d1[:,j]*d2[:,0]; sg=np.sign(kap[np.abs(kap)>1e-3*np.abs(kap).max()]); out.append(int((np.diff(sg)!=0).sum()))
    return out
def at_x(C,kn,X):
    b=BSpline(kn,C,3); u=np.linspace(0,1,8001); Q=b(u); f=Q[:,0]-X
    i=np.where(np.sign(f[:-1])!=np.sign(f[1:]))[0]
    if abs(f[0])<1e-9: return Q[0]
    if abs(f[-1])<1e-9: return Q[-1]
    if len(i)!=1: return np.array([X,1e3,1e3])
    return b(brentq(lambda v:b(v)[0]-X,u[i[0]],u[i[0]+1]))
def dev(C,kn,P): return [round(float(np.linalg.norm(at_x(C,kn,p[0])[1:]-p[1:])),2) for p in P]
if __name__=="__main__":
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(LE3,axis=0),axis=1))]; tL=s/s[-1]
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(TE3,axis=0),axis=1))]; tT=s/s[-1]
    print("LE param at stations",np.round(tL,3).tolist()); print("TE param",np.round(tT,3).tolist())
    for nm,P,t in (("LE",LE3,tL),("TE",TE3,tT)):
        t11=t[11]; t12=t[12]   # W11, W12
        for inner in ([t[9]],[t[9],t11],[t[8],t11,t12],[t[9],t11,(t12+t[13])/2],[0.45,t[9],t11,t12]):
            C,kn,_=fitrail2(P,0,np.array(inner)); d=dev(C,kn,P)
            print(nm,"knots",np.round(inner,3).tolist(),"cp",len(C),"reversals plan/side",rev(C,kn),"max dev inner %.2f tip %.2f"%(max(d[:10]),max(d[10:])))
