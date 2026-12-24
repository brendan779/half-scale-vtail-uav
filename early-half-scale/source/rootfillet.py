import pickle, json, numpy as np, sys
sys.path.insert(0,'.')
exec(open('gen2.py').read().split("W=D['wing']")[0])
T="/private/var/folders/jb/hrn_pf9j6fs1m5m1_z5wjkkc0000gn/T/solidcraft-mcp-30953-371f6f58/"
A=norm_airfoil(D['wing'][0]['pts'])            # half scale (u=Y, v=Z); 0..40 upper TE->LE, 40..80 lower LE->TE
iLE=int(np.argmax(A[:,0])); uTE=A[:,0].min(); uLE=A[iLE,0]; c=uLE-uTE
secs=pickle.load(open('fuse5h.pkl','rb'))      # (Y_full, upper, lower) half-scale (X,Z)
R_TOP,R_BOT,R_LE,R_TE=6.0,4.0,4.0,6.0          # half-scale radii (12, 8, 8, 12 mm full)
N=400
def rs(P,n):
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; t=np.linspace(0,s[-1],n)
    return np.c_[np.interp(t,s,P[:,0]),np.interp(t,s,P[:,1])]
cont=[]
for Y,U,L in secs:
    Ur=U[U[:,0]>=-1e-9]; Ur=Ur[np.argsort(-Ur[:,1]) if False else slice(None)]
    up=U[:len(U)//2+1][::-1]                     # top centre -> chineR
    lo=L[len(L)//2:]                              # bottom centre -> chineR
    C=np.vstack([up,lo[::-1]])                    # top centre -> chineR -> bottom centre (right side)
    cont.append((Y/2,rs(C,N)))
Ys=np.array([y for y,_ in cont]); order=np.argsort(Ys); Ys=Ys[order]; Cs=np.array([cont[i][1] for i in order])
def contour(yh):
    j=np.clip(np.searchsorted(Ys,yh),1,len(Ys)-1); t=(yh-Ys[j-1])/(Ys[j]-Ys[j-1]); t=np.clip(t,0,1)
    return (1-t)*Cs[j-1]+t*Cs[j]
def dense(C,n=3000): return rs(C,n)
def fillet(C,z0,r,up=True):
    """rolling ball between horizontal line z=z0 (wing surface) and contour C (right side). returns (x_t, xc, z_t) or None"""
    s=1 if up else -1; cz=z0+s*r
    def dist(xc): return np.min(np.hypot(C[:,0]-xc,C[:,1]-cz))
    # contour x at height cz
    lo,hi=0.0,120.0
    if dist(hi)<r: return None
    # find xc>contour with dist=r : search from far inward
    xs=np.linspace(hi,0,1200); d=np.array([dist(x) for x in xs])
    k=np.argmax(d<r)
    if k==0: return None
    a,b=xs[k-1],xs[k]
    for _ in range(40):
        m=(a+b)/2
        if dist(m)>=r: a=m
        else: b=m
    xc=a; i=np.argmin(np.hypot(C[:,0]-xc,C[:,1]-cz)); return C[i,0],xc,C[i,1]
def side_x(C,z):
    # outermost contour x at height z
    xs=[]
    for k in range(len(C)-1):
        a,b=C[k],C[k+1]
        if (a[1]-z)*(b[1]-z)<=0 and a[1]!=b[1]:
            t=(z-a[1])/(b[1]-a[1]); xs.append(a[0]+(b[0]-a[0])*t)
    return max(xs)
pre=[]
for k,(u,v) in enumerate(A):
    C=dense(contour(u))
    upper = k<iLE or (k==iLE and False)
    if k==iLE: pre.append(None); continue
    f=fillet(C,v,R_TOP if upper else R_BOT,up=upper)
    pre.append((upper,f))
CLE=dense(contour(uLE)); xsLE=side_x(CLE,A[iLE,1])
CTE=dense(contour(uTE)); xsTE=side_x(CTE,(A[0,1]+A[-1,1])/2)
def circ(x,xs,r):   # concave quarter circle growth toward the side xs; 0 at xs+r, r at xs (and r inside)
    d=np.clip(xs+r-x,0,r); return r-np.sqrt(np.maximum(r*r-d*d,0))
def section_at(x):
    P=A.copy()
    for k,(u,v) in enumerate(A):
        if pre[k] is None or pre[k][1] is None: continue
        upper,(xt,xc,zt)=pre[k]; r=R_TOP if upper else R_BOT; s=1 if upper else -1
        xx=max(x,xt)
        if xx<xc:
            z=v+s*(r-np.sqrt(max(r*r-(xc-xx)**2,0)))
            P[k,1]=z
    eL=circ(x,xsLE,R_LE); eT=circ(x,xsTE,R_TE)
    P[:,0]=A[:,0]+eL*(A[:,0]-uTE)/c-eT*(uLE-A[:,0])/c
    return P
if __name__=="__main__":
    xts=[p[1][0] for p in pre if p and p[1]]; xcs=[p[1][1] for p in pre if p and p[1]]
    print("tangent x range",min(xts),max(xts),"centre x range",min(xcs),max(xcs),"LE side",xsLE,"TE side",xsTE)
    print("no-fillet points",[k for k,p in enumerate(pre) if p and p[1] is None])
    pickle.dump((pre,xsLE,xsTE),open('rootfillet.pkl','wb'))
