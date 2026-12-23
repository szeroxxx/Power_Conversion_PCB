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
obs=[(None,box(*i[3:7]).buffer(.48)) for i in pads]
nets,jobs,holes=json.load(open('jobs.json'))
for x,y,r in holes:obs.append((None,Point(x,y).buffer(r+.6)))
for q in open('bestroutes.txt'):
 v=q.split();net=nets[int(v[1])-1]
 if v[0]=='V':obs.append((None,Point(int(v[2])/10,int(v[3])/10).buffer(.89)))
 else:
  l,x,y,a,b,w,_=map(int,v[2:]);obs.append((net,LineString([(x/10,y/10),(a/10,b/10)]).buffer(.46+w/2000)))
for n,x,y in json.load(open('extra.json')):obs.append((None,Point(x,y).buffer(.9)))
tree=STRtree([q[1] for q in obs]);ok=[a for a in json.load(open('bridge.json')) if a[1:]!=[169.0,92.28] and not a[0].endswith('SW2')]
def add(n,x,y,count,dist=4):
 oth='In1.Cu' if n in ['GND','MGND'] else 'In2.Cu' if n=='VBUS_PROT' or n.endswith('_CS') else 'B.Cu'
 if (n,'F.Cu') not in metal:return
 for _,i,j in sorted([(a*a+b*b,a,b) for a in range(-dist,dist+1) for b in range(-dist,dist+1)]):
  u=round(x+i*.82,2);v=round(y+j*.82,2);p=Point(u,v)
  if not metal[n,'F.Cu'].contains(p) or not (51<u<60 and 76.6<v<88.6):continue
  if any(obs[q][0]!=n for q in tree.query(p,predicate='intersects')):continue
  if any((u-a)**2+(v-b)**2<.65 for k,a,b in ok):continue
  ok.append([n,u,v]);count-=1
  if not count:break


n=next(n for n in nets if n.endswith('JET_SW2'))
for x,y in [(55.7,80.5),(56.5,86.8)]:add(n,x,y,5,3)
print(ok[59:])
json.dump(ok,open('bridge.json','w'))
