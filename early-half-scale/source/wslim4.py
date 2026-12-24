exec(open('wslim3.py').read().split('def segs')[0])
def resample(P,n,b=0.8):
    D=interp(P,6000); te=(D[0]+D[-1])/2; iL=int(np.argmax(np.hypot(*(D-te).T)))
    u=np.linspace(0,1,n); g=b*(1-np.cos(u*np.pi/2))+(1-b)*u     # 0 at LE, dense there
    def side(Q):  # Q runs LE -> TE
        s=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))]; t=g*s[-1]
        return np.c_[np.interp(t,s,Q[:,0]),np.interp(t,s,Q[:,1])]
    up=side(D[:iL+1][::-1])[::-1]; lo=side(D[iL:]); return np.r_[up,lo[1:]]
for n in (12,14,16):
    for b in (0.7,0.9):
        ew=max(fiterr(p,resample(p,n,b)) for *_,p in W); ev=max(fiterr(p,resample(p,n,b)) for *_,p in V)
        print(f"pts/side {n} total {2*n-1} b{b}: wing {ew:.3f} vtail {ev:.3f}")
def cub(S,names):
    idx=[i for i,s in enumerate(S) if s[0] in names]; R=np.array([uni(s[3]) for s in S]); z=np.array([s[1] for s in S])
    k=sorted(idx,key=lambda i:z[i]); f=CubicSpline(z[k],R[k],axis=0) if len(k)>2 else None
    return max(np.abs(f(z[i])-R[i]).max() for i in range(len(S)) if i not in idx and min(z[k])<=z[i]<=max(z[k]))
for nm in (["W00","W03","W05","W08","W10","W12","W14"],["W00","W04","W05","W09","W11","W13","W14"],["W00","W02","W04","W06","W08","W10","W12","W13","W14"]):
    print(nm,round(cub(W,nm),2))
for nm in (["VF00","VF02","VF04","VF06","VF08"],["VF00","VF03","VF05","VF08"]):
    print(nm,round(cub(V[:9],nm),2))
for nm in (["VF08","VF10","VF12","VF14","VF16","VF17"],["VF08","VF11","VF13","VF15","VF17"],["VF08","VF10","VF12","VF13","VF14","VF15","VF17"]):
    print(nm,round(cub(V[8:],nm),2))
