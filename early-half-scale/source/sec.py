import numpy as np, pickle, functools
from OCP.BRep import BRep_Builder
from OCP.BRepTools import BRepTools
from OCP.TopoDS import TopoDS_Shape, TopoDS
from OCP.BRepAlgoAPI import BRepAlgoAPI_Section
from OCP.gp import gp_Pln, gp_Pnt, gp_Dir
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_EDGE
from OCP.BRepAdaptor import BRepAdaptor_Curve
from OCP.GCPnts import GCPnts_QuasiUniformDeflection
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
D="/private/tmp/claude-501/s/690279161117/scratchpad/work/orig"
rows=pickle.load(open(D+"/index.pkl","rb"))
@functools.lru_cache(None)
def part(i):
    s=TopoDS_Shape(); BRepTools.Read_s(s,f"{D}/p{i:04d}.brep",BRep_Builder()); return s
AX={"x":0,"y":1,"z":2}
def section(ids, axis, val, defl=0.2):
    """returns list of polylines (Nx3) of the cut of parts ids by plane axis=val"""
    a=AX[axis]; n=[0,0,0]; n[a]=1; o=[0,0,0]; o[a]=val
    pln=gp_Pln(gp_Pnt(*o),gp_Dir(*n)); out=[]
    for i in ids:
        bb=rows[i][3]
        if not (bb[a]-1e-6<=val<=bb[a+3]+1e-6): continue
        sec=BRepAlgoAPI_Section(part(i),pln,False); sec.ComputePCurveOn1(False); sec.Approximation(False); sec.Build()
        e=TopExp_Explorer(sec.Shape(),TopAbs_EDGE)
        while e.More():
            c=BRepAdaptor_Curve(TopoDS.Edge_s(e.Current()))
            d=GCPnts_QuasiUniformDeflection(c,defl)
            if d.IsDone() and d.NbPoints()>1:
                out.append((i,np.array([[d.Value(k).X(),d.Value(k).Y(),d.Value(k).Z()] for k in range(1,d.NbPoints()+1)])))
            e.Next()
    return out
def section_plane(ids, origin, normal, defl=0.2):
    pln=gp_Pln(gp_Pnt(*origin),gp_Dir(*normal)); out=[]
    for i in ids:
        sec=BRepAlgoAPI_Section(part(i),pln,False); sec.Approximation(False); sec.Build()
        e=TopExp_Explorer(sec.Shape(),TopAbs_EDGE)
        while e.More():
            c=BRepAdaptor_Curve(TopoDS.Edge_s(e.Current()))
            d=GCPnts_QuasiUniformDeflection(c,defl)
            if d.IsDone() and d.NbPoints()>1:
                out.append((i,np.array([[d.Value(k).X(),d.Value(k).Y(),d.Value(k).Z()] for k in range(1,d.NbPoints()+1)])))
            e.Next()
    return out
