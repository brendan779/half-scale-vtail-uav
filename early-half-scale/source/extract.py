import sys, json; sys.path.insert(0,'.')
from sec import *
from scipy.spatial import ConvexHull
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
S=0.5
def cloud(secs): return np.vstack([p for _,p in secs]) if secs else np.zeros((0,3))
def airfoil(P, n=70, du_min=0.15):
    """P: Nx2 (u chord fwd-positive, v thickness). Outer contour upper/lower. returns TE-upper -> LE -> TE-lower"""
    u,v=P[:,0],P[:,1]; LE=u.max(); TE=u.min(); c=LE-TE
    # LE point: v at max u
    vle=v[np.argmax(u)]
    t=(1-np.cos(np.linspace(0,np.pi,n)))/2   # 0..1
    us=TE+c*(1-t)  # from LE? t=0 -> LE ... make TE->LE
    us=TE+c*t       # TE .. LE
    up=[];lo=[]
    order=np.argsort(u); us_sorted=u[order]; vs=v[order]
    for k,uk in enumerate(us):
        du=max(du_min, 0.6*c*(t[min(k+1,n-1)]-t[max(k-1,0)])/2)
        if k==n-1: continue
        a=np.searchsorted(us_sorted,uk-du); b=np.searchsorted(us_sorted,uk+du)
        if b<=a: up.append(np.nan); lo.append(np.nan); continue
        up.append(vs[a:b].max()); lo.append(vs[a:b].min())
    up=np.array(up); lo=np.array(lo); uu=us[:-1]
    ok=~np.isnan(up)
    upper=np.c_[uu[ok],up[ok]]; lower=np.c_[uu[ok],lo[ok]]
    # near LE refine: replace last few with true contour points sorted by angle around LE centre
    r=min(0.015*c,4); m=u>LE-r
    Q=P[m]; cen=np.array([LE-r, vle]); ang=np.arctan2(Q[:,1]-cen[1],Q[:,0]-cen[0])
    # outer envelope by angle bins
    bins=np.linspace(-np.pi/2,np.pi/2,25); lep=[]
    for b0,b1 in zip(bins[:-1],bins[1:]):
        s=(ang>=b0)&(ang<b1)
        if s.any(): q=Q[s]; d=np.hypot(*(q-cen).T); lep.append(q[d.argmax()])
    lep=np.array(lep)  # bottom->top ordered by angle
    upper=upper[upper[:,0]<LE-r]; lower=lower[lower[:,0]<LE-r]
    pts=np.vstack([upper, lep[::-1], lower[::-1]])   # TE upper -> LE -> TE lower
    return pts
def hull_loop(P, n=90):
    h=ConvexHull(P); L=P[h.vertices]  # ccw
    # resample by arc length, start at top-centre (max v near u=0)
    L=np.vstack([L,L[:1]]); seg=np.hypot(*np.diff(L,axis=0).T); s=np.r_[0,np.cumsum(seg)]
    ss=np.linspace(0,s[-1],n*4,endpoint=False)
    R=np.c_[np.interp(ss,s,L[:,0]),np.interp(ss,s,L[:,1])]
    # start at top centre: point with max v among |u| small
    k=np.argmin(np.abs(R[:,0])+ (R[:,1]<R[:,1].mean())*1e6)
    R=np.roll(R,-k,axis=0)
    # ensure ccw going from top towards -u (consistent)
    if R[1,0]>R[0,0]: R=R[::-1]; R=np.roll(R,1,axis=0)
    return R
out={}
# ---------------- fuselage pod --------------
fids=[0,18,25,62,134,137,145,146,240,258]
FY=[699,695,690,680,665,650,625,600,575,550,500,450,400,350,300,250,200,150,100,50,0,-50,-100,-150,-200,-250,-300,-350,-400,-500,-600,-700,-780,-830,-900,-950,-1000,-1050,-1100,-1140]
fus=[]
for y in FY:
    P=cloud(section(fids,'y',y,0.1))[:,[0,2]]
    low=P[P[:,1]<60]; W=np.abs(low[:,0]).max()+0.5 if len(low) else 1e9
    P=P[np.abs(P[:,0])<=W]
    fus.append((y,hull_loop(P)))
out['fuselage']=[{"y":y*S,"pts":(L*S).round(3).tolist()} for y,L in fus]   # sketch on XZ: x=X, y=-Z -> converted later
print("fuselage done",flush=True)
# ---------------- root stub / wing ------------
wids=[317,336,338]
WX=[-165.5,-200,-300,-450,-550,-800,-950,-1100,-1300,-1500,-1700,-1820,-1900,-1960,-2000,-2040,-2065,-2080,-2090,-2095]
wing=[]
for x in WX:
    sid=[317] if x>-1000 else [336,338]
    P=cloud(section(sid,'x',x,0.05))[:,[1,2]]
    wing.append((x,airfoil(P)))
out['wing']=[{"x":x*S,"pts":(A*S).round(3).tolist()} for x,A in wing]
print("wing done",flush=True)
# ---------------- vtail (left half, Z cuts; u=Y, v=X) ----
VZ=[40,60,100,150,200,250,300,350,380,400,410,416,420]
vt=[]
for z in VZ:
    P=cloud(section([223,224],'z',z,0.05))
    if len(P)==0: print("empty vt",z); continue
    vt.append((z,airfoil(P[:,[1,0]])))
out['vtail']=[{"z":z*S,"pts":(A*S).round(3).tolist()} for z,A in vt]
json.dump(out,open('sections.json','w'))
# ------------- plots -------------
fig,axs=plt.subplots(7,6,figsize=(36,30))
for ax,(y,L) in zip(axs.flat,fus):
    for i,p in section(fids,'y',y,0.3): ax.plot(p[:,0],p[:,2],lw=.5,color='0.6')
    ax.plot(L[:,0],L[:,1],'r-',lw=.8); ax.plot(L[0,0],L[0,1],'go'); ax.plot(L[5,0],L[5,1],'bo',ms=3); ax.set_aspect('equal'); ax.set_title(f'Y={y}')
plt.tight_layout(); plt.savefig('x_fuse.png',dpi=40)
fig,axs=plt.subplots(len(wing)//2+1,2,figsize=(36,40))
for ax,(x,A) in zip(axs.flat,wing):
    for i,p in section([317,336,338],'x',x,0.3): ax.plot(p[:,1],p[:,2],lw=.5,color='0.6')
    ax.plot(A[:,0],A[:,1],'r.-',lw=.8,ms=2); ax.set_aspect('equal'); ax.set_title(f'X={x}')
plt.tight_layout(); plt.savefig('x_wing.png',dpi=40)
fig,axs=plt.subplots(len(vt)//3+1,3,figsize=(30,30))
for ax,(z,A) in zip(axs.flat,vt):
    for i,p in section([223,224,240],'z',z,0.3): ax.plot(p[:,1],p[:,0],lw=.5,color='0.6')
    ax.plot(A[:,0],A[:,1],'r.-',lw=.8,ms=2); ax.set_aspect('equal'); ax.set_title(f'Z={z}')
plt.tight_layout(); plt.savefig('x_vt.png',dpi=40)
