from extract import *
b=p.LoadBoard(str(Path(base+'.kicad_pcb').resolve()))
sides={};parts={};vias=[];tracks=[]
for f in b.GetFootprints():
 r=f.GetReference();sides[r]='BOTTOM' if f.IsFlipped() else 'TOP';models=[m.m_Filename for m in f.Models()]
 a=[[i.GetNumber(),i.GetNetname(),round(p.ToMM(i.GetX()),4),round(p.ToMM(i.GetY()),4),p.ToMM(i.GetDrillSizeX()),p.ToMM(i.GetDrillSizeY()),p.ToMM(i.GetSizeX()),p.ToMM(i.GetSizeY())] for i in f.Pads()]
 fp=f.GetFPIDAsString()
 parts[r]=[fp,f.GetValue(),a,models,sum(i.GetLayer() in [p.F_CrtYd,p.B_CrtYd] for i in f.GraphicalItems()),bool(f.IsDNP()),f.GetField('MPN').GetText() if f.GetField('MPN') else '']
for i in b.GetTracks():
 n=i.GetNetname()
 if isinstance(i,p.PCB_VIA):vias.append([n,p.ToMM(i.GetX()),p.ToMM(i.GetY())])
 else:tracks.append([n,b.GetLayerName(i.GetLayer()),*[p.ToMM(x) for x in (i.GetStart().x,i.GetStart().y,i.GetEnd().x,i.GetEnd().y,i.GetWidth())]])
json.dump(sides,open('sides.json','w'));json.dump([parts,vias,tracks],open('auditboard.json','w'))
print(len(parts),len(vias),len(tracks))
