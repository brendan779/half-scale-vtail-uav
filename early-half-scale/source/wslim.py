import json,numpy as np
from scipy.interpolate import make_interp_spline, CubicSpline
from scipy.spatial import cKDTree
T="/private/var/folders/jb/hrn_pf9j6fs1m5m1_z5wjkkc0000gn/T/solidcraft-mcp-92800-91c5a08/"
c=json.load(open(T+'tl.json'))['commands']
def secs(prefix):
    out=[]
    for x in c:
        f=x['params']['feature']
        if f.get('type')=='sketch' and f['name'].startswith(prefix) and f['name'][len(prefix):].isdigit():
            s=f['sketch']; s=json.loads(s) if isinstance(s,str) else s
            P={p['id']:p['pos'] for p in s['points']}
            sp=[cv for cv in s['curves'] if cv['type']=='spline'][0]
            pts=np.array([P[f"p{i}" if isinstance(i,int) else i] for i in sp['pts']],float)
            off=float(f['plane']['distance'].split()[0])
            out.append((f['name'],off,f['plane']['base']['name'],pts))
    return out
def interp(P,n=2000):
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    return make_interp_spline(s/s[-1],P,k=3)(np.linspace(0,1,n))
def resample(P,n):
    D=interp(P,4000); te=(D[0]+D[-1])/2; iL=int(np.argmax(np.hypot(*(D-te).T)))
    def side(Q,n):
        d1=np.gradient(Q,axis=0); d2=np.gradient(d1,axis=0); sp=np.hypot(*d1.T)
        kap=np.abs(d1[:,0]*d2[:,1]-d1[:,1]*d2[:,0])/(sp**3+1e-12)
        L=np.r_[0,np.cumsum(sp[1:])]; w=np.sqrt(kap*L[-1])+1.0
        c=np.r_[0,np.cumsum((w[1:]+w[:-1])/2*np.diff(L))]; c/=c[-1]
        t=np.interp(np.linspace(0,1,n),c,np.arange(len(Q)))
        return np.c_[np.interp(t,np.arange(len(Q)),Q[:,0]),np.interp(t,np.arange(len(Q)),Q[:,1])]
    a=side(D[:iL+1],n); b=side(D[iL:],n); return np.r_[a,b[1:]]
def fiterr(P,Q):
    return cKDTree(interp(Q,3000)).query(interp(P,3000))[0].max()
def select(S,n,tol,must):
    R=np.array([resample(p,n) for *_,p in S]); z=np.array([o for _,o,_,_ in S])
    keep=set(must)
    while True:
        k=sorted(keep,key=lambda i:z[i]); cs=CubicSpline(z[k],R[k],axis=0) if len(k)>2 else None
        e=np.array([0 if i in keep else np.abs((cs(z[i]) if cs else R[k[0]]+(R[k[1]]-R[k[0]])*(z[i]-z[k[0]])/(z[k[1]]-z[k[0]]))-R[i]).max() for i in range(len(S))])
        i=int(e.argmax())
        if e[i]<tol: return sorted(keep),e
        keep.add(i)
if __name__=="__main__":
    W=secs("W"); V=secs("VF")
    print("wing",[(n,o,len(p)) for n,o,_,p in W][:3], "vtail",[(n,o) for n,o,_,_ in V])
    for n in (11,13,15,17):
        print("pts/side",n,"total",2*n-1,"wing worst",round(max(fiterr(p,resample(p,n)) for *_,p in W),3),"vtail worst",round(max(fiterr(p,resample(p,n)) for *_,p in V),3))
    for tol in (0.1,0.2,0.4):
        kw,_=select(W,15,tol,[0,len(W)-1]); kf,_=select(V[:9],15,tol,[0,8]); km,_=select(V[8:],15,tol,[0,len(V)-9])
        print("tol",tol,"wing",[W[i][0] for i in kw],"| flare",[V[i][0] for i in kf],"| vtail",[V[8+i][0] for i in km])
