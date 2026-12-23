from place import *
from math import *
from collections import defaultdict
out=open('jobs.txt','w')
def say(*z):print(*z,file=out)
nets=sorted(set(p[2] for p in pads));ids={n:i+1 for i,n in enumerate(nets)}
by=defaultdict(list);jobs=[]
mounts=[(6,24,4.35),(234,6,4.35),(6,174,4.35),(234,174,4.35),(6,145,2.25),(234,56,2.25),(6,34,1.9),(234,45,1.9),(234,165,1.9)]
for x,y,r in mounts:say(0,998,7,x,y,x,y,r,1)
for r,n,net,a,b,c,h,dx,dy,circ in pads:
 x=(a+c)/2;y=(b+h)/2
 rad=(c-a)/2 if circ else 0
 shape=[x,y,x,y] if circ else [a,b,c,h]
 say(0,ids[net],7 if dx else (2 if r in back else 1),*shape,rad,1)
 if r in ['U3','U4','U5','U6','U7','U2'] and n and 'unconnected' not in net:
  ux,uy,_=pos[r]
  if b<h and c-a>h-b and abs(x-ux)>1.3:say(0,ids[net],1,a-(.55 if x<ux else 0),b,c+(.55 if x>ux else 0),h,0,0)
  if h-b>c-a and abs(y-uy)>1.3:say(0,ids[net],1,a,b-(.6 if y<uy else 0),c,h+(.6 if y>uy else 0),0,0)
 if n:by[net].append((r,n,round(x*10),round(y*10),7 if dx else (2 if r in back else 1)))
# Reserve solder and copper bridges.
for x,y,r in [(138,28,0)]:
 say(0,987,1,x-.04,y-3.95,x+.04,y+3.95,0,1)
for a,b in [(79.15,80.42),(81.58,82.85)]:say(0,982,1,a,8.55,b,9.75,.14,1)
planes={'GND':1,'MGND':2,'VBUS_PROT':3,'MOT_18V':4,'JET_19V':4,'LOGIC_5V':4,'MCU_9V':4,'LED_5V':4}
def size(n):
 s=n.split('/')[-1]
 if s in ['BAT_IN','BAT_FUSED','BAT_REV','PASS_D','VBUS_PROT']:return 2.8
 if s in ['MOT_18V','MOT_CS','MOT_SW1','MOT_SW2','MOT_ISNS_P']:return 2.4
 if s in ['LED_5V','NEOPIXEL','JETSON','JET_CS','JET_19V','LOGIC_5V','JET_ISNS_P','JET_SW1','JET_SW2','N_SW','L_SW'] or s.startswith('MOTOR_') or re.fullmatch('BR._SW',s):return 1.2
 if s in ['MCU_9V','STM32','S_SW']:return .8
 if s.startswith('BTS_') or s=='ULTRASONIC':return .5
 if '_G' in s or 'VCC' in s or 'BS' in s or 'BOOT' in s:return .3
 return .2
def coord(p):return (p[2],p[3])
def push(n,p,q,mode,w,prio):
 jobs.append([prio,n,*coord(p),*coord(q),mode,w,q[4]+(8 if p[4]==2 else 0),p[0]+'.'+p[1],q[0]+'.'+q[1]])
def group(p):return (p[0],p[1])
for n,pts in by.items():
 w=size(n)
 if n in planes:
  seen=set()
  for p in pts:
   r,nn,x,y,k=p
   if k==7 or group(p) in seen:continue
   seen.add(group(p))
   if r=='Q2' and nn=='3':continue
   if k==2 and planes[n]==4 and n not in ('LOGIC_5V','MOT_18V'):continue
   wide= r.startswith(('Q','L','NT')) or r in ['R16','R25','R26','R27','R17','D1'] or (r.startswith('C') and max(d[m[r][0]][1])>=2)
   if r.startswith('U') and (9<=int(r[1:])<=21):
    ww=.6 if nn=='5' else .2;pr=2.3
   elif r in ['U3','U4','U5','U6','U7'] or r.startswith('U'):ww=.3;pr=2.65
   else:ww=1.2 if wide else .4;pr=2.4 if wide else 3.8
   push(n,p,p,planes[n],ww,pr)
  continue
 # nearest spanning edges, including multiple pads of same node if physically separate
 connected=pts[:1];remaining=pts[1:]
 while remaining:
  dd,p,q=min((hypot(p[2]-q[2],p[3]-q[3]),p,q) for p in connected for q in remaining)
  connected.append(q);remaining.remove(q)
  if group(p)==group(q) and dd<29:continue
  if p[4]==7:p,q=q,p
  pr=1.0 if w>=2 else 1.8 if w>=.6 else 2.7 if dd<55 else 3.1 if dd<100 else 4.5 if dd<200 else 6
  if n in ['BAT_REV'] and dd>200:pr=5;w=.3
  if 'KELVIN' in n:pr=1.9
  if n.split('/')[-1].endswith(('ISNS_P','_CS')) and (p[0].startswith('U') or q[0].startswith('U')):w=.2;pr=4
  if p[0] in ['U3','U4','U5','U6','U7'] or q[0] in ['U3','U4','U5','U6','U7']:pr=min(pr,2.25)
  if n=='BAT_REV' and 'TP51' in [p[0],q[0]]:w=.8;pr=1.6
  if 'BR' in n and p[0].startswith('R') and w>=1:w=.25
  if p[0].startswith('TP') or q[0].startswith('TP'):pr=4.8;w=.25
  if n.startswith('MOTOR_') and w<.5 and not (p[0].startswith(('R','TP')) or q[0].startswith(('R','TP'))):w=1.2
  push(n,p,q,0,w,pr+dd/100000)
# Power copper links and high-current transition arrays
def via(n,x,y):say(2,ids[n],round(x*10),round(y*10))
for y in [25,26,27,28,29,30,31]:
 for x in [133.2,132.2]:via('GND',x,y)
 for x in [142.8,143.8]:via('MGND',x,y)
for y in [19.6,20.6,21.6,22.6,23.6,24.6,25.6,26.6]:
 for x in [110,111,112,113]:via('VBUS_PROT',x,y)
for x in [91,92,93,94,95,96,97,98,99,100,101]:
 for y in [13.9,24.1]:via('/01_Input_Protection/PASS_D',x,y)
for n,pts in by.items():
 if n not in ('GND','MGND','VBUS_PROT','MOT_18V','JET_19V','LED_5V','LOGIC_5V'):continue
 for r,num,x,y,k in pts:
  if k==7 or r not in ['R16','R17','R25','R26','R27','Q3','Q7','Q11','Q12','Q13','Q14','D1','Q4','Q8']:continue
  for dx,dy in [(2.6,0),(-2.6,0),(0,-2.4),(0,2.4),(0,-3.5),(0,3.5)]:via(n,x*.1+dx,y*.1+dy)
# Q2 source to bulk
push('VBUS_PROT',by['VBUS_PROT'][0],by['VBUS_PROT'][0],0,1,0) if False else None
for n,r,s in []:
 push(n,next(p for p in by[n] if p[0]==r),next(p for p in by[n] if p[0]==s),0,.25 if r=='R96' else .5,1.1)
for i,j in enumerate(jobs):j.append(i+1)
if Path('order.json').exists():
 for k,v in json.load(open('order.json')).items():jobs[int(k)-1][0]=v
for j in sorted(jobs):
 pr,n,x,y,a,b,mode,w,ly,r,s,i=j
 say(1,i,ids[n],x,y,a,b,mode,w,ly)
json.dump([nets,jobs,mounts],open('jobs.json','w'))
print(len(jobs))
