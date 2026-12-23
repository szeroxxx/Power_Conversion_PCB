for ref in ['U9','U10','U11','U12','U13','U17','U18']:
 x,y,z=pos[ref];n=m[ref][2]['5']
 a,b=rot(-2.35,-6.4,z);c,h=rot(2.35,-1.18,z)
 zone(n,F,x+min(a,c),y+min(b,h),x+max(a,c),y+max(b,h),10,.18,.16)
for ref,n in [('L3','MCU_9V'),('L4','LOGIC_5V'),('L5','LED_5V')]:
 x,y,z=pos[ref]
 zone(n,F,x-10,y-4.5,x-1.6,y+4.5,9,.19)
for n,x,y in json.load(open('extra.json')):vi(n,x,y)
for mo,x,y,flip in [(1,157,86,1),(0,92,83,-1)]:
 n=next(n for n in nets if n.endswith('/'+('MOT' if mo else 'JET')+'_CS'))
 def strip(l,i,j,a,b,pr=10):
  zone(n,l,x+min(i*flip,a*flip),y+min(j*flip,b*flip),x+max(i*flip,a*flip),y+max(j*flip,b*flip),pr,.19,.19)
 strip('In2.Cu',9,-.4,47,13.7)
 strip(F,9.4,.4,13.45,12.8)
 strip(F,41.65,.4,46.9,11.5)
 strip(F,10,5.95,45,8.15,11)
zone(next(n for n in nets if n.endswith('JET_SW2')),'In2.Cu',55.5,78.1,58.25,88.4,14,.23,.24)
if Path('bridge.json').exists():
 for n,x,y in json.load(open('bridge.json')):vi(n,x,y)

