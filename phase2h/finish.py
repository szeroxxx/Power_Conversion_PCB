from place import *
import shutil,hashlib,collections
from math import *
nets,jobs,holes=json.load(open('jobs.json'))
N='Power_Conversion_PCB'
brd=Path('placed.kicad_pcb').read_text(encoding='utf8').rstrip()[:-1]
stack='(stackup'
for name,typ,t in [('F.SilkS','Top Silk Screen',0),('F.Paste','Top Solder Paste',0),('F.Mask','Top Solder Mask',.02),('F.Cu','copper',.07),('dielectric 1','prepreg',.1855),('In1.Cu','copper',.035),('dielectric 2','core',.93),('In2.Cu','copper',.035),('dielectric 3','prepreg',.1855),('B.Cu','copper',.07),('B.Mask','Bottom Solder Mask',.02),('B.Paste','Bottom Solder Paste',0),('B.SilkS','Bottom Silk Screen',0)]:
 stack+=f'(layer "{name}" (type "{typ}")'+(f'(thickness {t})' if t else '')+('(material "FR4")(epsilon_r 4.74)(loss_tangent 0.02)' if typ=='prepreg' else '(material "FR4")(epsilon_r 4.6)(loss_tangent 0.02)' if typ=='core' else '(material "Epoxy")(epsilon_r 3.8)(loss_tangent 0.025)' if 'Mask' in name else '')+')'
stack+='(copper_finish "ENIG")(dielectric_constraints yes))'
brd=re.sub(r'(CP_Radial_D12\.5mm_P5\.00mm.step"\s*\(offset\s*\(xyz 0 0 0\)\s*\)\s*\(scale\s*\(xyz 1 1 )1\)',r'\g<1>1.76)',brd)
brd=brd.replace('(setup','(setup '+stack,1)
settings=json.loads(Path('../snapshots/017-20261222-182110-before-2G/Power_Conversion_PCB.kicad_pro').read_text())
rules=settings['board']['design_settings']['rules']
rules.update(min_clearance=.15,min_track_width=.15,min_via_diameter=.60,min_through_hole_diameter=.30,min_via_annular_width=.15,min_hole_clearance=.25)
ns=settings['net_settings'];df=ns['classes'][0];df.update(clearance=.15)
for i,(name,pat,width) in enumerate([('BAT_20A',['BAT_IN','BAT_FUSED','BAT_REV','*/PASS_D'],5),('BUS_20A',['VBUS_PROT'],5),('MOTOR_TRUNK_12A',['MOT_18V','*/MOT_ISNS_P','*/MOT_CS'],3.6),('MOTOR_BRANCH_3A',['MOTOR_*','*/BR?_SW'],1.2),('JETSON_3A',['JETSON','JET_19V'],1.2),('NEOPIXEL_4A',['NEOPIXEL','LED_5V'],1.5),('STM32_1A',['STM32','MCU_9V'],.6),('LOGIC_0P5A',['BTS_LOGIC_*','ULTRASONIC','LOGIC_5V'],.5),('ADC_SIGNAL',['*ADC*','REF3V3'],.2),('GND',['GND'],1),('MGND',['MGND'],1),('CONTROL',['*'],.2)]):
 ns['classes'].append(dict(df,name=name,priority=i,track_width=width))
 for v in pat:ns['netclass_patterns'].append(dict(netclass=name,pattern=v))
Path(N+'.kicad_pro').write_text(json.dumps(settings,indent=2))
add=[];vias=[];traces=[]
seen=set()
def tr(n,l,x,y,a,b,w):
 key=(n,l,*sorted([(x,y),(a,b)]),w)
 if key in seen:return
 seen.add(key)
 add.append(f'(segment(start {x} {y})(end {a} {b})(width {w})(layer "{l}")(net "{n}"))');traces.append((n,l,x,y,a,b,w))
def vi(n,x,y):
 add.append(f'(via(at {x} {y})(size 0.60)(drill 0.30)(layers "F.Cu" "B.Cu")(net "{n}"))');vias.append((n,x,y))
for line in ([] if 'placement' in sys.argv else open('bestroutes.txt')):
 z=line.split();n=nets[int(z[1])-1];args=[int(i) for i in z[2:]]
 if z[0]=='T':
  l,x,y,a,b,w,k=args;tr(n,['F.Cu','B.Cu','In2.Cu'][l],x/10,y/10,a/10,b/10,w/1000)
 else:
  x,y,k=args
  if (x,y) not in [(799,836),(1691,854)]:vi(n,x/10,y/10)
def poly(n,l,points,pr=1,g=.21,minimum=.22):
 assert n in nets,n
 coords=''.join(f'(xy {x} {y})' for x,y in points)
 add.append(f'(zone(net "{n}")(layer "{l}")(name "{n} {l}")(hatch edge 0.5)(priority {pr})(connect_pads yes(clearance {g}))(min_thickness {minimum})(fill yes(thermal_gap 0.3)(thermal_bridge_width 0.35))(polygon(pts {coords})))')
def zone(n,l,x,y,a,b,*args):poly(n,l,[(x,y),(a,y),(a,b),(x,b)],*args)
F='F.Cu';B='B.Cu'
for side in [B,'In2.Cu']:
 zone('GND',side,.75,.75,137.8,179.25,0,.19)
 zone('MGND',side,138.2,.75,239.25,179.25,0,.19)
poly('MOT_18V','In2.Cu',[(141,17),(235,17),(235,163),(141,163),(141,144),(202.6,144),(202.6,35),(141,35)],3,.24)
zone('MOT_18V','In2.Cu',180.9,102.7,206,118,5,.23)
zone('LOGIC_5V','In2.Cu',4,141,135,164,3,.2)
for cx in [17,38,59,80,101,122]:zone('LOGIC_5V',F,cx-2.6,147,cx+2.6,152.9,9,.19,.16)
zone('GND','In2.Cu',5,32,50,59,7,.22)
for l in ['In1.Cu',F]:
 zone('GND',l,.75,.75,137.8,179.25,1,.19)
 zone('MGND',l,138.2,.75,239.25,179.25,1,.19)
zone('VBUS_PROT','In2.Cu',44,8,194,140,1,.25)
zone('MOT_18V',B,141,18,235,162,1,.23)
zone('MCU_9V',B,75,38,137,78,1)
zone('JET_19V',B,15,48,74,100,1)
zone('LED_5V',B,15,107,78,140,1)
poly('LOGIC_5V',B,[(5,142),(80,142),(80,107),(135,107),(135,164),(5,164)])
for l in (F,B):
 for n,x,y,a,b in [('BAT_IN',10,9,47,17.8),('BAT_FUSED',48,4,71.8,14.5),('BAT_REV',72.2,5,79.45,17.7),('/01_Input_Protection/PASS_D',82.5,5,104,29.4),('VBUS_PROT',104.4,8,126,34)]:
  if l==B and n=='BAT_REV':continue
  zone(n,l,x,y,a,b,4,.25,.4)
zone('BAT_REV',F,71,17.75,75.8,22.3,5)
for i,x in enumerate([17,38,59,80,101,122]):zone(['BTS_LOGIC_1','BTS_LOGIC_2','BTS_LOGIC_3','BTS_LOGIC_4','BTS_LOGIC_5','ULTRASONIC'][i],F,x-2.9,155.25,x+2.9,175.6,4,.2)
for n,y in [('JETSON',86),('NEOPIXEL',126)]:zone(n,F,3,y-3,21.8,y+3,4,.2)
zone('STM32',F,124.5,4,135,49.75,4,.2)
for i,x in enumerate([152,200,179,224]):
 n='MOTOR_'+str(i+1);top=i<2
 t=group(x,25 if top else 155,180 if top else 0)
 def local(nm,x0,y0,x1,y1,z=4,lay=F):
  pts=[]
  for a,b in [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]:
   pts.append((x+(-a if top else a),(25-b if top else 155+b)))
  poly(nm,lay,pts,z,.19)
 local(n,-33,1.3,3.5,19.7)
 local(n,-26,-5,-15,1.32,5)
 local(n,-3,-7,3,-1.24,4) if False else None
 local('MOT_18V',-2.5,-8,2.5,-1.22)
 sw=next(k for k in nets if k.endswith('/BR'+str(i+1)+'_SW'))
 local(sw,-34,-6,-26.3,1.1)
 local(sw,-34,-5,-18,19,7,B)
 local(sw,-32,-4.3,-16,0.7,8)
 local(n,-33,1,1,13,6) if False else None
for mo in [0,1]:
 x,y,z,p=(157,86,0,'MOT') if mo else (92,83,180,'JET')
 def local(nm,l,t,r,b,pr=5):
  n=next(k for k in nets if k.split('/')[-1]==p+'_'+nm) if nm in ['SW1','SW2','CS','ISNS_P'] else nm
  a,c=rot(l,t,z);e,h=rot(r,b,z)
  zone(n,F,x+min(a,e),y+min(c,h),x+max(a,e),y+max(c,h),pr,.2)
 local('VBUS_PROT',9,-22,16.8,-2.1)
 local('SW1',14.1,-7.6,23.5,5.7,6)
 local('SW2',30.4 if mo else 28.5,-7.6,40.9,5.7,6)
 local('ISNS_P',40.95,-13,46.6,-1.95)
 # Current return bars in fix.py
 local('MOT_18V' if mo else 'JET_19V',48,-14,69,8)
for ux,uy,n,key in [(111,63,'MCU_9V','S'),(119,126,'LOGIC_5V','L'),(75,126,'LED_5V','N')]:
 zone('VBUS_PROT',F,ux+2.25,uy-14,ux+9.7,uy+1.2,5)
 sw=next(k for k in nets if k.endswith('/'+key+'_SW'))
 zone(sw,F,ux-13,uy-9,ux-1.47,uy-.26,5,.19)
 zone(n,F,ux-35,uy-13,ux-14,uy+10,5)
# keep copper and components out of mechanical fastener envelopes
for x,y,r in holes[:6]:
 pts=''.join('(xy %.4f %.4f)'%(x+r*cos(i*pi/16),y+r*sin(i*pi/16)) for i in range(32))
 add.append(f'(zone(net "")(layers "*.Cu")(name "insulated hardware")(hatch edge 0.5)(connect_pads(clearance 0))(min_thickness 0.2)(keepout(tracks not_allowed)(vias not_allowed)(pads allowed)(copperpour not_allowed)(footprints allowed))(fill(thermal_gap 0.3)(thermal_bridge_width 0.3))(polygon(pts {pts})))')
if Path('models_board.py').exists():exec(Path('models_board.py').read_text(encoding='utf-8-sig'))
if Path('fix.py').exists():exec(Path('fix.py').read_text(encoding='utf-8-sig'))
if Path('silk.py').exists():exec(Path('silk.py').read_text(encoding='utf-8-sig'))
if 'placement' in sys.argv:add=[a for a in add if not a.startswith(('(via','(segment','(zone')) or 'keepout' in a]
Path(N+'.kicad_pcb').write_text(brd+'\n'+'\n'.join(add)+'\n)',encoding='utf8')
print('tracks',len(traces),'vias',len(vias))
