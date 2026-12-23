for ref in ['U9','U10','U11','U12','U13','U17','U18']:
 x,y,z=pos[ref];n=m[ref][2]['5']
 a,b=rot(-2.35,-6.4,z);c,h=rot(2.35,-1.18,z)
 zone(n,F,x+min(a,c),y+min(b,h),x+max(a,c),y+max(b,h),10,.18,.16)
for ref,n in [('L3','MCU_9V'),('L4','LOGIC_5V'),('L5','LED_5V')]:
 x,y,z=pos[ref]
 zone(n,F,x-10,y-4.5,x-1.6,y+4.5,9,.19)
for n,x,y in json.load(open('extra.json')):vi(n,x,y)

