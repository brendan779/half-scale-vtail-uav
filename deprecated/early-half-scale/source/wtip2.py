exec(open('wtip.py').read().split('r=lambda')[0])
inner=[idx[k] for k in ["W00","W02","W04","W06","W08","W09","W10","W11"]]
q=np.polyfit(span[inner],F[inner,2],2)
for nm in ("W12","W13","W14"):
    old=F[idx[nm],2]; F[idx[nm],2]=np.polyval(q,span[idx[nm]]); print(nm,"TE Y %.2f -> %.2f  chord %.1f"%(old,F[idx[nm],2],abs(F[idx[nm],2]-F[idx[nm],0])))
tipY=float(np.polyval(q,-1048.5)); print("tip point Y -101.00 ->",round(tipY,2), " inner fit resid max %.2f"%np.abs(np.polyval(q,span[inner])-F[inner,2]).max())
FAIRED={s[0]:fair(s[3],a,b) for s,a,b in zip(S,LT,F)}
r=lambda a:[[round(float(x),4),round(float(y),4)] for x,y in a]
cmds=[{"command":"timeline.delete","params":{"features":["Wing L tip panel","Wing L tip","Wing R mirror","W12","W13","W14","Wing tip point"]}}]
for name,off,_,p in S:
    if name in ("W12","W13","W14"):
        Q=cosres(FAIRED[name],17)
        cmds+=[{"command":"sketch.create","params":{"plane":"YZ","offset":f"{off:.3f} mm","name":name}},
               {"command":"sketch.spline.fit_point","params":{"points":r(Q)}},
               {"command":"sketch.line","params":{"points":r([Q[-1],Q[0]])}},{"command":"sketch.finish","params":{}}]
cmds+=[{"command":"sketch.create","params":{"plane":"YZ","offset":"-1048.5 mm","name":"Wing tip point"}},
 {"command":"sketch.point","params":{"point":[round(tipY,3),75.2]}},{"command":"sketch.finish","params":{}},
 {"command":"solid.loft","params":{"sections":[{"sketch":k} for k in ["W09","W10","W11","W12","W13","W14"]],"name":"Wing L tip panel","operation":"join","targets":["Wing L"]}},
 {"command":"solid.loft","params":{"sections":[{"sketch":"W14"},{"sketch":"Wing tip point","point":"p1"}],"name":"Wing L tip","operation":"join","targets":["Wing L"]}},
 {"command":"solid.mirror","params":{"bodies":["Wing L"],"plane":"YZ","body_name":"Wing R","name":"Wing R mirror"}},
 {"command":"export","params":{"path":T+"tmp.step","format":"step"}}]
json.dump({"commands":cmds},open(T+"wtip2.json","w"))
