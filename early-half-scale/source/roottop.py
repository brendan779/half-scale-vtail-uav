import sys, pickle, numpy as np; sys.path.insert(0,'.')
from rootfillet import *
from sec import section
FU=[0,18,25,62,134,137,145,146,240,258]
xb=np.arange(40.0,84.01,0.25)            # half-scale x grid (positive = right side)
tops={}
for k in range(iLE+1):                    # upper points incl LE
    u,v=A[k]; Yf=2*u
    P=np.vstack([p for _,p in section(FU+[317],'y',Yf,0.05)])
    P=P[P[:,0]<0]; X=-P[:,0]/2; Z=P[:,2]/2
    O=np.full(len(xb),np.nan)
    for i,x in enumerate(xb):
        m=np.abs(X-x)<0.2
        if m.any(): O[i]=Z[m].max()
    # fill gaps
    g=~np.isnan(O); O=np.interp(xb,xb[g],O[g])
    # smooth lightly (hatch seams)
    O=np.convolve(np.pad(O,3,mode='edge'),np.ones(7)/7,'valid')
    C=dense(contour(u)); F=np.array([C[np.abs(C[:,0]-x)<0.3][:,1].max() if (np.abs(C[:,0]-x)<0.3).any() else -1e9 for x in xb])
    tops[k]=(O,F)
    print(k, round(Yf,1), "orig wing top at 82:",round(O[-1]*2,1),"mine",round(v*2,1), " O-F at x=55/60:",round(O[60]-F[60],2) if F[60]>-1e8 else None, round(O[80]-F[80],2) if F[80]>-1e8 else None)
pickle.dump((xb,tops),open('roottop.pkl','wb'))
