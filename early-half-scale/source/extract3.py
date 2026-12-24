import sys, json, os; sys.path.insert(0,'.')
from sec import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
S=0.5; N=90
def cloud(ids,ax,val):
    f=f"cache/{ax}{val}_{'-'.join(map(str,ids))}.npy"
    if os.path.exists(f): return np.load(f)
    os.makedirs('cache',exist_ok=True); P=np.vstack([p for _,p in section(ids,ax,val,0.1)]); np.save(f,P); return P
T=(1-np.cos(np.linspace(0,np.pi,N)))/2
def raw(P):
    u,v=P[:,0],P[:,1]; LE=u.max(); TE=u.min(); c=LE-TE; r=min(0.02*c,5); vle=v[np.argmax(u)]
    us=TE+(LE-r-TE)*T; o=np.argsort(u); su=u[o]; sv=v[o]; up=np.full(N,np.nan); lo=np.full(N,np.nan)
    for k,uk in enumerate(us):
        du=max(0.15,0.25*abs(us[min(k+1,N-1)]-us[max(k-1,0)]))
        a=np.searchsorted(su,uk-du); b=np.searchsorted(su,uk+du)
        if b>a: up[k]=sv[a:b].max(); lo[k]=sv[a:b].min()
    for arr in (up,lo):
        ok=~np.isnan(arr); arr[~ok]=np.interp(us[~ok],us[ok],arr[ok])
    Q=P[u>LE-r]; cen=np.array([LE-r,vle]); ang=np.arctan2(Q[:,1]-cen[1],Q[:,0]-cen[0]); lep=[]
    edges=np.linspace(-np.pi/2,np.pi/2,21)
    for b0,b1 in zip(edges[:-1],edges[1:]):
        s=(ang>=b0)&(ang<b1)
        if s.any(): q=Q[s]; lep.append(q[np.hypot(*(q-cen).T).argmax()])
    return dict(us=us,up=up,lo=lo,lep=np.array(lep))
def fix(st,ref,tol=0.3):
    out={}
    for key,sign in (("up",-1),("lo",+1)):
        v=st[key]; A=np.c_[np.ones(N),ref[key],T]; keep=np.ones(N,bool)
        for it in range(15):
            coef=np.linalg.lstsq(A[keep],v[keep],rcond=None)[0]; fit=A@coef; r=(v-fit)*sign
            nk=r<tol; 
            if (nk==keep).all(): break
            keep=nk
        out[key]=np.where(keep,v,fit); out[key+"_bad"]=~keep
    return out
def notch(v,sign,tol=0.12):
    """only sharp 1-2 sample inward notches (hinge gaps): second difference test"""
    v=v.copy(); bad=np.zeros(len(v),bool)
    for it in range(4):
        ch=False
        for k in range(2,len(v)-2):
            for w in (1,2):
                lin=(v[k-w]+v[k+w])/2
                if (v[k]-lin)*sign>tol:
                    v[k]=lin; bad[k]=True; ch=True; break
        if not ch: break
    return v,bad
def assemble(st,f):
    us=st['us']; return np.vstack([np.c_[us,f['up']], st['lep'][::-1], np.c_[us,f['lo']][::-1]])
def run(name, stations, getP, refs, plotids, plotax, pc):
    R={s:raw(getP(s)) for s in stations}
    res=[]
    for s in stations:
        rs=refs.get(s,s); 
        f=fix(R[s],R[rs]) if s!=rs else {"up":R[s]['up'],"lo":R[s]['lo'],"up_bad":np.zeros(N,bool),"lo_bad":np.zeros(N,bool)}
        for key,sign in (("up",-1),("lo",1)):
            nv,b=notch(f[key],sign); f[key]=nv; f[key+"_bad"]=f[key+"_bad"]|b
        res.append((s,assemble(R[s],f),R[s],f,rs))
    n=len(res); fig,axs=plt.subplots((n+1)//2,2,figsize=(36,3.2*n)); 
    for ax,(s,A,st,f,rs) in zip(axs.flat,res):
        for i,p in section(plotids,plotax,s,0.3): ax.plot(p[:,pc[0]],p[:,pc[1]],lw=.5,color='0.6')
        ax.plot(A[:,0],A[:,1],'r-',lw=.8)
        for k in ('up','lo'): b=f[k+'_bad']; ax.plot(st['us'][b],st[k][b],'bx')
        ax.set_aspect('equal'); ax.set_title(f'{name} {s} ref {rs}')
    plt.tight_layout(); plt.savefig(f'x_{name}.png',dpi=40)
    return res
out=json.load(open('sections.json'))
WX=[-165.5,-300,-450,-800,-950,-1100,-1300,-1500,-1700,-1820,-1900,-1960,-2040,-2065,-2080,-2090,-2095]
w=run('wing',WX,lambda x:cloud([317] if x>-1000 else [336,338],'x',x)[:,[1,2]],{-165.5:-300},[317,336,338],'x',(1,2))
out['wing']=[{"x":s*S,"pts":(A*S).round(3).tolist()} for s,A,*_ in w]
VZ=[60,100,150,200,250,300,350,380,400,410,416,420]
v=run('vt',VZ,lambda z:cloud([223,224],'z',z)[:,[1,0]],{60:200,100:200,150:200,350:300},[223,224,240],'z',(1,0))
out['vtail']=[{"z":s*S,"pts":(A*S).round(3).tolist()} for s,A,*_ in v]
json.dump(out,open('sections.json','w'))
