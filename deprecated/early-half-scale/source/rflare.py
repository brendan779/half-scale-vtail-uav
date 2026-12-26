import json, numpy as np
exec(open('gen2.py').read().split("W=D['wing']")[0])
A=norm_airfoil(D['wing'][0]['pts'])          # half-scale (Y,Z), TE-up -> LE -> TE-low
r=6.0; x0=58.0; L=12.0
u=A[:,0]; TE=u.min(); c=u.max()-TE
w=np.clip((u-TE)/(0.15*c),0,1); w=w*w*(3-2*w)
def offset(d):
    if d<=0: return A.copy()
    t=np.gradient(A,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; n=np.c_[t[:,1],-t[:,0]]
    if np.mean(np.sum((A-A.mean(0))*n,1))<0: n=-n
    return A+n*(d*w)[:,None]
def dflare(x): s=np.clip((abs(x)-x0)/L,0,1); return r*(1-s)**2
xs=[40,58,60,62,64,66,68,70]
rr=lambda a:[[round(float(x),4) for x in p] for p in a]
cmds=[]
for side,sg in (("L",-1),("R",1)):
    names=[]
    for k,x in enumerate(xs):
        B=offset(dflare(x)); n=f"RF{side}{k}"; names.append(n)
        cmds+=[{"command":"sketch.create","params":{"plane":"YZ","offset":f"{sg*x:.3f} mm","name":n}},
               {"command":"sketch.spline.fit_point","params":{"points":rr(B)}},
               {"command":"sketch.line","params":{"points":rr([B[-1],B[0]])}},
               {"command":"sketch.finish","params":{}}]
    # end on the stub face sketch W00 (x=-82.75) is exact root airfoil; for R side need its own
    n=f"RF{side}end"; names.append(n)
    cmds+=[{"command":"sketch.create","params":{"plane":"YZ","offset":f"{sg*72.0:.3f} mm","name":n}},
           {"command":"sketch.spline.fit_point","params":{"points":rr(A)}},
           {"command":"sketch.line","params":{"points":rr([A[-1],A[0]])}},
           {"command":"sketch.finish","params":{}}]
    cmds.append({"command":"solid.loft","params":{"sections":[{"sketch":m} for m in names],"name":f"Root flare {side}","operation":"join","targets":["Fuselage"]}})
cmds.append({"command":"browser.visibility","params":{"visible":False,"folder":"sketches"}})
json.dump({"commands":cmds},open("/private/var/folders/jb/hrn_pf9j6fs1m5m1_z5wjkkc0000gn/T/solidcraft-mcp-30953-371f6f58/rf.json","w"))
print([(x,round(dflare(x),2)) for x in xs+[72]])
