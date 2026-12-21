alias={'BAT':'BAT_IN','FUSED':'BAT_FUSED','REV':'BAT_REV','BUS':'VBUS_PROT','J_REG':'JET_19V','M_REG':'MOT_18V','S_REG':'MCU_9V','L_REG':'LOGIC_5V','N_REG':'LED_5V','J_PRE':'JET_ISNS_P','M_PRE':'MOT_ISNS_P'}
def source(m,p,d):
 return {
 'WSLP2512R0030FEA':('Vishay','WSLP25123L000FEA','https://www.digikey.com/en/products/detail/vishay-dale/WSLP25123L000FEA/9758418'),
 'RT0603BRD0717R4L':('Vishay','PATT0603E17R4BGTS','https://hu.mouser.com/en/ProductDetail/Vishay-Thin-Film/PATT0603E17R4BGTS?qs=Bs%2Fg8Fc9WFosfqLGrxIVRw%3D%3D'),
 'RT0603BRD0714R0L':('Vishay','PATT0603E14R0BGTS','https://no.mouser.com/en/ProductDetail/Vishay-Thin-Film/PATT0603E14R0BGTS?qs=Bs%2Fg8Fc9WFqYLxRIYWYzvA%3D%3D'),
 'WSLP2512R0070FEA':('Yageo','PA2512FKM7T0R007E','https://www.mouser.in/en/ProductDetail/YAGEO/PA2512FKM7T0R007E?qs=w%2Fv1CP2dgqqmbGDW7tPyCg%3D%3D'),
 'WSLP2512R0130FEA':('Vishay','WFMA2512R0130FEA','https://www.mouser.in/en/ProductDetail/Vishay-Dale/WFMA2512R0130FEA?qs=T3oQrply3y%2FP7eu8ubXUKQ%3D%3D'),
 'GRM31CR72A104KA01L':('KEMET','C1206C104J1RACTM','https://www.mouser.in/en/ProductDetail/KEMET/C1206C104J1RACTM?qs=sGAEpiMZZMukHu%252BjC5l7YXhv%2F1rOuxcaMs35P233MoI%3D'),
 'XT30PW-M':(m,p,'https://store.comet.bg/download-file.php?id=30571'),
 'XT90PW-M30.G.Y':(m,p,'https://www.bto.pl/pdf/09025/XT90PW-M.pdf')
 }.get(p,(m,p,d))
def zig(vert):
 pp=[(-2,0),(-1.67,-.93),(-1, .93),(-.333,-.93),(.333,.93),(1,-.93),(1.67,.93),(2,0)]
 return line(*[(b,a) if vert else (a,b) for a,b in pp])
def coil():
 return line(*[(-2+i/16,-1.05*abs(math.sin(i*math.pi/16))) for i in range(65)])
def relay():
 return line((-8,0),(-3,0),(3,-3))+line((3,0),(8,0))+line((-7,6),(-1.4,6))+line((-1.4,4.6),(-1.4,7.4),(1.4,6),(-1.4,4.6))+line((1.4,4.6),(1.4,7.4))+line((1.4,6),(7,6))+line((-1,4),(.2,2.8),(.2,3.5))+line((1,4),(2.2,2.8),(2.2,3.5))
def kelvin():
 return line((-10,0),(-5,0),(-5,5))+line((10,0),(5,0),(5,5))+line((-5,0),(-3,0),(-2.5,-1.4),(-1.5,1.4),(-.5,-1.4),(.5,1.4),(1.5,-1.4),(2.5,1.4),(3,0),(5,0))
def mos():
 # S1-3 tied outside and inside. Body diode anode on source.
 a=line((-7,0),(-4,0))+line((-4,-3),(-4,3))+line((0,-6),(0,-2.65),(-3,-2.65))+line((-3,2.65),(0,2.65),(0,6))
 for y in (-2.65,0,2.65):a+=line((-3,y-.9),(-3,y+.9))
 a+=line((-3,0),(0,0),(0,3))+line((-1,-.75),(-2.7,0),(-1,.75),(-1,-.75))
 a+=line((0,-4),(3.5,-4),(3.5,-1.3))+line((0,4),(3.5,4),(3.5,1.3))+line((2,1.3),(5,1.3),(3.5,-1.3),(2,1.3))+line((2,-1.3),(5,-1.3))
 return a
blue='30 69 155';ink='26 53 79';teal='0 99 107';faint='135 168 207'
def note(x,y,t,sz=2,col=ink,bold=False):
 B.append(f'(text "{t}"(exclude_from_sim no)(at {pt(x,y)} 0)(effects(font(size {sz} {sz})(bold {"yes" if bold else "no"})(color {col} 1))(justify left))(uuid {u()}))')
def rule(x,y,a,b,c=blue,w=.29):
 B.append(f'(polyline(pts(xy {pt(x,y)})(xy {pt(a,b)}))(stroke(width {w})(type default)(color {c} 1))(fill(type none))(uuid {u()}))')
def box(x,y,a,b):
 B.append(f'(rectangle(start {pt(x,y)})(end {pt(a,b)})(stroke(width 0.32)(type default)(color {blue} 1))(fill(type none))(uuid {u()}))')
def section(x,y,a,b,t):
 box(x,y,a,b);note(x+4,y+5,t,2.15,blue,True)
def net(x,y,t,orientation=0):
 points.add((x,y));B.append(f'(label "{t}" (at {pt(x,y)} {orientation}) (effects(font(size 1.42 1.42))(justify left bottom))(uuid {u()}))')
def prepare(n,title,desc):
 global num
 num=int(n[:2])
 note(14,14,'P C    /    '+n[:2],2.8,teal,True);note(53,14,re.sub('^[0-9]+ +','',title).upper(),3.2,ink,True)
 note(228,14,'6S   /   POWER CONVERSION     +     DISTRIBUTION',2.1,blue,True)
 rule(14,20,411,20,blue,.65)
 if num<4:
  box(10,24,324,221)
 if num==1:
  section(15,154,142,212,'RETURN BOND    /    NT1')
  
  note(260,144,'BUS CAPACITORS',2,blue,True);note(260,151,'C4, C5    /    50 V radial',1.8)
  note(260,158,'C6, C7    /    100 V SMD',1.8)
  note(16,33,'A   /   PACK',2,blue,True);note(170,45,'B   /   CURRENT SENSE',1.85,blue,True)
  note(264,42,'C   /   HOT SWAP',2,blue,True)
  note(21,145,'REVERSE BATTERY CONTROL',1.94,blue,True)
 elif num in (2,3):
  note(40,55,'INPUT BYPASS',1.72,blue,True);note(191,33,'OUTPUT SENSE',1.92,blue,True)
  note(191,40,'Kelvin pair',1.65)
  note(224,117,'POWER STAGE',1.83,blue,True)
  note(27,214,'REGULATED OUTPUT    /    CERAMIC BANK',2,blue,True)
def buck_box(x,y,t,title):
 section(14,y-56,324,y+47,title.upper())
 note(40,y+34,'INPUT   /   UVLO',1.75,blue,True)
 note(206,y+37,'FEEDBACK',1.7,blue,True)
 net(x-55,y,t+'_EN');net(x+47,y-14,t+'_SW');net(x+77,y+20,t+'_FB')
 net(x+23,y-26,t+'_BOOT');net(x-41,y+10,t+'_VCC')
def branch_box(i,y,a,v,amps,src):
 section(14,y-22,324,y+43.8,chr(65+i)+'    /    '+a+'     •     '+str(v)+' V   /   '+str(amps)+' A')
 note(174,y-14,'TRIP     '+{19:'3.60',18:'3.60',9:'1.30',5:'4.50' if amps==4 else '0.65'}[v]+' A',1.85,teal,True)
 note(208,y-14,'OVLO     '+{19:'20.16',18:'19.20',9:'9.78',5:'5.58'}[v]+' V',1.85,teal,True)
 key={'JETSON':'JET','STM32':'MCU','NEOPIXEL':'LED','ULTRASONIC':'US'}.get(a,('M' if v==18 else 'L')+a[-1])
 for dy,nm,xx in [(5,'FLT',109),(10,'AUX',121),(17,'EN',102),(26,'OV',67),(6,'SLEW',190),(13,'ILM',178),(21,'TMR',177)]:
  net(xx,y+dy,key+'_'+nm)
 net(211,y+13,key+'_TRIM')
def partkey():
 groups=collections.defaultdict(list)
 for r,qty,v,mfr,p,fp,ds,sh,*_ in bom:
  if sh==sname and not r.startswith('TP') and r!='NT1':groups[(p,v if not r.startswith('J') else 'Port')].append(r)
 rows=[]
 for (p,v),refs in groups.items():
  if v==p:v={'U':'IC','Q':'N-FET','K':'PhotoMOS','D':'Diode'}.get(refs[0][0],'')
  if v=='2.30m  3W':v='2.3m'
  if v=='+470u 50V':v='470u'
  nums=[int(z[1:]) for z in refs]
  for j in range(0,len(nums),4):
   subset=nums[j:j+4]
   lab=refs[0][0]+','.join(map(str,subset))
   if len(subset)>2 and subset[-1]-subset[0]==len(subset)-1:lab=refs[0][0]+str(subset[0])+'–'+str(subset[-1])
   rows.append((lab,v,p))
 if num==1:rows.append(('F1 clip','ATO','178.6165.0001'))
 box(329,24,414,243)
 note(333,32,'COMPONENT INDEX',2.5,blue,True)
 for a,t in [(333,'REF'),(352,'VALUE'),(370,'ORDER CODE')]:note(a,42,t,1.74,teal,True)
 rule(332,46,411,46,faint)
 step=min(8.2,178/len(rows))
 for j,(r,v,p) in enumerate(rows):
  y=51+j*step
  for a,t in [(333,r),(352,v),(370,p)]:note(a,y,t,1.54,ink,a==333)
  if j%4==3:rule(332,y+step/2,411,y+step/2,faint,.14)
 note(333,234,'TP = bare copper pad    /    NT = copper link',1.49,blue)
 if num<=3:note(332,250,'MOSFET     S  1–3      G  4      D  5–8',1.78,blue,True)
 if num in [2,3]:note(332,258,'Dotted crossings are connected.',1.6)
def decorate():
 partkey()
 if num==1:
  net(209,139,'PWR_SET');net(199,142,'TMR')
  for x,y,t in [(77,92,'REV_GATE'),(171,34,'PASS_D'),(222,85,'HS_GATE'),(152,66,'KELVIN_P'),(162,73,'KELVIN_N'),(170,105,'UV'),(149,123,'OV_TRIP'),(223,123,'HS_GOOD'),(40,119,'PUMP')]:net(x,y,t)
 elif num in [2,3]:
  t='JET_' if num==2 else 'MOT_'
  net(47,139,t+'ZERO')
  if num==2:net(28,148,'FB_TOP')
  for x,y,n in [(49,76,'RUN'),(31,84,'MODE'),(53,97,'RT'),(69,104,'SLOPE'),(81,110,'SS'),(51,127,'COMP'),(53,160,'FB'),(155,51,'GH1'),(153,70,'BS1'),(153,82,'SW1'),(156,85,'GH2'),(153,102,'BS2'),(201,114,'SW2'),(153,126,'GL1'),(216,145,'GL2'),(197,160,'CS')]:net(x,y,t+n)
 elif num==5:
  net(56,161,'MID');net(112,161,'ADC_CLAMP');net(170,161,'ADC_ISO');net(181,167,'K1_LED')
 if num in (7,8):
  section(14,185,324,221,'MOTOR POWER    /    TRANSIENT REVIEW')
  note(21,201,'The motor power feeds terminate at the driver modules. Supply driver logic separately from LOGIC_5V.',2.05)
  note(21,213,'Reverse blocking can trap braking energy at the output. Validate a braking sink before connecting motors.',2.05)
 notes={
 1:('BATTERY ENTRY','18.0–25.2 V DC   /   28 Ah   /   F1 25 A   /   LM5069-2 auto-restart','23.91 A nominal limit. OVLO rises at 27.0 V nominal. Verify hot-swap safe operating area and fuse coordination.'),
 2:('JETSON SUPPLY','VBUS_PROT to JET_19V    /    200 kHz    /    J3 protection on sheet 06','Keep switching currents away from feedback and ADC. Check startup, transient response and ride-through.'),
 3:('MOTOR SUPPLY','VBUS_PROT to MOT_18V    /    200 kHz    /    J6, J7, J11 and J12 on sheets 07 and 08','Return through MGND only. Simultaneous rated load is 12 A. Verify stall and regeneration before use.'),
 4:('AUXILIARY SUPPLIES','MCU_9V to 06    /    LOGIC_5V to 09 and 10    /    400 kHz internal clock','RT and SS use internal defaults. The 3 A logic source is fully allocated at six simultaneous 0.5 A loads.'),
 5:('ADC AND LED SUPPLY','LED_5V to 06    /    BAT_ADC to J2 pin 1    /    REF3V3 from switched MCU supply','Check contact turn-off during power loss. ADC is approximately 2.264 V at 25.2 V with the contact closed.')}
 title,a,b=notes.get(num,('BRANCH PROTECTION','TPS259470A auto-retry. FLT and AUX pads require external pull-ups referenced to the local return.','Rising thresholds are nominal. Numbers beside output connectors indicate continuous loads, not trip current.'))
 note(16,248 if num==4 else 232,title,2.2,blue,True);note(16,256 if num==4 else 242,a,2.02);note(16,264 if num==4 else 252,b,1.96)
 rule(14,270,267,270,blue)
 note(15,277,'REV  2C      /      DESIGN REVIEW ONLY',2.14,teal,True)
 note(15,285,'Follow the named supply rails across sheets. Solid junctions mark connected crossings.',1.84)
def directory():
 global B
 B=[]
 note(15,19,'POWER CONVERSION  /  6S',5,ink,True)
 note(275,19,'SCHEMATIC DIRECTORY      /      REV  2C',2.9,blue,True)
 rule(15,27,410,27,blue,.65)
 note(16,37,'18.0–25.2 V DC      •      22.2 V nominal      •      28 Ah      •      13 protected branches      •      317 W simultaneous target',2.6,teal,True)
 note(18,54,'01 — 05     /     CONVERSION AND MONITORING',2.7,blue,True)
 note(216,54,'06 — 10     /     PROTECTED OUTPUTS',2.7,blue,True)
 desc=['J1   /   F1 25 A   /   ideal diode and inrush control','JET_19V   /   dedicated 57 W buck-boost','MOT_18V   /   shared 216 W buck-boost','MCU_9V and LOGIC_5V   /   24 W total','LED_5V   /   20 W and battery monitor at J2','J3 Jetson   /   J4 STM32   /   J5 NeoPixel','J6 and J7   /   18 V motor power','J11 and J12   /   18 V motor power','J8, J9 and J10   /   BTS7960 logic','J13 and J14 logic   /   J15 ultrasonic sensor']
 for i,(name,id,title,d) in enumerate(sorted(pages)):
  x=18+198*(i//5);y=66+34*(i%5)
  B.append(f'(sheet(at {pt(x,y)})(size {pt(186,23)})(stroke(width 0.35)(type default)(color {blue} 1))(fill(color 0 0 0 0))(uuid {id})(property "Sheetname" "{name}"(at {pt(x+40,y-3)} 0){fx(1.5)})(property "Sheetfile" "{name}.kicad_sch"(at {pt(x+90,y+24)} 0){fx(1.2,True)})(instances(project "{P}"(path "/{root}"(page "{i+2}")))))')
  note(x+7,y+11,name[:2],4,teal,True)
  note(x+25,y+7,re.sub('^[0-9]+ +','',title),2.51,ink,True);note(x+25,y+16,desc[i],2.06,ink)
 rule(15,235,410,235,blue)
 note(16,245,'DESIGN REVIEW ONLY     /     Verify fault containment and component ratings before layout.',2.44,blue,True)
 note(16,257,'All converter inputs share VBUS_PROT. Motor power uses MGND. NT1 joins MGND to GND at bulk negative.',2)
 note(16,268,'Use the component index on each sheet to match symbols to order codes. See sourcing/BOM.csv for packages and supplier links.',1.8)
 note(16,279,'See docs/PDF-analysis.md for requirements and reports/Review.md for release blockers.',1.8)
 B.append('(sheet_instances(path "/"(page "1")))')
 save(P,root,'Power distribution | Sheet directory',B,[])

