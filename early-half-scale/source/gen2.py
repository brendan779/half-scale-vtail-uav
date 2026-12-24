import json, numpy as np
from scipy.interpolate import CubicSpline
D=json.load(open('sections.json'))
M=41
def arc_resample(P,n,cluster='both'):
    seg=np.hypot(*np.diff(P,axis=0).T); keep=np.r_[True,seg>1e-6]; P=P[keep]
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    t=np.linspace(0,1,n)
    if cluster=='both': t=(1-np.cos(np.pi*t))/2
    return np.c_[np.interp(t*s[-1],s,P[:,0]),np.interp(t*s[-1],s,P[:,1])]
def norm_airfoil(pts,te_min=0.3):
    P=np.array(pts); iLE=np.argmax(P[:,0])
    up=arc_resample(P[:iLE+1][::-1],M)   # LE -> TE (upper)
    lo=arc_resample(P[iLE:],M)           # LE -> TE (lower)
    # enforce TE thickness: compare at same u near TE
    for k in range(M-12,M):
        g=up[k,1]-lo[k,1]
        need=te_min*(k-(M-12))/11
        if g<need: mid=(up[k,1]+lo[k,1])/2; up[k,1]=mid+need/2; lo[k,1]=mid-need/2
    return np.vstack([up[::-1],lo[1:]])   # TE up -> LE -> TE low  (2M-1 pts)
def r(a): return [[round(float(x),4) for x in p] for p in a]
def airfoil_sketch(name, plane, offset, pts):
    return [{"command":"sketch.create","params":{"plane":plane,"offset":f"{offset:.3f} mm","name":name}},
          {"command":"sketch.spline.fit_point","params":{"points":r(pts)}},
          {"command":"sketch.line","params":{"points":r([pts[-1],pts[0]])}},
          {"command":"sketch.finish","params":{}}]
W=D['wing']; cmds=[]; names=[]
for k,s in enumerate(W):
    n=f"W{k:02d}"; names.append(n); cmds+=airfoil_sketch(n,"YZ",s['x'],norm_airfoil(s['pts']))
cmds.append({"command":"solid.loft","params":{"sections":[{"sketch":n} for n in names],"name":"Wing L loft","body_name":"Wing L"}})
json.dump({"commands":cmds},open('b_wing.json','w'))
V=[s for s in D['vtail'] if s['z']<209]
v60=norm_airfoil(V[0]['pts']); v100=norm_airfoil(V[1]['pts']); z0=15.0; t=(z0-V[0]['z'])/(V[1]['z']-V[0]['z'])
cmds=[]; names=[]
secs=[(z0,v60+(v100-v60)*t)]+[(s['z'],norm_airfoil(s['pts'])) for s in V]
for k,(z,A) in enumerate(secs):
    n=f"V{k:02d}"; names.append(n); cmds+=airfoil_sketch(n,"XY",z,A[:,[1,0]])
cmds.append({"command":"solid.loft","params":{"sections":[{"sketch":n} for n in names],"name":"Vtail L loft","body_name":"Vtail L"}})
json.dump({"commands":cmds},open('b_vtail.json','w'))
# fuselage: periodic, 64 pts starting top centre going toward -X
F=D['fuselage']; cmds=[]; names=[]
for k,s in enumerate(F):
    P=np.array(s['pts']); P=np.vstack([P,P[:1]])
    Q=arc_resample(P,65,cluster=None)[:-1]
    n=f"F{k:02d}"; names.append(n)
    cmds+=[{"command":"sketch.create","params":{"plane":"XZ","offset":f"{s['y']:.3f} mm","name":n}},
           {"command":"sketch.spline.fit_point","params":{"points":r(np.c_[Q[:,0],-Q[:,1]]),"periodic":True}},
           {"command":"sketch.finish","params":{}}]
json.dump({"commands":cmds,"names":names},open('b_fuse_sk.json','w'))
# quick self-check plot
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,ax=plt.subplots(1,2,figsize=(20,6))
for s in W: A=norm_airfoil(s['pts']); ax[0].plot(A[:,0],A[:,1]+0*s['x'],lw=.5)
for z,A in secs: ax[1].plot(A[:,0],A[:,1],lw=.5)
plt.savefig('chk.png',dpi=50)
