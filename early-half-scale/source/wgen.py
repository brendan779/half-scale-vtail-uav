exec(open('wslim4.py').read().split('for n in (12')[0])
exec("def cub"+open('wslim4.py').read().split('def cub')[1].split('for nm in')[0])
def best(S,limit):
    opts=[]
    for n in range(12,19):
        for b in (0.75,0.8,0.85,0.9):
            e=max(fiterr(p,resample(p,n,b)) for *_,p in S); opts.append((e,n,b))
    ok=[o for o in opts if o[0]<limit]; return min(ok,key=lambda o:(o[1],o[0])) if ok else min(opts)
bw=best(W,0.3); bv=best(V,0.5); print("wing",bw,"vtail",bv)
for nm in (["VF08","VF10","VF12","VF13","VF14","VF15","VF16","VF17"],["VF08","VF10","VF11","VF12","VF13","VF14","VF15","VF16","VF17"]): print(nm,round(cub(V[8:],nm),2))
kW=["W00","W02","W04","W06","W08","W09","W10","W11","W12","W13","W14"]
kF=["VF00","VF02","VF04","VF06","VF08"]; kV=["VF08","VF10","VF11","VF12","VF13","VF14","VF15","VF16","VF17"]
r=lambda a:[[round(float(x),4),round(float(y),4)] for x,y in a]
dele=["Vtail L trim to cone","Vtail R mirror","Wing L tip","Wing R mirror","Wing L loft","Vtail L loft","Vtail L root flare"]+[s[0] for s in W]+[s[0] for s in V]
cmds=[{"command":"timeline.delete","params":{"features":dele}}]
for S,keep,(e,n,b),pl in ((W,kW,bw,"YZ"),(V,sorted(set(kF+kV)),bv,"XY")):
    for name,off,_,p in S:
        if name not in keep: continue
        Q=resample(p,n,b)
        cmds+=[{"command":"sketch.create","params":{"plane":pl,"offset":f"{off:.3f} mm","name":name}},
               {"command":"sketch.spline.fit_point","params":{"points":r(Q)}},
               {"command":"sketch.line","params":{"points":r([Q[-1],Q[0]])}},{"command":"sketch.finish","params":{}}]
cmds+=[{"command":"solid.loft","params":{"sections":[{"sketch":k} for k in kW],"name":"Wing L loft","body_name":"Wing L"}},
 {"command":"solid.loft","params":{"sections":[{"sketch":"W14"},{"sketch":"Wing tip point","point":"p1"}],"name":"Wing L tip","operation":"join","targets":["Wing L"]}},
 {"command":"solid.mirror","params":{"bodies":["Wing L"],"plane":"YZ","body_name":"Wing R","name":"Wing R mirror"}},
 {"command":"solid.loft","params":{"sections":[{"sketch":k} for k in kF],"name":"Vtail L root flare","body_name":"Vtail L"}},
 {"command":"solid.loft","params":{"sections":[{"sketch":k} for k in kV],"name":"Vtail L loft","operation":"join","targets":["Vtail L"]}},
 {"command":"solid.combine","params":{"target":"Vtail L","tools":"Fuselage","operation":"cut","keep_tools":True,"name":"Vtail L trim to cone"}},
 {"command":"solid.mirror","params":{"bodies":["Vtail L"],"plane":"YZ","body_name":"Vtail R","name":"Vtail R mirror"}},
 {"command":"measure","params":{"summary":True}}]
json.dump({"commands":cmds},open(T+"w9.json","w")); print(len(cmds))
