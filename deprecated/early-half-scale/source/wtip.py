exec(open('wfair.py').read().split('print("corrections')[0].replace('print("quad','pass #').replace('print("coord','pass #'))
exec('def cosres'+open('wfair.py').read().split('def cosres')[1].split('for n in')[0])
exec('def fair'+open('wfair.py').read().split('def fair')[1].split('FAIRED=')[0])
from scipy.interpolate import CubicHermiteSpline
idx={s[0]:i for i,s in enumerate(S)}
def slope(a,b,j): return (F[idx[b],j]-F[idx[a],j])/(span[idx[b]]-span[idx[a]])
for j in (1,3):   # LE z, TE z
    s0=slope("W08","W09",j); x9=span[idx["W09"]]; z9=F[idx["W09"],j]; dx12=span[idx["W12"]]-x9
    c=(F[idx["W12"],j]-z9-s0*dx12)/dx12**3
    for nm in ("W10","W11"):
        dx=span[idx[nm]]-x9; old=F[idx[nm],j]; F[idx[nm],j]=z9+s0*dx+c*dx**3; print(nm,"coord",j,"%.2f -> %.2f"%(old,F[idx[nm],j]))
FAIRED={s[0]:fair(s[3],a,b) for s,a,b in zip(S,LT,F)}
r=lambda a:[[round(float(x),4),round(float(y),4)] for x,y in a]
cmds=[{"command":"timeline.delete","params":{"features":["Wing L tip panel","Wing L tip","Wing R mirror","W10","W11"]}}]
for name,off,_,p in S:
    if name in ("W10","W11"):
        Q=cosres(FAIRED[name],17)
        cmds+=[{"command":"sketch.create","params":{"plane":"YZ","offset":f"{off:.3f} mm","name":name}},
               {"command":"sketch.spline.fit_point","params":{"points":r(Q)}},
               {"command":"sketch.line","params":{"points":r([Q[-1],Q[0]])}},{"command":"sketch.finish","params":{}}]
cmds+=[{"command":"solid.loft","params":{"sections":[{"sketch":k} for k in ["W09","W10","W11","W12","W13","W14"]],"name":"Wing L tip panel","operation":"join","targets":["Wing L"]}},
 {"command":"solid.loft","params":{"sections":[{"sketch":"W14"},{"sketch":"Wing tip point","point":"p1"}],"name":"Wing L tip","operation":"join","targets":["Wing L"]}},
 {"command":"solid.mirror","params":{"bodies":["Wing L"],"plane":"YZ","body_name":"Wing R","name":"Wing R mirror"}},
 {"command":"export","params":{"path":T+"tmp.step","format":"step"}}]
json.dump({"commands":cmds},open(T+"wtip.json","w"))
