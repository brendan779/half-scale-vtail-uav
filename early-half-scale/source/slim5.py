exec(open('slim4.py').read().split("sets={")[0])
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
ys=[699,690,650,575,450,250,0,-300,-600,-900,-1140]; idx=[int(np.argmin(np.abs(Y-y))) for y in ys]
cs=CubicSpline(-Y[idx],C[idx],axis=0)
fig,axs=plt.subplots(1,5,figsize=(30,7))
for ax,y in zip(axs,[-830,-900,-950,-1000,-1100]):
    j=int(np.argmin(np.abs(Y-y))); a,b=halves[j]; Q=ev(cs(-Y[j]))
    ax.plot(a[:,0],a[:,1],'k.',ms=3); ax.plot(b[:,0],b[:,1],'k.',ms=3); ax.plot(Q[:,0],Q[:,1],'r-'); ax.set_aspect('equal'); ax.grid(); ax.set_title(str(y))
plt.savefig('d_tail.png',dpi=50)
fig,ax=plt.subplots(figsize=(16,6))
for k in range(18): ax.plot(-Y,C[:,k,1],'.-',lw=.7)
ax.set_title('control point Z along fuselage'); ax.grid(); plt.savefig('d_cpz.png',dpi=50)
