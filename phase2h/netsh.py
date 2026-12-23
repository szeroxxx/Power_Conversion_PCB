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


from utilh import rd
nets=sorted(set(n for a,b,c in m.values()for n in c.values() if not n.startswith('unconnected-')))
a=[]
for n in nets:
 key=n.split('/')[-1]
 big=any(y['Net']==n for y in rd('reports/ZoneArea'))
 if re.search('_(GH|GL|BS)[12]$',key):cat,t='Gate / bootstrap',2
 elif 'SW' in key and 'ADC' not in key:cat,t='Switch copper',None
 elif big:cat,t='Power / return',None
 elif key=='HS_GOOD':cat,t='Open drain distribution',20
 elif re.search('ADC|KELVIN|_FB|_COMP|FB_TOP|_SENSE',key):cat,t='Analog',5
 else:cat,t='Local bias, control or DC',20
 lengths=collections.Counter();planes=collections.Counter();split=False
 for nn,l,x,y,u,v,w in T:
  if nn!=n:continue
  line=LineString([(x,y),(u,v)]);lengths[l]+=line.length
  split|=min(x,u)<138<=max(x,u)
  for lref in ['In1.Cu','In2.Cu']:
   for g in ['GND','MGND']:
    planes[lref]+=metal[g,lref].intersection(line).length
 nv=sum(r[0]==n for r in V)
 L=sum(lengths.values())+1.6*nv
 a.append(dict(Net=n,Type=cat,Top_mm=round(lengths['F.Cu'],2),Bottom_mm=round(lengths['B.Cu'],2),Vias=nv,Tree_mm=round(L,2),SixFlights_ns=round(.0438*L,3),AssumedEdge_ns=t or '',L2_ground_projection_mm=round(planes['In1.Cu'],2),L3_ground_projection_mm=round(planes['In2.Cu'],2),Crosses_x138=split,Review='DC / loop area' if not t else ('Lumped screen' if .0438*L<t else 'Review edge')))
out('reports/SignalAudit',a)
for c in sorted(set(x['Type']for x in a)):
 i=max([i for i in a if i['Type']==c],key=lambda x:x['Tree_mm'])
 print(c,i['Net'],i['Tree_mm'],i['SixFlights_ns'])
for x in a:
 if x['Crosses_x138'] and x['AssumedEdge_ns'] or re.search('BAT_ADC|ADC_SW|KELVIN|_FB$|_COMP$',x['Net']): print(list(x.values())[:10])
