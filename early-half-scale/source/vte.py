exec(open('wslim4.py').read().split('for n in (12')[0])
def ss(t): t=np.clip(t,0,1); return t*t*(3-2*t)
def te_target(z,yorig):
    w=ss((z-36)/(60-36)); return (-565.0)*(1-w)+yorig*w if z<60 else yorig
def reshape(P,z,te_th=0.83,f0=0.4,nf=161):
    D=interp(P,6000); te=(D[0]+D[-1])/2; iL=int(np.argmax(np.hypot(*(D-te).T))); LE=D[iL]
    ch=te-LE; c=np.hypot(*ch); u=ch/c; nrm=np.array([-u[1],u[0]])
    def loc(Q): r=Q-LE; return np.c_[r@u/c, r@nrm]
    U=loc(D[:iL+1][::-1]); L=loc(D[iL:])                 # both LE->TE, (f, n)
    f=(1-np.cos(np.linspace(0,np.pi,nf)))/2
    nu=np.interp(f,U[:,0],U[:,1]); nl=np.interp(f,L[:,0],L[:,1])
    cam=(nu+nl)/2; h=(nu-nl)/2
    h=h-(h[-1]-te_th/2)*ss((f-f0)/(1-f0))
    ynew=te_target(z,te[1]); k=(ynew-LE[1])/(te[1]-LE[1])            # shorten chord along chord line
    cn=c*k
    def back(ff,nn): return LE+np.outer(ff*cn,u)+np.outer(nn,nrm)
    up=back(f,cam+h)[::-1]; lo=back(f,cam-h)
    out=np.r_[up,lo[1:]]
    if np.hypot(*(out[0]-P[0]))>np.hypot(*(out[0]-P[-1])): out=out[::-1]   # keep original start side
    return out
if __name__=="__main__":
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    fig,axs=plt.subplots(1,2,figsize=(22,9))
    for n,o,_,p in V[:10]:
        if n in ("VF00","VF02","VF04","VF06","VF08"):
            Q=reshape(p,o); te=(Q[0]+Q[-1])/2
            print(n,o,"TE y %.2f thick %.2f  max shift %.2f"%(te[1],np.hypot(*(Q[0]-Q[-1])),cKDTree(Q).query(p)[0].max()))
            for ax in axs:
                ax.plot(p[:,0],p[:,1],'k-',lw=.6); ax.plot(Q[:,0],Q[:,1],'r-',lw=.9)
    axs[1].set_ylim(-575,-520)
    for ax in axs: ax.set_aspect('equal'); ax.grid(); ax.axhline(-570,color='b'); ax.axhline(-565,color='g')
    plt.savefig('d_vte.png',dpi=50)
