exec(open('wslim.py').read().split('if __name__')[0])
def uni(P,n=150):
    D=interp(P,4000); te=(D[0]+D[-1])/2; iL=int(np.argmax(np.hypot(*(D-te).T)))
    def side(Q):
        s=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))]; t=np.linspace(0,s[-1],n)
        return np.c_[np.interp(t,s,Q[:,0]),np.interp(t,s,Q[:,1])]
    return np.r_[side(D[:iL+1]),side(D[iL:])]
def select(S,tol,must):
    R=np.array([uni(p) for *_,p in S]); z=np.array([o for _,o,_,_ in S]); keep=set(must)
    while True:
        k=sorted(keep,key=lambda i:z[i])
        if len(k)>2: f=CubicSpline(z[k],R[k],axis=0)
        else: f=lambda zz:R[k[0]]+(R[k[1]]-R[k[0]])*(zz-z[k[0]])/(z[k[1]]-z[k[0]])
        e=np.array([0 if i in keep else np.abs(f(z[i])-R[i]).max() for i in range(len(S))]); i=int(e.argmax())
        if e[i]<tol: return sorted(keep),e
        keep.add(i)
W=secs("W"); V=secs("VF")
# where are the fit errors
for nm,S in (("wing",W),("vt",V)):
    for n in (15,):
        worst=[]
        for name,o,_,p in S:
            Q=resample(p,n); A=interp(p,3000); d=cKDTree(interp(Q,3000)).query(A)[0]; j=int(d.argmax())
            worst.append((round(d.max(),2),name,round(j/3000,2)))
        print(nm,sorted(worst)[-4:])
for tol in (0.15,0.3,0.5):
    kw,_=select(W,tol,[0,len(W)-1]); kf,_=select(V[:9],tol,[0,8]); km,_=select(V[8:],tol,[0,len(V)-9])
    print("tol",tol,"wing",[W[i][0] for i in kw],"| flare",[V[i][0] for i in kf],"| vtail",[V[8+i][0] for i in km])
