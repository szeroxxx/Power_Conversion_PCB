from pathlib import Path
import pcbnew as p,json,xml.etree.ElementTree as E,collections,csv,re
from math import *
lib=Path('C:/Program Files/KiCad/10.0/share/kicad/footprints')
base='Power_Conversion_PCB'
t=E.parse('reports/Nets.xml')
N={(a.get('ref'),a.get('pin')):n.get('name') for n in t.findall('.//net') for a in n.findall('node')}
def fpget(fp):
 l,n=fp.split(':')
 x=p.FootprintLoad(str(((Path('.') if l=='Review' else lib)/(l+'.pretty')).resolve()),n)
 assert x,fp
 x.SetFPIDAsString(fp)
 return x
def box(z):
 b=z.GetBoundingBox()
 return [round(p.ToMM(r),4) for r in (b.GetLeft(),b.GetTop(),b.GetRight(),b.GetBottom())]
data={}
def package(x):
 pads=[]
 for a in x.Pads():
  if not a.IsOnLayer(p.F_Cu):continue
  bb=box(a)
  pads.append([a.GetNumber(),*bb,round(p.ToMM(a.GetDrillSizeX()),3),round(p.ToMM(a.GetDrillSizeY()),3),a.GetShape()==p.PAD_SHAPE_CIRCLE])
 cr=[box(g) for g in x.GraphicalItems() if g.GetLayer()==p.F_CrtYd]
 if not cr:cr=[v[1:5] for v in pads]
 return [pads,[round(k(a[i] for a in cr),3) for i,k in enumerate([min,min,max,max])]]
def read():
 for c in t.findall('.//comp'):
  r=c.get('ref');fp=c.findtext('footprint')
  if fp not in data:data[fp]=package(fpget(fp))
  assert set(k[1] for k in N if k[0]==r)==set(x[0] for x in data[fp][0] if x[0]),r
 return {c.get('ref'):[c.findtext('footprint'),c.findtext('value'),{z:n for (r,z),n in N.items() if r==c.get('ref')}] for c in t.findall('.//comp')}
if __name__=='__main__':
 m=read()
 json.dump([m,data],open('geometry.json','w'))
 for r in ['U9','Q1','Q2','U5','J1','U3','NT1','L2','J6','J3','J5']:
  a,bb=data[m[r][0]];print(r,bb,' '.join(f'{n}:{(x+w)/2:.2f},{(y+h)/2:.2f}' for n,x,y,w,h,*_ in a) if r not in ['J3','J5'] else '')

