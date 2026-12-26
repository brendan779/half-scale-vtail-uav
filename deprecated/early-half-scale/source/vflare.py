import json, numpy as np
exec(open('gen2.py').read().split("W=D['wing']")[0])
V=[s for s in D['vtail'] if s['z']<209]
base=[(s['z'],norm_airfoil(s['pts'])) for s in V]          # (z_half, pts[u=Y, v=X]) half scale
z60,a60=base[0]; z100,a100=base[1]
z0=15.0; root=a60+(a100-a60)*(z0-z60)/(z100-z60)
base=[(z0,root)]+base
def at(z):
    zs=[b[0] for b in base]
    for (za,A),(zb,B) in zip(base[:-1],base[1:]):
        if za<=z<=zb: return A+(B-A)*(z-za)/(zb-za)
r=6.0; zc=22.0; Lf=20.0; k=1/np.sin(np.radians(40))
def flare(z): s=np.clip((z-zc)/Lf,0,1); return r*(1-s)**2
def offset(A,d):
    if d<=0: return A
    t=np.gradient(A,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]
    n=np.c_[t[:,1],-t[:,0]]
    c=A.mean(0)
    if np.mean(np.sum((A-c)*n,1))<0: n=-n
    u=A[:,0]; TE=u.min(); c=u.max()-TE
    w=np.clip((u-TE)/(0.2*c),0,1); w=w*w*(3-2*w)
    B=A+n*np.c_[d*w,d*k*w]
    return B
zs=[15,20,24,28,32,36,40,45]+[b[0] for b in base if b[0]>=50]
secs=[(z,offset(at(z),flare(z))) for z in zs]
r_=lambda a:[[round(float(x),4) for x in p] for p in a]
cmds=[{"command":"timeline.delete","params":{"features":[f"V{k:02d}" for k in range(12)]+["Vtail L loft","Vtail R mirror"]}}]
names=[]
for k,(z,A) in enumerate(secs):
    n=f"VF{k:02d}"; names.append(n); P=A[:,[1,0]]
    cmds+=[{"command":"sketch.create","params":{"plane":"XY","offset":f"{z:.3f} mm","name":n}},
           {"command":"sketch.spline.fit_point","params":{"points":r_(P)}},
           {"command":"sketch.line","params":{"points":r_([P[-1],P[0]])}},
           {"command":"sketch.finish","params":{}}]
cmds.append({"command":"solid.loft","params":{"sections":[{"sketch":n} for n in names],"name":"Vtail L loft","body_name":"Vtail L"}})
json.dump({"commands":cmds},open("/private/var/folders/jb/hrn_pf9j6fs1m5m1_z5wjkkc0000gn/T/solidcraft-mcp-30953-371f6f58/vf.json","w"))

def selfx(P):
    Q=np.vstack([P,P[:1]]); segs=list(zip(Q[:-1],Q[1:])); n=len(segs); bad=0
    def cr(a,b,c): return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    for i in range(n):
        for j in range(i+2,n):
            if i==0 and j==n-1: continue
            a,b=segs[i]; c,d=segs[j]
            if cr(a,b,c)*cr(a,b,d)<0 and cr(c,d,a)*cr(c,d,b)<0: bad+=1
    return bad
print([(z,round(flare(z),2),selfx(A)) for z,A in secs])
