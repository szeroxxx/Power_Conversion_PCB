import json,math,re,sys,collections
from pathlib import Path
m,d=json.load(open('geometry.json'))
pos={};boxes={};pads=[]
back={'U8','U22','U23','K1','C94','C152','C153','R125','R126','R124','C151'}
def include(t,*nums):back.update(t+str(n) for n in nums)
include('R',*range(40,46),*range(159,172),8,9,18,19,28,29,32,33,36,37)
include('U',*range(32,53))
for j in range(13):include('R',*range(46+6*j,50+6*j))
for j in range(4):
 include('U',24+2*j);include('R',129+8*j,130+8*j,131+8*j)
include('D',6,7,8,9,10)
include('C',10,28,29,30,52,64,79)
for j in (95,99,103,107,112,117,121,125,129,134,139,143,147):include('C',j+1,j+2)
# update value cache from frozen project
import xml.etree.ElementTree as ET
for c in ET.parse('reports/Nets.xml').findall('.//comp'):m[c.get('ref')][1]=c.findtext('value')
def rot(x,y,z):
 return [(x,y),(y,-x),(-x,-y),(-y,x)][int(z/90)%4]
def put(r,x,y,z=0):
 assert r not in pos,r
 x,y=round(x,3),round(y,3)
 pos[r]=(x,y,z%360)
 def tr(b):
  if r in back:b=[b[0],-b[3],b[2],-b[1]]
  a,c=rot(*b[:2],z);u,v=rot(*b[2:],z)
  return [round(t,4) for t in (x+min(a,u),y+min(c,v),x+max(a,u),y+max(c,v))]
 fp,val,nets=m[r];ps,box=d[fp];boxes[r]=tr(box)
 for n,a,b,c,h,dx,dy,circ in ps:
  pads.append([r,n,nets.get(n,'@'+r),*tr([a,b,c,h]),dx,dy,circ])
def group(x,y,z=0):
 def loc(r,a,b,ang=0):
  dx,dy=rot(a,b,z);put(r,x+dx,y+dy,z+ang)
 return loc
def seq(f,k,i,items):
 for j,t in enumerate(items):f(k+str(i+j),*t)
def build():
 seq(put,'J',1,[(13,6),(5,50,90),(5,86,90),(132,5,180),(5,126,90)])
 for i,x in enumerate([17,38,59,80,101,122]):
  put('J'+str([8,9,10,13,14,15][i]),x-1.25,174)
 put('F1',50,8)
 put('Q1',73,11)
 put('D1',77,20)
 put('U1',66,19);put('C1',61.5,19,90)
 put('R1',81,10,0);put('Q2',100,19,180)
 put('U2',82,28,180)
 seq(put,'R',2,[(74,25),(74,27),(74,30),(74,32),(84,32),(89,36)])
 seq(put,'C',2,[(84,16,90),(79,32),(119,14.5),(119,32),(116.5,23.5,0),(122,23.5,0)])
 # bank
 put('NT1',138,28)
 seq(put,'TP',1,[(28,20),(127,23),(94,36),(132,28),(142,36)])
 if 'TP51' in m:put('TP51',70,16)
 seq(put,'D',6,[(74.5,53,180),(116,73.8,180),(124,136.8,180),(80,136.8,180),(165,117)])
 put('R124',170,117);put('C151',174,117)
 # monitor
 put('U8',38,50);put('U22',21,54);put('U23',28,47);put('K1',16,46,180)
 seq(put,'R',40,[(47,54,-90),(42,53,-90),(42,47,-90),(34,45),(16,52),(12,40,-90)])
 seq(put,'C',152,[(21,50),(27,53)])
 seq(put,'R',125,[(25,56),(29,41)])
 put('C94',38,45);put('TP11',11,49)
 def ef(u,c,r,tp,x,y,z,cl=0,motor=False):
  f=group(x,y,z);f('U'+str(u),0,0)
  seq(f,'R',r,[(-4.4,-4.6),(-4.4,-2.4),(-4.4,0),(-4.4,2.2),(5,-1),(5,1.2)])
  seq(f,'C',c,[(0,-3.35,180),(3.9,2.35),(3.9,-2.35),(0,3.5,0)]+([(0,7,0)] if motor else []))
  seq(f,'TP',tp,[(-7,4.3),(-3.9,4.3),(4.8,7.1)])
  ind=[9,10,11,12,13,14,15,16,17,18,19,20,21].index(u)
  f('R'+str(159+ind),-7.65,-.15,90)
  if not cl:f('U'+str(48+[9,12,13,17,18].index(u)),-8.45,4.6,180)
  if cl:seq(f,'U',cl,[(-8.45,4.6,180),(-8.55,-4.9,180)])
 ef(9,95,46,12,23,86,-90)
 ef(10,99,52,15,126.5,51,180,32)
 ef(11,103,58,18,23,126,-90,34)
 for i,x in enumerate([17,38,59,80,101,122]):
  ef([14,15,16,19,20,21][i],[117,121,125,139,143,147][i],[76,82,88,106,112,118][i],[27,30,33,42,45,48][i],x,154,0,36+i*2)
 for i in range(4):
  top=i<2;x=[152,200,179,224][i];y=25 if top else 155;z=180 if top else 0
  ef([12,13,17,18][i],[107,112,129,134][i],[64,70,94,100][i],[21,24,36,39][i],x,y,z,0,True)
  f=group(x,y,z)
  f('J'+str([6,7,11,12][i]),-4,18)
  f('J'+str(16+i),-23,18)
  seq(f,'C',154+3*i,[(-14.5,7,180),(-28,7,180),(-18,-11)])
  f('D'+str(12+2*i),-22,-2)
  f('Q'+str(11+i),-32,-2,180)
  f('D'+str(11+2*i),-23,-11)
  seq(f,'U',24+2*i,[(-21,-17),(-29,-12)])
  seq(f,'R',127+8*i,[(-12,-8),(-12,-10.4),(-17,-14),(-13,-13),(-13,-15.5),(-29,-17),(-30,-7),(-25,-7)])
 def bridge(u,x,y,z,mo):
  a,b=rot(27,23,z);h=group(x,y,z);f=group(x+a,y+b,z+90);f('U'+str(u),0,0)
  r=18 if mo else 8;c=31 if mo else 11
  seq(f,'R',r,[(-8,-6),(-8,-3.8),(-7,-2.1),(-11,-2.1),(-7,2),(-7,5),(-11,5)])
  if not mo:f('R15',-7,7.5)
  seq(f,'C',c,[(-7,0),(-11,0),(-7,9.8),(-11,2),(10,-6,90),(10,6,90),(7,2),(7,5)])
  seq(f,'D',4 if mo else 2,[(5,-10),(5,10)])
  f=h;f('L'+str(u-2),27,0)
  f('TP'+str(u+3),53,12)
  seq(f,'Q',7 if mo else 3,[(15,-5,180),(15,3),(40,-5,0),(40,3,180)])
  f('R'+str(25 if mo else 16),15,10,0)
  f('R'+str(26 if mo else 17),48,-6,180)
  if mo:f('R27',48,-11,180)
  seq(f,'C',25 if mo else 8,[(12+j*3.9,-13-i*6,90) for i in range(2 if mo else 1) for j in range(3)])
  seq(f,'C',39 if mo else 19,[(54+j*4,-9+6*i,90) for i in range(3 if mo else 2) for j in range(4 if mo else 3)][:11 if mo else 6])
 bridge(3,92,83,180,False)
 bridge(4,157,86,0,True)
 def buck(u,c,r,x,y,count):
  f=group(x,y);f('U'+str(u),0,0)
  seq(f,'R',r,[(5,4.7),(5,7),(-3,6),(1,6)])
  seq(f,'C',c,[(7,-4,180),(7,-8,180),(7,-12,180),(6,0),(-6,2),(-5,-1,180),(-4,9)])
  seq(f,'C',c+7,[(-23-4*(i%3),-10+6*(i//3),-90) for i in range(count-7)])
  f('L'+str(u-2),-14,-5,180)
  f('TP'+str(u+3),-20,6)
 buck(5,50,28,111,63,12);buck(6,62,32,119,126,15);buck(7,77,36,75,126,17)
build()
def overlaps():
 for r,(x,y,w,h) in boxes.items():
  if min(x,y,240-w,180-h)<.5:yield r,'edge'
  for q,(a,b,c,e) in boxes.items():
   if q<r and ((q in back)==(r in back) or q.startswith('J') or r.startswith('J') or r in ('Q2','F1','C4','C5') or q in ('Q2','F1','C4','C5')) and x<c+.08 and y<e+.08 and w>a-.08 and h>b-.08:yield r,q
if __name__=='__main__':
 print('Bottom',len(back),back-set(pos));json.dump(sorted(back),open('back.json','w'));print('unplaced',set(m)-set(pos));print('overlaps',list(overlaps())[:48])
 json.dump([pos,boxes,pads],open('places.json','w'))
