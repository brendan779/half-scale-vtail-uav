import sys; sys.path.insert(0,'.')
from sec import *
from OCP.STEPControl import STEPControl_Reader
from OCP.TopAbs import TopAbs_SOLID
from scipy.spatial import cKDTree
r=STEPControl_Reader(); r.ReadFile('../uav-half-scale-mould.step'); r.TransferRoots(); sh=r.OneShape()
sol=[]; e=TopExp_Explorer(sh,TopAbs_SOLID)
while e.More():
    s=e.Current(); b=Bnd_Box(); BRepBndLib.Add_s(s,b); sol.append((s,b.Get())); e.Next()
def pick(f): return [s for s,b in sol if f(b)][0]
fus=pick(lambda b:b[0]<-80 and b[3]>80); wl=pick(lambda b:b[3]<-80 and b[0]<-1000); vl=pick(lambda b:b[3]<0 and b[5]>200)
def cut(shape,ax,val):
    a=AX[ax]; n=[0,0,0]; n[a]=1; o=[0,0,0]; o[a]=val
    sec=BRepAlgoAPI_Section(shape,gp_Pln(gp_Pnt(*o),gp_Dir(*n)),False); sec.Build(); pts=[]
    ex=TopExp_Explorer(sec.Shape(),TopAbs_EDGE)
    while ex.More():
        c=BRepAdaptor_Curve(TopoDS.Edge_s(ex.Current())); d=GCPnts_QuasiUniformDeflection(c,0.02)
        pts+= [[d.Value(k).X(),d.Value(k).Y(),d.Value(k).Z()] for k in range(1,d.NbPoints()+1)]; ex.Next()
    return np.array(pts)*2
def stat(name,new,orig,mask=None):
    t=cKDTree(orig); d,_=t.query(new)
    print(f"{name:22s} n={len(d):4d}  median {np.median(d):.2f}  p90 {np.percentile(d,90):.2f}  p98 {np.percentile(d,98):.2f}  max {d.max():.2f} mm (full scale)")
fids=[0,18,25,62,134,137,145,146,240,258]
for y in [525,275,-450,-650,-875,-1075]:
    stat(f"fuselage Y={y}",cut(fus,'y',y/2),np.vstack([p for _,p in section(fids,'y',y,0.05)]))
for x in [-375,-1200,-1600,-1850,-2020]:
    ids=[317] if x>-1000 else [336,338]
    stat(f"wing X={x}",cut(wl,'x',x/2),np.vstack([p for _,p in section(ids,'x',x,0.05)]))
for z in [125,275,390]:
    stat(f"vtail Z={z}",cut(vl,'z',z/2),np.vstack([p for _,p in section([223,224],'z',z,0.05)]))
