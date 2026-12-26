import pickle, numpy as np
secs=pickle.load(open('fuse4h.pkl','rb'))
S={Y:(U,L) for Y,U,L in secs}
La,Lb=S[450][1],S[300][1]; n=len(La); m=(n-1)//2
out=[]
for Y,U,L in secs:
    if Y in (400,350):
        t=(450-Y)/150; B=(1-t)*La+t*Lb
        s=np.abs(np.arange(n)-m)/m          # 1 at chine ends, 0 at bottom centre
        eL=L[0]-B[0]; eR=L[-1]-B[-1]
        corr=np.where(np.arange(n)<=m, 1,0)[:,None]*eL*(s**2)[:,None] + np.where(np.arange(n)>m,1,0)[:,None]*eR*(s**2)[:,None]
        B=B+corr; B[0]=L[0]; B[-1]=L[-1]; B[m,0]=0
        print(Y,"bottom",round(2*L[:,1].min(),1),"->",round(2*B[:,1].min(),1),"| corr max",round(2*np.abs(corr).max(),2))
        L=B
    out.append((Y,U,L))
pickle.dump(out,open('fuse5h.pkl','wb'))
for Y,U,L in out:
    if 200<=Y<=550:
        zb=L[:,1].min(); hw=lambda h:(2*L[L[:,1]<zb+h/2][:,0].max()).round(1)
        print(" ",Y,"bottom",round(2*zb,1),"flat",hw(1),"@5",hw(5),"@15",hw(15),"@30",hw(30))
