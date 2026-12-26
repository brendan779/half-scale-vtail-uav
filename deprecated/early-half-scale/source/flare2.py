import json, numpy as np, sys
sys.path.insert(0,'.')
from bsfit import fit
T="/private/var/folders/jb/hrn_pf9j6fs1m5m1_z5wjkkc0000gn/T/solidcraft-mcp-30953-371f6f58/"
exec(open('gen2.py').read().split("W=D['wing']")[0])
def flare_sec(A, eLE, eTE, dth, kth=1.0):
    """A: (u chord, v thick), order TE-upper -> LE -> TE-lower; LE = max u."""
    u,v=A[:,0].copy(),A[:,1].copy(); iL=int(np.argmax(u)); TE=u.min(); LE=u.max(); c=LE-TE
    up=A[:iL+1]; lo=A[iL:]
    up=up[np.argsort(up[:,0])]; lo=lo[np.argsort(lo[:,0])]
    vu=np.interp(u,up[:,0],up[:,1]); vl=np.interp(u,lo[:,0],lo[:,1])
    cam=(vu+vl)/2; half=np.abs(vu-vl)/2; hmax=half.max()
    g=dth*kth/hmax if hmax>0 else 0
    v2=cam+(v-cam)*(1+g)
    u2=u+eLE*(u-TE)/c-eTE*(LE-u)/c
    return np.c_[u2,v2]
def ease(x,x0,L): s=np.clip((x-x0)/L,0,1); return (1-s)**2
def cp_cmds(P):
    r=lambda a:[[round(float(x),5) for x in p] for p in a]
    cp,kn,e=fit(P,40,index=True); cp[0]=P[0]; cp[-1]=P[-1]
    return [{"command":"sketch.spline.control_knots","params":{"points":r(cp),"degree":3,"knots":[round(float(x),9) for x in kn]}},
            {"command":"sketch.line","params":{"points":r([cp[-1],cp[0]])}}], e
