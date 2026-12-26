exec(open('slim4.py').read().split("sets={")[0])
import json
T="/private/var/folders/jb/hrn_pf9j6fs1m5m1_z5wjkkc0000gn/T/solidcraft-mcp-30953-371f6f58/"
FY=[int(y) for y in Y]; keepY=[699,690,650,575,450,250,0,-300,-600,-900,-1140]; keepI=[FY.index(y) for y in keepY]
r=lambda a:[[round(float(x),4),round(float(-z),4)] for x,z in a]      # sketch coords (X,-Z)
kk=lambda kn:[round(float(x),6) for x in kn]
dele=["Vtail L trim to cone","Vtail R mirror","Fuselage loft","Nose cap"]+[f"G{k:02d}" for k in range(40)]
cmds=[{"command":"timeline.delete","params":{"features":dele}}]; names=[]
for i in keepI:
    cu=C[i,:nc].copy(); cl=C[i,nc:].copy(); cl[0]=cu[0]
    n=f"G{i:02d}"; names.append(n)
    cmds.append({"command":"sketch.create","params":{"plane":"XZ","offset":f"{Y[i]/2:.3f} mm","name":n}})
    for c,kn in ((cu,ku),(cu*[-1,1],ku),(cl,kl),(cl*[-1,1],kl)):
        cmds.append({"command":"sketch.spline.control_knots","params":{"points":r(c),"degree":3,"knots":kk(kn)}})
    cmds.append({"command":"sketch.finish","params":{}})
cmds+=[{"command":"solid.loft","params":{"sections":[{"sketch":n} for n in names],"name":"Fuselage loft","body_name":"Fuselage"}},
 {"command":"solid.loft","params":{"sections":[{"sketch":names[0]},{"sketch":"Nose tip point","point":"p1","tip":"pointed"}],"name":"Nose cap","operation":"join","targets":["Fuselage"]}},
 {"command":"solid.combine","params":{"target":"Vtail L","tools":"Fuselage","operation":"cut","keep_tools":True,"name":"Vtail L trim to cone"}},
 {"command":"solid.mirror","params":{"bodies":["Vtail L"],"plane":"YZ","body_name":"Vtail R","name":"Vtail R mirror"}},
 {"command":"browser.visibility","params":{"visible":False,"folder":"sketches"}}]
json.dump({"commands":cmds},open(T+"f8.json","w")); print(names, len(cmds))
