exec(open('rails3.py').read().rsplit('if __name__=="__main__":',1)[0])
exec('def cosres'+open('wfair.py').read().split('def cosres')[1].split('for n in')[0])
exec('def fair'+open('wfair.py').read().split('def fair')[1].split('FAIRED=')[0])
C=np.load('railsC.npy'); CL=C[0].copy(); CL[2]=[-952.0,19.8228,57.6124]; CT=C[1]
kW=["W00","W02","W04","W06","W08","W09","W10","W11","W12","W13","W14"]
r=lambda a:[[round(float(x),4),round(float(y),4)] for x,y in a]
cmds=[{"command":"timeline.delete","params":{"features":["Wing L loft","Wing L tip panel","Wing L tip","Wing R mirror","WT925","WT940","WT965","WT1000"]+kW}}]
for name,off,_,p in W:
    if name not in kW: continue
    i=[s[0] for s in W].index(name)
    le=at_x(CL,KN6,off); te=at_x(CT,KN6,off); tgt=np.r_[le[1:],te[1:]]
    print(name,off,"move LE %.2f TE %.2f"%(np.linalg.norm(tgt[:2]-LA[i,:2]),np.linalg.norm(tgt[2:]-LA[i,2:])))
    Q=cosres(fair(p,LA[i],tgt),17)
    cmds+=[{"command":"sketch.create","params":{"plane":"YZ","offset":f"{off:.3f} mm","name":name}},
           {"command":"sketch.spline.fit_point","params":{"points":r(Q)}},
           {"command":"sketch.line","params":{"points":r([Q[-1],Q[0]])}},{"command":"sketch.finish","params":{}}]
rails=[{"sketch":"LE rail","curves":["w1"]},{"sketch":"TE rail","curves":["w1"]}]
cmds+=[{"command":"solid.loft","params":{"sections":[{"sketch":k} for k in kW],"rails":rails,"name":"Wing L loft","body_name":"Wing L"}},
 {"command":"solid.loft","params":{"sections":[{"sketch":"W14"},{"sketch":"Wing tip point","point":"p1"}],"name":"Wing L tip","operation":"join","targets":["Wing L"]}},
 {"command":"solid.mirror","params":{"bodies":["Wing L"],"plane":"YZ","body_name":"Wing R","name":"Wing R mirror"}},
 {"command":"browser.visibility","params":{"visible":False,"items":["LE rail","TE rail"]}},
 {"command":"export","params":{"path":T+"tmp.step","format":"step"}}]
json.dump({"commands":cmds},open(T+"railw.json","w")); print(len(cmds))
