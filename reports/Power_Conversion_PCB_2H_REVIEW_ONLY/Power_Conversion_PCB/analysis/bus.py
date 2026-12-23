from place import *
import sys
sys.path.insert(0,'.deps')
from shapely.geometry import Polygon,Point,box,LineString
from shapely.ops import unary_union
from shapely import STRtree,prepare
s=Path('Power_Conversion_PCB.kicad_pcb').read_text(encoding='utf8')
metal=collections.defaultdict(list)
for z in s.split('\n\t(zone\n')[1:]:
 if '(filled_polygon' not in z:continue
 n=re.search(r'\(net "([^"]*)"',z)[1]
 for part in z.split('(filled_polygon')[1:]:
  xy=re.findall(r'\(xy ([-.\d]+) ([-.\d]+)\)',part.split('\n\t\t)')[0])
  if len(xy)>2:metal[n,re.search(r'\(layer "(.*?)"',part)[1]].append(Polygon([(float(x),float(y)) for x,y in xy]).buffer(0))
for k in metal:metal[k]=unary_union(metal[k]);prepare(metal[k])

from utilh import out
import math
P,V,T=json.load(open('auditboard.json'))

import numpy as np,scipy.sparse as sp,scipy.sparse.linalg as spl
from shapely import contains_xy
import csv
def solve(N,source,loads,I,pitch):
 n=next(x for x in set(y[2] for y in pads) if x.split('/')[-1]==N)
 vs=[(x,y) for net,x,y in V if net==n]
 hs=[i for i in pads if i[2]==n]
 allx=[h[3] for h in hs]+[v[0] for v in vs];ally=[h[4] for h in hs]+[v[1] for v in vs]
 x0=max(0,min(allx)-12);y0=max(0,min(ally)-12)
 x=np.arange(x0,min(240,max(allx)+15),pitch);y=np.arange(y0,min(180,max(ally)+15),pitch)
 count=0;rr=[];cc=[];gg=[];taps=collections.defaultdict(list);ports=[]
 pth=sorted(set(((u+a)/2,(v+b)/2) for r,num,net,u,v,a,b,h,d0,circ in hs if h))
 for l in ('F.Cu','In2.Cu','B.Cu'):
  objects=[metal.get((n,l),Polygon())]+[LineString([(u,v),(a,b)]).buffer(w/2) for k,ly,u,v,a,b,w in T if k==n and ly==l]
  for r,num,net,u,v,a,b,h,d0,circ in hs:
   if h or (l=='B.Cu' if r in back else l=='F.Cu'):objects.append(box(u,v,a,b))
  objects.extend(Point(u,v).buffer(.301) for u,v in vs)
  geom=unary_union(objects);mask=contains_xy(geom,x[None,:],y[:,None]);ids=np.full(mask.shape,-1,np.int32);ids[mask]=count+np.arange(mask.sum());count+=int(mask.sum())
  for i in [ids,ids.T]:
   kk=(i[:-1]>=0)&(i[1:]>=0);rr.append(i[:-1][kk]);cc.append(i[1:][kk]);gg.append(np.full(kk.sum(),(.035 if l=='In2.Cu' else .07)/.021))
  for r,num,net,u,v,a,b,h,d0,circ in hs:
   if h or (l=='B.Cu' if r in back else l=='F.Cu'):
    tap=ids[(y>=v)&(y<=b)][:,(x>=u)&(x<=a)].flatten()
    if not h or l=="F.Cu": taps[r].extend(tap[tap>=0])
  ports.append([ids[round((v-y0)/pitch),round((u-x0)/pitch)] for u,v in vs+pth])
 for a,b in zip(ports,ports[1:]):
  if len(a):rr.append(a);cc.append(b);gg.append(np.r_[np.full(len(vs),2/1.78),np.full(len(pth),2/.5)])
 R=np.concatenate(rr);C=np.concatenate(cc);g=np.concatenate(gg)
 assert min(R)>=0 and min(C)>=0
 A=sp.coo_matrix((np.r_[g,g,-g,-g],(np.r_[R,C,R,C],np.r_[R,C,C,R])),shape=(count,count)).tocsc()
 ii=np.zeros(count);ground=np.zeros(count,dtype=bool)
 for r in source:ground[taps[r]]=True
 for r in loads:
  assert taps[r],r
  ii[taps[r]]=loads[r]/len(taps[r])
 keep=~ground;z=np.zeros(count)
 z[keep]=spl.spsolve(A[keep][:,keep]+sp.eye(int(keep.sum()),format='csc')*1e-12,ii[keep])
 currents=(np.abs(z[np.array(ports[0],int)]-z[np.array(ports[2],int)])/1.78)[:len(vs)]
 avg=z@ii/I;print(N,round(avg,3),round(max(currents,default=0),3),count,flush=True)
 return dict(Net=N,Source='/'.join(source),Loads='/'.join(loads),A=I,Mesh_mm=pitch,Nodes=count,Drop_mV=round(avg,4),Loss_W=round(avg*I*.001,5),PeakVia_A_est=round(max(currents,default=0),3),ViasAbove50mA=sum(currents>.05))
out('calculations/BusDrop',[solve('VBUS_PROT',['Q2'],dict(Q3=3.6,Q7=13.3,U5=.6,U6=1.1,U7=1.4),20,.21)])
