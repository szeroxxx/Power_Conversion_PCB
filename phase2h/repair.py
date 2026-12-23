import pcbnew as p
from pathlib import Path
base='Power_Conversion_PCB.kicad_pcb'
b=p.LoadBoard(str(Path('../snapshots/031-2H-before-switch-review',base).resolve()))
pt=lambda x,y:p.VECTOR2I(p.FromMM(x),p.FromMM(y))
for i in list(b.GetTracks()):
 n=i.GetNetname()
 if n.endswith('MOT_GH1'):
  net=i.GetNet()
  if p.ToMM(i.GetStart().y)<92:b.Remove(i)
 if n.endswith('MOT_SW1') and 85.9<p.ToMM(i.GetStart().y)<86.4 and (isinstance(i,p.PCB_VIA) or i.GetLayer()==p.B_Cu):b.Remove(i)
for x,y in [(175.95,79.1),(175.8,92.1)]:
 v=p.PCB_VIA(b);v.SetPosition(pt(x,y));v.SetWidth(p.FromMM(.6));v.SetDrill(p.FromMM(.3));v.SetNet(net);b.Add(v)
for f,x,y,u,v in [(0,174.8,79.1,175.95,79.1),(31,175.95,79.1,175.95,91.95),(31,175.95,91.95,175.8,92.1)]:
 a=p.PCB_TRACK(b);a.SetNet(net);a.SetLayer(p.B_Cu if f else p.F_Cu);a.SetStart(pt(x,y));a.SetEnd(pt(u,v));a.SetWidth(p.FromMM(.3));b.Add(a)
p.SaveBoard(str(Path(base).resolve()),b)
