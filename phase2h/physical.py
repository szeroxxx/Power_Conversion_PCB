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
vc=collections.Counter(n for n,x,y in V)
out('reports/ZoneArea',[dict(Net=n,Layer=l,Fill_mm2=round(i.area,2),ThroughViasAllLayers=vc[n]) for (n,l),i in metal.items()])
th=[]
for r in ['F1','Q1','Q2','R1','D1']+['U'+str(i) for i in range(1,22)]+['Q'+str(i) for i in range(3,15)]+['L'+str(i) for i in range(1,6)]+['J'+str(i) for i in range(1,20)]+['R16','R17','R25','R26','R27']:
 x,y,z=pos[r];radius=15 if r in ['Q2','F1'] else 8;disk=Point(x,y).buffer(radius)
 nn=set(m[r][2].values())
 areas=[round(sum(i.intersection(disk).area for (n,l),i in metal.items() if l==ly and n in nn),2) for ly in ['F.Cu','In1.Cu','In2.Cu','B.Cu']]
 k=collections.Counter(n for n,a,b in V if n in nn and (a-x)**2+(b-y)**2<radius**2)
 th.append(dict(Ref=r,Radius_mm=radius,Front_mm2=areas[0],In1_mm2=areas[1],In2_mm2=areas[2],Back_mm2=areas[3],LocalVias=sum(k.values()),ByNet=str(dict(k))))
out('calculations/Spreading',th)
print(th[:4])
cu=[]
for n,I,w,h,l in [('Input pair per leg',20,10,.07,100),('In2 trunk',20,36,.035,140),('Motor distribution',12,8,.07,100),('In2 auxiliary motor trunk',12,22,.035,105),('In2 logic strip',3,10,.035,115),('CS assist shared with top',7,13,.035,33),('LED',4,2,.07,40),('Jetson or motor branch',3,1.5,.07,50),('STM32',1,.6,.07,45),('Logic per output',.5,.4,.07,30),('NT1 bridge',15,8,.07,8),('Brake on pulse',6.7,2.4,.07,30)]:
 dt=((I/(.048 if h==.07 else .024))/(w*h/.0254**2)**.725)**(1/.44);drop=I*.021*l/(w*h)
 cu.append(dict(Path=n,A=I,EffectiveWidthAssumed_mm=w,Cu_um=round(h*1000),LengthAssumed_mm=l,Drop_mV=round(drop,3),Loss_W=round(drop*I/1000,4),Rise_K_screen=round(dt,2),ParallelViasIfFullTransfer=math.ceil(I/.75)))
out('calculations/Copper',cu)
print([(i['Net'],i['ThroughViasAllLayers'])for i in __import__('csv').DictReader(open('reports/ZoneArea.csv',encoding='utf-8-sig')) if 'PASS_D' in i['Net']])
