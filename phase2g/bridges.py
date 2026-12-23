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

P,V,T=json.load(open('auditboard.json'))
for (n,l),z in metal.items():
 if l!='F.Cu' or n in ['GND','MGND','VBUS_PROT']:continue
 a=[i for i in pads if i[2]==n and not i[0].startswith(('TP','C','D')) and (not i[0].startswith('R') or i[0] in ['R16','R17','R25','R26','R27','R1'])]
 po=unary_union([z]+[box(*i[3:7]) for i in a]+[LineString([(x,y),(x1,y1)]).buffer(w/2) for net,ly,x,y,x1,y1,w in T if net==n and ly==l])
 def pathgap(w):
  b=po.buffer(-w/2)
  if b.is_empty:return []
  return [list(set(i[0] for i in a if q.intersects(box(*i[3:7]).buffer(w/2+.01)))) for q in getattr(b,'geoms',[b]) if q.area>1]
 print(n.split('/')[-1],round(z.area),pathgap(.35),pathgap(1.1))

