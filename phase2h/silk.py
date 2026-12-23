obst={}
for bot in [False,True]:
 obst[bot]=[(x-.18,y-.18,u+.18,v+.18) for r,(x,y,u,v) in boxes.items() if (r in back)==bot or r.startswith(('J','F')) or r in ('C4','C5')]+[(x-r,y-r,x+r,y+r) for x,y,r in holes]
labels=[]
def lab(t,x,y,h=1,angle=0,back=False,search=0,force=False):
 occ=obst[back];h=max(.8,h)
 w=sum(.5 if c in " .:I1|/+-" else .94 for c in t)*h+.6
 w=max(w,len(t)*h*.88+.45)
 dx,dy=(w/2,h*.72+.18) if angle==0 else (h*.72+.18,w/2)
 for _,i,j in sorted((i*i+j*j,i,j) for i in range(-search,search+1) for j in range(-search,search+1)):
  a,b=x+i*.5,y+j*.5
  if min(a-dx,b-dy,240-a-dx,180-b-dy)<.55:continue
  if not force and any(a-dx<r and a+dx>l and b-dy<bot and b+dy>u for l,u,r,bot in occ):continue
  occ.append((a-dx-.18,b-dy-.12,a+dx+.18,b+dy+.12))
  lay='B.SilkS' if back else 'F.SilkS'
  add.append(f'(gr_text "{t}"(at {a:.3f} {b:.3f} {angle})(layer "{lay}")(effects(font(size {h} {h})(thickness {min(.23,round(h*.17,3))}))'+('(justify mirror)' if back else '')+'))')
  labels.append([t,a,b,h,angle,lay]);return True
 return False
def title(t,x,y,h=.94,angle=0):
 if not lab(t,x,y,h,angle,False,8):print('omitted',t)
title('J1 6S 22.2V 20A  1-3 RET 4-6 +',19,19,.91)
title('F1   MAXI   25A',49,15,1.05)
title('J2  BAT_ADC',8,39,.87)
title('1 SIG   2 RET   3 REF',10,59,.84)
title('J3   JETSON',8,79,1)
title('19V  3A   1+  2-',9,92,.91)
title('J5   NEOPIXEL',8,119,.9)
title('5V  4A   1-  2+',9,133,.94)
title('J4  STM32',121,2.5,.85)
title('9V 1A  1+ 2-',121,5,.8)
for x,i in zip([17,38,59,80,101,122],[8,9,10,13,14,15]):
 title('J%d  '%i+('BTS'+str([8,9,10,13,14].index(i)+1) if i!=15 else 'ULTRASONIC'),x,166,.86)
 title('5V 0.5A  1+ 2-',x,168.5,.83)
for i,x in enumerate([152,200,179,224]):
 top=i<2;xx=x+(21 if top else -21);a=13 if top else 167
 title('J%d  M%d   18V 3A'%([6,7,11,12][i],i+1),x,a,.8)
 title('1-2 RET   3+',x,a+(1.9 if top else -1.9),.78)
 title('J%d  BR%d   1+ 2SW'%(16+i,i+1),xx,a,.78)
title('POWER CONVERSION    /    6S',43,105,1.65)
title('REV 2H    +    2026-12-22    +    ENGINEERING SAMPLE',44,109,.86)
title('HOT TAB    /    PASS_D',101,3,.93)
title('MOTOR POWER    /    MGND',184,56,1.26)
title('Q2  LATCH OFF    /    CYCLE INPUT',99,39,.87)
title('STAR',137,21,.89)
for i in range(1,52):
 r='TP'+str(i);x,y,z=pos[r]
 t=m[r][1].replace('MOTOR_','M').replace('BTS_LOGIC_','B').replace('VBUS_PROT','BUS').replace('BAT_REV','REV').replace('HS_GOOD','PGD')
 if t.endswith(('AUX','FLT')):t=t[-3:]
 if not lab(t,x,y+2.2,.78,0,False,5):lab(r,x,y+2,.75,0,False,4)
lab('C6 C7',130,18,.8,0,False,7)
for r in sorted(pos,key=lambda a:(a not in ['C6','C7'],a[0] in 'CR',a)):
 if r in ('C6','C7') or r.startswith(('J','F','TP','NT')):continue
 x,y,z=pos[r];a,b,c,e=boxes[r]
 bot=r in back
 if lab(r,x,e+1.1,.8,0,bot,2) or lab(r,x,b-1.1,.8,0,bot,2):continue
 if not lab(r,x,y,.8,0,bot,12) and not lab(r,x,y,.8,90,bot,13) and not lab(r,x,y,.8,0,bot,19):print('unlabelled',r)
lab('POWER CONVERSION PCB    /    6S Li-ion    /    REV 2H    /    PROTOTYPE ONLY',104,91,1.25,0,True,8)
lab('MAIN FUSE 25A     +     NO HOT PLUG     +     BATTERY 18.0 - 25.2 VDC',105,95,.96,0,True,8)
lab('BOTTOM    /    2026-12-22    /    8mm STANDOFF MIN',109,99,.96,0,True,8)
json.dump(labels,open('labels.json','w'))
print(len(labels),'labels')
