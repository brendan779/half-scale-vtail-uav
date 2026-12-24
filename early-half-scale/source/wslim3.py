exec(open('wslim2.py').read().split('W=secs("W")')[0])
W=secs("W"); V=secs("VF")
def lin_err(S,i,j):
    R=[uni(S[k][3]) for k in range(len(S))]; z=[S[k][1] for k in range(len(S))]; out=[]
    for k in range(i+1,j):
        t=(z[k]-z[i])/(z[j]-z[i]); out.append(round(float(np.abs(R[i]+(R[j]-R[i])*t-R[k]).max()),2))
    return out
def segs(S,tol):
    # greedy longest straight runs
    keep=[0]; i=0
    while i<len(S)-1:
        j=len(S)-1
        while j>i+1 and max(lin_err(S,i,j) or [0])>tol: j-=1
        keep.append(j); i=j
    return keep
for tol in (0.2,0.4):
    kw=segs(W,tol); kv=segs(V,tol)
    print("tol",tol,"wing",[(W[k][0],W[k][1]) for k in kw]); print("   vtail",[(V[k][0],V[k][1]) for k in kv])
print("W00->W08 straight err",lin_err(W,0,8)); print("VF08->VF13",lin_err(V,8,13))
