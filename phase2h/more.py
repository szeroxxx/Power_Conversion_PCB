from place import *
import sys
sys.path.insert(0,'.deps')
from shapely.geometry import Polygon,Point,box,LineString
from shapely.ops import unary_union
from shapely import STRtree,prepare
s=Path('copper.kicad_pcb').read_text(encoding='utf8')
metal=collections.defaultdict(list)
for z in s.split('\n\t(zone\n')[1:]:
 if '(filled_polygon' not in z:continue
 n=re.search(r'\(net "([^"]*)"',z)[1]
 for part in z.split('(filled_polygon')[1:]:
  xy=re.findall(r'\(xy ([-.\d]+) ([-.\d]+)\)',part.split('\n\t\t)')[0])
  if len(xy)>2:metal[n,re.search(r'\(layer "(.*?)"',part)[1]].append(Polygon([(float(x),float(y)) for x,y in xy]).buffer(0))
for k in metal:metal[k]=unary_union(metal[k]);prepare(metal[k])
obs=[(None,box(*i[3:7]).buffer(.51)) for i in pads]
nets,jobs,holes=json.load(open('jobs.json'))
for x,y,r in holes:obs.append((None,Point(x,y).buffer(r+.6)))
for q in open('bestroutes.txt'):
 v=q.split();net=nets[int(v[1])-1]
 if v[0]=='V':obs.append((None,Point(int(v[2])/10,int(v[3])/10).buffer(.89)))
 else:
  l,x,y,a,b,w,_=map(int,v[2:]);obs.append((net,LineString([(x/10,y/10),(a/10,b/10)]).buffer(.48+w/2000)))
tree=STRtree([q[1] for q in obs]);ok=[]
def add(n,x,y,count,dist=4):
 oth='In1.Cu' if n in ['GND','MGND'] else 'In2.Cu' if (n=='VBUS_PROT' or n.endswith(('_CS','JET_SW2'))) else 'B.Cu'
 if (n,'F.Cu') not in metal or (n,oth) not in metal:return
 for _,i,j in sorted([(a*a+b*b,a,b) for a in range(-dist,dist+1) for b in range(-dist,dist+1)]):
  u=round(x+i*.9,2);v=round(y+j*.9,2);p=Point(u,v)
  if n.endswith('JET_SW2') and (v<82)!=(y<82):continue
  if not metal[n,'F.Cu'].contains(p) or not metal[n,oth].contains(p):continue
  if any(obs[q][0]!=n for q in tree.query(p,predicate='intersects')):continue
  if any((u-a)**2+(v-b)**2<.8 for k,a,b in ok):continue
  ok.append([n,u,v]);count-=1
  if not count:break
for x,y in [(69,9),(65,10),(51,8),(40,9),(22,12)]:add('BAT_FUSED' if x>47 else 'BAT_IN',x,y,6)
for x,y in [(96,12),(96,26),(88,10)]:add('/01_Input_Protection/PASS_D',x,y,6)
for x,y in [(108,17),(119,25),(172,76),(78,96),(116,60),(80,123),(124,123)]:add('VBUS_PROT',x,y,9)
for x,y in [(209,79),(214,85),(218,74)]:add('MOT_18V',x,y,7)
for r in ['U9','U10','U11','U12','U13','U17','U18']:
 x,y,z=pos[r];n=m[r][2]['5'];a,b=rot(0,-2.35,z)
 add(n,x+a,y+b,4)
for r in ['U3','U4','U5','U6','U7','U9','U10','U11','U12','U13','U17','U18','Q11','Q12','Q13','Q14','Q1','D1','R25','R16','R1']:
 x,y,z=pos[r];add('GND' if x<138 else 'MGND',x,y,7,7)
for i in range(1,5):
 n=next(k for k in nets if k.endswith('/BR'+str(i)+'_SW'))
 x,y,z=pos['Q'+str(10+i)];add(n,x+(3 if i>2 else -3),y,6,6)
for r in ['Q8','Q10','R25','Q4','Q6','R16']:
 x,y,z=pos[r];n=m[r][2]['1'];a=len(ok);add(n,x+(3 if r in ('Q10','Q4','R16') else -3),y,17 if r in ['Q8','Q10','R25'] else 7,6);print(r,len(ok)-a)
n=next(n for n in nets if n.endswith('JET_SW2'))
for x,y in [(56.25,80.5),(56.25,86.8)]:add(n,x,y,6,3)
for r in ('C10','C28','C29','C30','C52','C64','C79'):
 x,y,z=pos[r];add('VBUS_PROT',x,y,3,4)
print(len(ok),collections.Counter(i[0] for i in ok));json.dump(ok,open('extra.json','w'))
