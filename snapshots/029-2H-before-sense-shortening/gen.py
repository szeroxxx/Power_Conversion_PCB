from pathlib import Path
import csv,uuid,collections,math,re
P='Power_Conversion_PCB'
root='8714e5ff-686a-4ea5-ba55-2aab63e03eb2'
base=Path('../snapshots/017-20261222-182110-before-2G')
ids={}
for file in base.glob('*.kicad_sch'):
 raw=file.read_text(encoding='utf8')
 ids[file.stem]=re.search(r'\(uuid ([a-f0-9-]+)\)',raw)[1]
 for r,uid in re.findall(r'\(symbol\(lib_id "Review:([^"]+)"\).*?\(uuid ([a-f0-9-]+)\)',raw):ids[r]=uid

def u():return str(uuid.uuid4())
def m(x):return round(1.27*x,5)
def pt(x,y):return f'{m(x)} {m(y)}'
def fx(s=1.49,h=False):return f'(effects(font(size {s} {s}))'+(' (hide yes)' if h else '')+')'
def text(x,y,t,z=2):B.append(f'(text "{t}"(exclude_from_sim no)(at {pt(x,y)} 0){fx(z)}(uuid {u()}))')
def wire(*p):
 for a,b in zip(p,p[1:]):
  if a!=b:lines.append((a,b))
def label(x,y,t,rot=180):
 t=alias.get(t,t)
 align="right" if rot in [180,270] else "left"
 B.append(f'(global_label "{t}"(shape input)(at {pt(x,y)} {rot})(effects(font(size 1.35 1.35))(justify {align}))(uuid {u()}))');points.add((x,y))
def nc(x,y):B.append(f'(no_connect(at {pt(x,y)})(uuid {u()}))')
def start(n,title,desc):
 global B,L,lines,points,sid,path,sname,heading
 sname=n;heading=title;sid=ids[n];path='/'+root+'/'+sid;pages.append((n,sid,title,desc));B=[];L=[];lines=[];points=set()
 prepare(n,title,desc)
def finish():
 decorate();deg=collections.Counter();edges=set()
 for a,b in lines:points.update([a,b])
 for a,b in lines:
  assert a[0]==b[0] or a[1]==b[1],(a,b)
  ls=sorted(p for p in points if all(min(a[i],b[i])<=p[i]<=max(a[i],b[i]) for i in range(2)))
  edges.update(zip(ls,ls[1:]))
 for a,b in sorted(edges):
  deg.update([a,b]);B.append(f'(wire(pts(xy {pt(*a)})(xy {pt(*b)}))(stroke(width 0)(type default))(uuid {u()}))')
 for p,d in deg.items():
  if d>=3:B.append(f'(junction(at {pt(*p)})(diameter 0)(color 0 0 0 0)(uuid {u()}))')
 libs.extend(L);save(sname,sid,heading,B,L)
def save(n,id,title,b,l):
 def shift(z):
  return re.sub(r'\((at|xy|start|end) (-?[0-9.]+) (-?[0-9.]+)',lambda q:'('+q[1]+' '+str(round(float(q[2])+21.59,5))+' '+str(round(float(q[3])+17.78,5)),z)
 b=[shift(z) for z in b]
 Path(n+'.kicad_sch').write_text(f'(kicad_sch(version 20250114)(generator "eeschema")(uuid {id})(paper "A2")(title_block(title "{title}")(date "2026-12-22")(rev "2G")(company "Power Conversion PCB | Engineering review"))(lib_symbols '+''.join(l)+')'+''.join(b)+')',encoding='utf8')
pages=[];libs=[];bom=[];sch=[];count=collections.Counter()
def line(*pp):return '(polyline(pts'+''.join(f'(xy {pt(x,-y)})' for x,y in pp)+')(stroke(width 0.3)(type default))(fill(type none)))'
def rect(w,h):return f'(rectangle(start {pt(-w,h)})(end {pt(w,-h)})(stroke(width 0.3)(type default))(fill(type background)))'
def sym(k,v,x,y,pins,art,info,dx=0,dy=-6,hidden=False):
 count[k]+=1;r=k+str(count[k]);uid=ids.get(r,u())
 maker,part,fp,ds=info
 maker,part,ds=source(maker,part,ds);ds=datasheet(part,ds)
 if k=='J':dy=-17
 if part=='LM4040A25IDBZR' and k!='Z':dx=29;dy=-7;art+=line((-2,-2),(2,-2))+line((-2,2),(2,2),(0,-2),(-2,2))+line((-2.7,-1.25),(-2,-2),(2,-2),(2.7,-2.75))+line((0,-6),(0,-2))+line((0,2),(0,6))
 if k=='K':art+=relay()
 if k=='Z':r='U'+str(31+count[k]);uid=ids.get(r,u());dx=10 if x>80 else -10;dy=-3;art=line((-2,-2),(2,-2))+line((-2,2),(2,2),(0,-2),(-2,2))+line((-2.7,-1.25),(-2,-2),(2,-2),(2.7,-2.75))
 if k=='Q':art=mos();dx=17
 if r=='R1':art=kelvin();dx=22;dy=-7
 if k=='L':dy=-10
 if k=='F':art=rect(2,0.95)+line((-2,0),(2,0))
 if not hidden:bom.append([r,1,v,maker,part,fp,ds,sname,'Review','India source unverified'])
 def props(a,b):return ''.join(f'(property "{key}" "{val}"(at {pt(a,b+2.4*i)} 0){fx(1.52,hidden or i>1)})' for i,(key,val) in enumerate(zip(['Reference','Value','Footprint','Datasheet','Manufacturer','MPN'],[r,v,fp,ds,maker,part])))
 if k in ['L','J','F']: text(x+dx,y+dy+4.7,part,1.31)
 lid='Review:'+r;lib=f'(symbol "{lid}"'+('(pin_names(hide yes))(pin_numbers(hide yes))' if k not in ['U','J','K'] and r!='R1' else '')+('(in_bom no)(on_board no)' if hidden else '(in_bom yes)(on_board yes)')+props(0,0)+f'(symbol "{r}_0_1"{art})(symbol "{r}_1_1"'
 for i,(name,typ,a,b,ang) in enumerate(pins,1):
  points.add((x+a,y+b))
  lib+=f'(pin {typ} line(at {pt(a,-b)} {ang})(length {m(4)})(name "{name}"{fx(1.43)})(number "{i}"{fx(1.28)}))'
  
 L.append(lib+'))')
 B.append(f'(symbol(lib_id "{lid}")(at {pt(x,y)} 0)(unit 1)'+('(in_bom no)(on_board no)' if hidden else '(in_bom yes)(on_board yes)')+f'(uuid {uid})'+props(x+dx,y+dy)+''.join(f'(pin "{i+1}"(uuid {u()}))' for i in range(len(pins)))+f'(instances(project "{P}"(path "{path}"(reference "{r}")(unit 1)))))')
 return r
def flag(x,y):sym('#FLG','PWR_FLAG',x,y,[('PWR','power_out',0,0,90)],line((-2,-4),(0,-5),(2,-4),(0,-3),(-2,-4)),('','','',''),hidden=True)
def tp(x,y,v):sym('TP',alias.get(v,v),x,y,[('TP','passive',0,0,90)],line((-1,-4),(0,-5),(1,-4),(0,-3),(-1,-4)),('PCB','Copper test pad','TestPoint:TestPoint_Pad_D1.5mm','Board drawing'),0,-10)
def part(k,x,y,v,info,vert=True):
 a=[(-6,0,0),(6,0,180)];b=[(0,-6,270),(0,6,90)]
 art=zig(vert)
 if k=='C':art=line((0,-2),(0,-.6))+line((-2,-.6),(2,-.6))+line((0,2),(0,.6))+line((-2,.6),(2,.6))
 if k=='D' and v=='B160-13-F':b=b[::-1];art=line((-2,2),(2,2))+line((-2,-2),(2,-2),(0,2),(-2,-2))
 elif k=='D':art=line((-2,-2),(2,-2))+line((-2,2),(2,2),(0,-2),(-2,2)) if vert else line((-2,-2),(-2,2))+line((2,-2),(2,2),(-2,0),(2,-2))
 if k=='L':art=coil()
 if k=='D':art+=line((-2,1),(-2,2),(2,2),(2,3)) if v=='B160-13-F' else line((-2.8,-1.2),(-2,-2),(2,-2),(2.8,-2.8))
 if v.startswith('+'):art+=line((-2.9,-2),(-1.5,-2))+line((-2.2,-2.7),(-2.2,-1.3))
 if k=='NT':art=line((-2,0),(2,0))
 return sym(k,v,x,y,[(str(i),'passive',*p) for i,p in enumerate(b if vert else a)],art,info,14 if vert and k=="D" and num>=11 else 8 if vert else 0,-2 if vert else (3 if v in ['9.09','17.4','18.2','14.0'] else -7))
def R(x,y,v,vert=True):
 code=v.replace('k','').replace('.','K') if '.' in v else v.upper()+('R' if v.isdigit() else '')
 if v=='1000k':code='1M'
 if v in ['9.09','17.4','18.2','14.0']:code=v.replace('.','R')
 return part('R',x,y,v,('Yageo','RT0603BRD07'+code+'L','Resistor_SMD:R_0603_1608Metric','https://www.yageo.com/en/Product/Index/rchip'),vert)
def sh(x,y,z,vert=False):
 part('R',x,y,str(int(z)/10)+'m',('Vishay','WSLP2512R'+z+'FEA','Resistor_SMD:R_2512_6332Metric','https://www.vishay.com/docs/30122/wslp.pdf'),vert)
def C(x,y,v):
 if v=='470u+':return part('C',x,y,'+470u 50V',('Panasonic','EEU-FR1H471','Capacitor_THT:CP_Radial_D12.5mm_P5.00mm','https://industrial.panasonic.com/ww/products/pt/aluminum-cap-lead/models/EEUFR1H471'))
 p,sz=caps[v];return part('C',x,y,{'1uC':'1u','1uT':'1u 50V','10uHV':'10u 100V','100nHV':'100n 100V'}.get(v,v),('Murata',p,'Capacitor_SMD:C_'+sz,'https://psearch.en.murata.com/capacitor/product/'+p+'.html'))
def bank(x,y,n,v,g,step=16):
 for i in range(n):C(x+i*step,y+6,v)
 wire((x,y),(x+(n-1)*step,y));wire((x,y+12),(x+(n-1)*step,y+12));label(x,y+12,g)
def ind(x,y,l):
 a='1510-472' if l=='472' else '1010-'+l
 part('L',x,y,{'472':'4.7uH','682':'6.8uH','153':'15uH','103':'10uH'}[l],('Coilcraft','XAL'+a+'MED','Inductor_SMD:L_Coilcraft_XAL'+('1010-XXX' if l!='472' else a),'https://www.coilcraft.com/en-us/products/power/shielded-inductors/molded-inductor/xal/xal'+a[:4]+'/xal'+a+'/'),False)
def chip(x,y,w,h,part,fp,ds,pins,k='U',maker='TI'):
 types={'i':'input','o':'output','p':'power_in','v':'power_out','c':'open_collector','b':'bidirectional','t':'tri_state','n':'no_connect','a':'passive'}
 ar=[]
 for spec in pins.split():
  name,t,side=spec.split(':');d=int(side[1:])
  ar.append((name,types[t],*{'l':(-w-4,d,0),'r':(w+4,d,180),'t':(d,-h-4,270),'b':(d,h+4,90)}[side[0]]))
 return sym(k,part,x,y,ar,rect(w,h),(maker,part,fp,'https://www.ti.com/lit/ds/symlink/'+ds+'.pdf' if maker=='TI' else ds),0,-h-7)
def fet(x,y,small=False,rev=False):
 p='BSC028N06NS' if small else 'BSC016N06NS'
 pins=[('S','passive',0,10,90)]*3+[('G','input',-11,0,0),('D','passive',0,-10,270)]
 sym('Q',p,x,y,pins,rect(7,6),('Infineon',p,'Package_SON:Infineon_PG-TDSON-8_6.15x5.15mm','https://www.infineon.com/part/'+p),16,-3)
 
def divider(x,y,top,bot,net,g):
 R(x,y-6,top);R(x,y+6,bot);label(x,y-12,net);label(x,y+12,g)
def jack(x,y,a,v,i,kind,g):

 if a=='STM32':kind='H'
 if a=='NEOPIXEL':kind='N'
 p,mk,fp,mate={
 'X':('B2B-XH-A','JST','Connector_JST:JST_XH_B2B-XH-A_1x02_P2.50mm_Vertical','XHP-2'),
 'A':('B3B-XH-A','JST','Connector_JST:JST_XH_B3B-XH-A_1x03_P2.50mm_Vertical','XHP-3'),
 'H':('B2B-PH-K-S','JST','Connector_JST:JST_PH_B2B-PH-K_1x02_P2.00mm_Vertical','PHR-2'),
 'P':('39281023','Molex','Connector_Molex:Molex_Mini-Fit_Jr_5566-02A_2x01_P4.20mm_Vertical','39012020'),
 'N':('430450212','Molex','Connector_Molex:Molex_Micro-Fit_3.0_43045-0212_2x01_P3.00mm_Vertical','430250200'),
 'T':('B3P-VH','JST','Connector_JST:JST_VH_B3P-VH_1x03_P3.96mm_Vertical','VHR-3N'),
 'B':('768290006','Molex','Connector_Molex:Molex_Mega-Fit_76829-0006_2x03_P5.70mm_Vertical','1700010106')}[kind]
 ds={'B':'https://www.molex.com/en-us/products/part-detail/768290006','T':'https://www.jst-mfg.com/product/pdf/eng/eVH.pdf','H':'https://www.jst-mfg.com/product/pdf/eng/ePH.pdf','X':'https://media.digikey.com/PDF/Data%20Sheets/JST%20PDFs/XH%20Series.pdf','A':'https://media.digikey.com/PDF/Data%20Sheets/JST%20PDFs/XH%20Series.pdf'}.get(kind,'https://www.molex.com/en-us/products/part-detail/'+p)

 ns=[a,g]+(['REF3V3'] if kind=='A' else [])
 if kind=='N':ns.reverse()
 if kind in 'BT':
  ns=[g,g,g,a,a,a] if kind=='B' else [g,g,a]
  yy=[6,9,12,0,-3,-6] if kind=='B' else [6,9,0]
  r=sym('J',a,x+12,y+3,[('RET' if t==g else '+','passive',-12,yy[j]-3,0) for j,t in enumerate(ns)],rect(8,11),(mk,p,fp,ds),0,-15)
  for j,t in enumerate(ns):sch.append([r,p,a,j+1,t,'0' if t==g else v,i,mate,'Per harness definition'])
  wire((x,y+6),(x,y+max(yy)));label(x,y+6,g)
  if kind=='B':wire((x,y),(x,y-6))
  text(x+12,y+18,str(v)+' V   '+str(i)+' A',1.65)
  return
 r=sym('J',a,x+12,y+3,[(('RET' if t==g else '19V+' if kind=='P' and j==0 else '+' if t==a and kind!='A' else t),'passive',-12,(0 if t==a else 6 if t==g else 12)-3,0) for j,t in enumerate(ns)],rect(8,8),(mk,p,fp,ds),0,-15)
 for j,t in enumerate(ns):sch.append([r,p,a,j+1,t,'0' if t==g else v if t==a else '3.3' if t=='REF3V3' else 'NC',i,mate,'Check mating face'])
 label(x,y+6,g)

 if kind=='A':label(x,y+12,'REF3V3')
 text(x+12,y+17,str(v)+' V   '+str(i)+' A' if kind!='A' else 'STM32 ADC',1.65)






caps=eval(Path('../build.py').read_text().split('caps=')[1].splitlines()[0])
caps.update({'22u':('GRM32ER71E226KE15L','1210_3225Metric'),'1uC':('GRM188R71C105KA12D','0603_1608Metric'),'1uT':('GRM31CR71H105KA61L','1206_3216Metric'),'1n':('GRM1885C1H102JA01D','0603_1608Metric'),'10uHV':('GRM32EC72A106KE05L','1210_3225Metric'),'100nHV':('GRM31CR72A104KA01L','1206_3216Metric'),'330n':('GRM188R71C334KA01D','0603_1608Metric'),'33n':('GRM188R71H333KA61D','0603_1608Metric')})
alias={'BAT':'BAT_IN','FUSED':'BAT_FUSED','REV':'BAT_REV','BUS':'VBUS_PROT','J_REG':'JET_19V','M_REG':'MOT_18V','S_REG':'MCU_9V','L_REG':'LOGIC_5V','N_REG':'LED_5V','J_PRE':'JET_ISNS_P','M_PRE':'MOT_ISNS_P'}

import json
data=json.loads(Path('ds.json').read_text(encoding='utf-8-sig'))
def datasheet(p,d):
 if p.startswith(('RT0603','PA2512')):return 'https://www.yageogroup.com/component-documentation/download/specsheet/'+p
 if p.startswith('PATT'):return 'https://www.vishay.com/docs/60124/patt.pdf'
 if p.startswith('WSLP'):return 'https://www.vishay.com/docs/30122/wslp.pdf'
 if p.startswith('WFMA'):return 'https://www.vishay.com/docs/30387/wfm.pdf'
 if p in ['VHR-2N','B2P-VH','SVH-41T-P1.1']:return 'https://media.digikey.com/pdf/data%20sheets/jst%20pdfs/vh%20series.pdf'
 if p in ['B2B-XH-A','B3B-XH-A','XHP-2','XHP-3','SXH-001T-P0.6']:return 'https://media.digikey.com/PDF/Data%20Sheets/JST%20PDFs/XH%20Series.pdf'
 return data.get(p,d).split('?srsltid')[0]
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
 label(x-60,y,t+'_EN');net(x+47,y-14,t+'_SW');net(x+77,y+20,t+'_FB')
 net(x+23,y-26,t+'_BOOT');net(x-41,y+10,t+'_VCC')
def branch_box(i,y,a,v,amps,src):
 section(14,y-22,324,y+43.8,chr(65+i)+'    /    '+a+'     •     '+str(v)+' V   /   '+str(amps)+' A')
 note(174,y-14,'TRIP     '+{19:'3.60',18:'3.60',9:'1.30',5:'4.71' if amps==4 else '0.65'}[v]+' A',1.85,teal,True)
 note(208,y-14,'OVLO     '+{19:'20.26',18:'21.22',9:'9.69',5:'5.55'}[v]+' V',1.85,teal,True)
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
  if v=='2.30m  5W':v='2.3m'
  if v=='+470u 50V':v='470u'
  nums=[int(z[1:]) for z in refs]
  for j in range(0,len(nums),4):
   subset=nums[j:j+4]
   lab=refs[0][0]+','.join(map(str,subset))
   if len(subset)>2 and subset[-1]-subset[0]==len(subset)-1:lab=refs[0][0]+str(subset[0])+'–'+str(subset[-1])
   rows.append((lab,v,p))
 if num==1:rows.append(('F1 base','MAXI','3581'))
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
 if num<=3:note(332,250,'TDSON      S  1–3      G  4      D  5–8',1.78,blue,True)
 if num in [2,3]:note(332,258,'Dotted crossings are connected.',1.6)
 if num==1:note(332,259,'Q2   KTT    G 1    D 2 + TAB    S 3',1.75,teal,True)
def decorate():
 partkey()
 if num==1:
  net(209,139,'PWR_SET');net(199,142,'TMR')
  for x,y,t in [(77,92,'REV_GATE'),(171,34,'PASS_D'),(222,85,'HS_GATE'),(152,66,'KELVIN_P'),(162,73,'KELVIN_N'),(170,105,'UV'),(149,123,'OV_TRIP'),(40,119,'PUMP')]:net(x,y,t)
  label(244,123,'HS_GOOD',0)
 elif num in [2,3]:
  t='JET_' if num==2 else 'MOT_'
  net(47,139,t+'ZERO')
  if num==2:net(28,148,'FB_TOP')
  for x,y,n in [(31,84,'MODE'),(53,97,'RT'),(69,104,'SLOPE'),(81,110,'SS'),(51,127,'COMP'),(53,160,'FB'),(155,51,'GH1'),(153,70,'BS1'),(153,82,'SW1'),(156,85,'GH2'),(153,102,'BS2'),(201,114,'SW2'),(153,126,'GL1'),(216,145,'GL2'),(197,160,'CS')]:net(x,y,t+n)
  label(48,76,t+'RUN',0)
 elif num==5:
  net(56,161,'MID');net(112,161,'ADC_CLAMP');net(181,167,'K1_LED')
 if num in (7,8):
  section(14,185,324,221,'MOTOR POWER    /    TRANSIENT REVIEW')
  note(21,201,'Driver power and logic are separate. See sheets 12 and 13 for local energy sinks on the protected outputs.',2.05)
  note(21,213,'Install and cool all four brake resistors. Verify peak current, duration and returned energy before motor operation.',2.05)
 notes={
 11:('STARTUP AND ADC','Bus-good releases the five EN dividers. Motor delay depends on actual ceramic capacitance.','Scope MCU VDD and BAT_ADC on abrupt removal, brownout, reset and hot connection. No powered-off injection allowed.'),
 12:('BRAKE ENERGY   /   1 + 2','One external HSC2003R3J per channel. Both pins are live. Do not ground pin 2.','Current and duty limits depend on the measured motor profile, cable inductance and installed heat sink.'),
 13:('BRAKE ENERGY   /   3 + 4','One external HSC2003R3J per channel. Both pins are live. Do not ground pin 2.','Current and duty limits depend on the measured motor profile, cable inductance and installed heat sink.'),
 1:('BATTERY ENTRY    /    DO NOT POWER','18.0–25.2 V DC   /   20 A continuous target   /   F1 MAXI 25 A   /   OVLO 27.0 V nominal','Q2   CSD19536KTT    /    Fit 573300D00010G to drain lands. Faults latch off. Remove power and clear fault before reset.'),
 2:('JETSON SUPPLY','VBUS_PROT to JET_19V    /    200 kHz    /    J3 protection on sheet 06','Keep switching currents away from feedback and ADC. Check startup, transient response and ride-through.'),
 3:('MOTOR SUPPLY','VBUS_PROT to MOT_18V    /    200 kHz    /    J6, J7, J11 and J12 on sheets 07 and 08','Return through MGND only. Simultaneous rated load is 12 A. Verify stall and regeneration before use.'),
 4:('AUXILIARY SUPPLIES','MCU_9V to 06    /    LOGIC_5V to 09 and 10    /    400 kHz internal clock','RT and SS use internal defaults. The 3 A logic source is fully allocated at six simultaneous 0.5 A loads.'),
 5:('ADC AND LED SUPPLY','LED_5V to 06    /    BAT_ADC to J2 pin 1    /    REF3V3 from switched MCU supply','U23 and K1 are in series. See sheet 11. ADC is approximately 2.264 V at 25.2 V with the contact closed.')}
 title,a,b=notes.get(num,('BRANCH PROTECTION','TPS259470A auto-retry. FLT and AUX pads require external pull-ups referenced to the local return.','Rising thresholds are nominal. Numbers beside output connectors indicate continuous loads, not trip current.'))
 note(16,248 if num==4 else 232,title,2.2,blue,True);note(16,256 if num==4 else 242,a,2.02);note(16,264 if num==4 else 252,b,1.96)
 rule(14,270,267,270,blue)
 note(15,277,'REV  2G      /      ENGINEERING REVIEW',2.14,teal,True)
 note(15,285,'Follow the named supply rails across sheets. Solid junctions mark connected crossings.',1.84)
def directory():
 global B
 B=[]
 note(15,19,'POWER CONVERSION  /  6S',5,ink,True)
 note(275,19,'SCHEMATIC DIRECTORY      /      REV  2G',2.9,blue,True)
 rule(15,27,410,27,blue,.65)
 note(16,37,'18.0–25.2 V DC      •      22.2 V nominal      •      28 Ah      •      13 protected branches      •      317 W simultaneous target',2.6,teal,True)
 note(18,54,'01 — 07     /     CONVERSION AND OUTPUTS',2.7,blue,True)
 note(216,54,'08 — 13     /     OUTPUTS AND PROTECTION',2.7,blue,True)
 desc=['J1   /   F1 25 A MAXI   /   ideal diode and inrush control','JET_19V   /   dedicated 57 W buck-boost','MOT_18V   /   shared 216 W buck-boost','MCU_9V and LOGIC_5V   /   24 W total','LED_5V   /   20 W and battery monitor at J2','J3 Jetson   /   J4 STM32   /   J5 NeoPixel','J6 and J7   /   18 V motor power','J11 and J12   /   18 V motor power','J8, J9 and J10   /   BTS7960 logic','J13 and J14 logic   /   J15 ultrasonic sensor']
 desc+=['Bus-good interlock   /   3.3 V supervisor and analog switch','J16 and J17   /   external brake loads 1 and 2','J18 and J19   /   external brake loads 3 and 4']
 for i,(name,id,title,d) in enumerate(sorted(pages)):
  x=18+198*(i//7);y=62+25*(i%7)
  B.append(f'(sheet(at {pt(x,y)})(size {pt(186,19)})(stroke(width 0.35)(type default)(color {blue} 1))(fill(color 0 0 0 0))(uuid {id})(property "Sheetname" "{name}"(at {pt(x+40,y-3)} 0){fx(1.5)})(property "Sheetfile" "{name}.kicad_sch"(at {pt(x+90,y+24)} 0){fx(1.2,True)})(instances(project "{P}"(path "/{root}"(page "{i+2}")))))')
  note(x+7,y+11,name[:2],4,teal,True)
  note(x+25,y+7,re.sub('^[0-9]+ +','',title),2.51,ink,True);note(x+25,y+13,desc[i],2.06,ink)
 rule(15,235,410,235,blue)
 note(16,245,'HOLD    /    ENGINEERING SAMPLE   /   2G     •     DO NOT BUILD OR ENERGIZE',2.44,blue,True)
 note(16,257,'All converter inputs share VBUS_PROT. Motor power uses MGND. NT1 joins MGND to GND at bulk negative.',2)
 note(16,268,'Use the component index on each sheet to match symbols to order codes. See sourcing/BOM.csv for packages and supplier links.',1.8)
 note(16,279,'See docs/PDF-analysis.md for requirements and reports/Review.md for release blockers.',1.8)
 B.append('(sheet_instances(path "/"(page "1")))')
 save(P,root,'Power distribution | Sheet directory',B,[])


G='GND';V='BUS'
start('01_Input_Protection','01    Battery entry and disconnect','6S   /   18.0 to 25.2 V   /   20 A continuous    •    Latched fault   /   cycle battery to reset')
jack(26,51,'BAT','18-25.2',20,'B',G)
flag(22,51);label(16,51,'BAT',90);wire((26,51),(16,51),(16,77),(46,77));tp(19,77,'BAT');part('F',52,77,'25 A MAXI',('Littelfuse','0299025.ZXNV','Review:Keystone_3581_MAXI_REVIEW','https://m.littelfuse.com/~/media/automotive/datasheets/fuses/automotive-fuses/littelfuse_maxi_32v_blade_fuses.pdf'),False)
wire((58,77),(87,77),(87,66));fet(87,56);wire((87,46),(87,34),(143,34))
label(66,77,'FUSED',90);flag(61,77);label(112,34,'REV',90);flag(101,34)
count['TP']=50;tp(135,34,'REV');count['TP']=1
part('D',122,48,'SMCJ28A',('Littelfuse','SMCJ28A','Diode_SMD:D_SMC','https://www.littelfuse.com/assetdocs/littelfuse_tvs_diode_smcj_datasheet.pdf'))
wire((122,34),(122,42));label(122,54,G)
chip(72,119,17,18,'LM74700QDBVTQ1','Package_TO_SOT_SMD:SOT-23-6','lm74700-q1','VCAP:o:l0 GND:p:l12 EN:i:l6 CATHODE:i:r0 GATE:o:r-10 ANODE:p:l-12')
wire((51,107),(33,107),(33,92),(64,92),(64,77));C(39,113,'1u');wire((39,119),(51,119));wire((51,125),(33,125),(33,107));label(51,131,G)
wire((93,109),(110,109),(110,92),(72,92),(72,56),(76,56));wire((93,119),(116,119),(116,34))
sym('R','2.30m  5W',157,34,[('I+','passive',-14,0,0),('I-','passive',14,0,180),('V+','passive',-5,9,90),('V-','passive',5,9,90)],rect(10,5),('Bourns','CSI2H-2512K-2L30F','Review:CSI2H_2512K_Kelvin','https://www.bourns.com/docs/product-datasheets/csi2h-2512.pdf'),0,-11)
wire((171,34),(249,34),(249,50));sym('Q','CSD19536KTT',249,60,[('G','input',-11,0,0),('D','passive',0,-10,270),('S','passive',0,10,90)],mos(),('TI','CSD19536KTT','Review:TI_CSD19536KTT_KTT0002A','https://www.ti.com/lit/ds/symlink/csd19536ktt.pdf'),17,-3);wire((249,70),(249,78),(300,78));label(300,78,V,0);flag(297,78);tp(284,78,V)
chip(199,105,18,30,'LM5069MM-1/NOPB','Package_SO:MSOP-10_3x3mm_P0.5mm','lm5069','SENSE:i:l-18 VIN:p:l-24 UVLO:i:l0 OVLO:i:l18 GND:p:b-10 TIMER:b:b0 PWR:i:b10 PGD:c:r18 OUT:i:r0 GATE:o:r-20')
wire((152,43),(152,81),(177,81));wire((162,43),(162,87),(177,87));flag(152,57)
C(138,63,'100nHV');wire((138,57),(152,57));label(138,69,G)
wire((221,85),(232,85),(232,60),(238,60));wire((221,105),(249,105),(249,78))
divider(169,105,'53.6k','10k','REV',G);wire((169,105),(177,105))
divider(142,123,'19.6k','2k','REV',G);wire((142,123),(177,123))
label(189,139,G);wire((199,139),(199,142));C(199,148,'1uT');wire((209,139),(219,139));R(219,145,'13.7k');wire((199,154),(219,154),(219,151));label(199,154,G)
wire((221,123),(244,123));tp(244,123,'PGD');R(232,129,'100k');label(232,135,V)
for x in [267,289]:C(x,84,'470u+')
wire((267,90),(289,90));label(267,90,G)
bank(266,112,2,'10uHV',G,22);label(266,112,V)
part('NT',89,174,'STAR',('PCB','Net tie','Review:Star_8mm','Board drawing'),False)
wire((83,174),(53,174));wire((95,174),(125,174));label(53,174,G);label(125,174,'MGND',0);flag(63,174);flag(114,174);tp(76,174,G);tp(104,174,'MGND')
text(88,194,'Connect returns at bulk negative. Use separate Kelvin leads.',1.9)
text(232,175,'OVLO 27.0 V nominal   /   UVLO divider senses REV')
text(232,187,'PGD holds converter enables low via D6 to D10 on sheet 11.')
note(152,199,'R6   13.7k    /    58.75 W at 25.2 V across Q2    /    2.33 A',1.91,blue,True)
note(152,209,'R1   Kelvin pads 3 and 4 sense at the inner edges of lands 1 and 2.',1.75)
note(20,100,'J1   /   1-3 RET   4-6 BAT+',1.60,teal,True)

finish()
ovcount=0;guardcount=0
def branches(items,n,desc):
 global ovcount,guardcount
 start(n,desc,'TPS259470A   /   Auto-retry   /   FLT and AUX are open-drain test nodes')
 for i,(src,a,v,amps,k,ilm,ov,g) in enumerate(items):
  y=51+i*(83 if len(items)==2 else 67)
  branch_box(i,y,a,v,amps,src)
  label(35,y,src);wire((35,y),(132,y));C(47,y+6,'100n');label(47,y+12,g)
  for x,dy,val in [(85,9,{19:'100k',18:'100k',9:'49.9k',5:'29.4k'}[v]),(61,18,ov)]:
   if dy==9:
    wire((x,y),(x,y+3));R(x,y+9,val);wire((x,y+15),(x,y+17),(132,y+17));wire((96,y+17),(96,y+29));R(96,y+35,'10k');label(96,y+41,g)
   else:
    wire((x,y),(x,y+1));R(x,y+7,{5:'27.4k',9:'61.9k',18:'158k',19:'150k'}[v])
    wire((x,y+13),(x,y+14),(47,y+14));tmp=count['R'];ovcount+=1;count['R']=157+ovcount
    R(x,y+20,'8.87k');count['R']=tmp
    wire((x,y+26),(132,y+26));R(x,y+32,'10k');label(x,y+38,g)
  for xx,dy in ([(47,14),(111,17)] if v in (5,9) else [(47,14)]):
    yy=y+dy+6;old=count['Z']
    if v in (18,19):guardcount+=1;count['Z']=15+guardcount
    sym('Z','2.5V',xx,yy,[('K','passive',0,-6,270),('A','passive',0,6,90),('NC','passive',6,0,180)],'',('TI','LM4040A25IDBZR','Package_TO_SOT_SMD:SOT-23','https://www.ti.com/lit/ds/symlink/lm4040.pdf'),0,-6)
    if v in (18,19):count['Z']=old
    nc(xx+6,yy);label(xx,yy+6,g)
  chip(154,y+13,18,18,'TPS259470ARPWR','Review:RPW0010A','tps25947','EN:i:l4 OVLO:i:l13 AUXOFF:c:l-3 FLT:c:l-8 IN:p:l-13 OUT:v:r-13 DVDT:i:r-7 GND:p:b0 ILM:i:r0 ITIMER:b:r8')
  wire((132,y+5),(108,y+5),(108,y-5));tp(108,y-5,'FLT')
  wire((132,y+10),(120,y+10),(120,y-5));tp(120,y-5,'AUX')
  label(154,y+35,g)
  for x,d,val in [(233,6,'3.3n'),(211,13,ilm),(186,21,'33n' if v==18 else '2.2n')]:
   if d==13:
    base,trim={'931':('909','17.4'),'750':('698','9.09'),'2.55k':('2.55k','14.0'),'5.11k':('5.11k','18.2')}[ilm]
    wire((176,y+d),(193,y+d));R(199,y+d,trim,False);wire((205,y+d),(211,y+d));R(211,y+d+6,base)
   else:wire((176,y+d),(x,y+d));C(x,y+d+6,val)
   label(x,y+d+12,g)
  wire((176,y),(285,y));label(265,y,a,90);tp(248,y,a);C(257,y+6,'1u');label(257,y+12,g)
  if v==18:C(272,y+6,'10u');label(272,y+12,g)
  jack(285,y,a,v,amps,k,g)
 finish()

for motor in [False,True]:
 t='M' if motor else 'J';o=t+'_REG';g='MGND' if motor else G
 start('03_18V_Motors' if motor else '02_19V_Jetson','03    Motor power   /   18 V   12 A' if motor else '02    Jetson   /   19 V   3 A','LM5175   /   200 kHz   /   CCM with hiccup    •    CCM model in Loop.csv')
 chip(121,112,19,54,'LM5175PWP','Package_SO:HTSSOP-28-1EP_4.4x9.7mm_P0.65mm_EP3.4x9.5mm','lm5175','EN:i:l-36 VIN:p:l-48 VISNS:i:l-43 MODE:i:l-28 DITH:i:l-22 RT:i:l-15 SLOPE:i:l-8 SS:i:l-2 COMP:o:l4 AGND:p:l10 FB:i:l18 VOSNS:i:l26 ISNS-:i:l32 ISNS+:i:l38 CSG:i:b-12 CS:i:r48 PGOOD:c:l48 SW2:i:r-4 HDRV2:o:r-16 BOOT2:i:r-10 LDRV2:o:r22 PGND:p:b0 VCC:v:r30 BIAS:p:r38 LDRV1:o:r14 BOOT1:i:r-42 HDRV1:o:r-48 SW1:i:r-34 EP:p:b12')
 bank(36,33,6 if motor else 3,'10uHV',g,18);label(30,33,V)
 wire((98,64),(30,64),(30,33),(36,33));wire((98,69),(90,69),(90,64))
 R(48,70,'127k');wire((48,76),(98,76));wire((48,76),(20,76));R(20,82,'10k');label(20,88,g)
 for y,x,v in [(84,26,'93.1k'),(97,45,'133k'),(104,61,'470p' if motor else '220p'),(110,76,'100n')]:
  wire((98,y),(x,y));(R if v.endswith('k') else C)(x,y+6,v);label(x,y+12,g)
 for y in [90,122]:label(98,y,g)
 wire((98,116),(90,116),(90,127),(47,127));C(74,133,'1n');label(74,139,g);R(47,133,'560' if motor else '1.3k');C(47,145,'1uC');label(47,151,g)
 wire((98,130),(94,130),(94,135),(84,135),(84,160),(28,160));R(28,154,'215k' if motor else '226k');R(28,166,'10k');label(28,172,g)
 if not motor:R(28,142,'1.5k');label(28,136,o)
 else:label(28,148,o)
 for y,d in [(138,o),(144,o),(150,t+'_PRE')]:label(98,y,d)
 nc(98,160)
 wire((109,170),(133,170));label(109,170,g)
 for x in [210,279]:
  fet(x,68,True);fet(x,132,True)
  wire((x,78),(x,122));wire((x,142),(x,160))
 label(210,58,V);wire((144,64),(149,64),(149,51),(189,51),(189,68),(199,68));wire((144,126),(185,126),(185,132),(199,132))
 wire((144,96),(150,96),(150,85),(220,85),(254,85),(254,68),(268,68));wire((144,134),(193,134),(193,145),(249,145),(249,132),(268,132))
 ind(243,100,'472' if motor else '682');wire((210,100),(237,100));wire((249,100),(279,100))
 wire((144,78),(151,78),(151,82),(178,82),(178,88),(210,88))
 wire((144,108),(150,108),(150,114),(279,114))
 for x,y in [(164,70),(184,102)]:
  wire((144,y),(x,y));C(x,y+6,'470n');
  
  part('D',x,y-6,'B160-13-F',('Diodes Incorporated','B160-13-F','Diode_SMD:D_SMA','https://www.diodes.com/assets/Datasheets/B120.pdf'))
  label(x,y-12,t+'_VCC')
 wire((144,142),(176,142));label(176,142,t+'_VCC',0);bank(159,142,2,'2.2u',g)
 wire((144,150),(148,150),(148,177),(184,177));label(184,177,o,0);C(184,183,'1u');label(184,189,g)
 wire((144,160),(279,160));sh(239,166,'0030' if motor else '0100',True);label(239,172,g)
 wire((279,58),(279,33),(263,33));label(279,33,t+'_PRE',0);sh(257,33,'0070' if motor else '0130');wire((251,33),(246,33));label(246,33,o);flag(246,33)
 if motor:sh(257,47,'0070');wire((251,47),(246,47),(246,33));wire((263,47),(279,47))
 bank(40,188,10 if motor else 5,'10u',g,15);label(40,188,o);tp(55,188,o)
 note(205,189,'Kelvin sense both shunts. Cathodes face BOOT.',1.77)
 finish()
def buck(x,y,t,l,fb,n,title):
 o=t+'_REG';buck_box(x,y,t,title)
 chip(x,y,16,32,'LM76005RNPR','Package_DFN_QFN:Texas_RNP0030B_WQFN-30-1EP_4x6mm_P0.5mm_EP1.8x4.5mm','lm76005','SW:b:r-19 SW:b:r-15 SW:b:r-11 SW:b:r-7 SW:b:r-3 BOOT:i:r-26 NC:n:b-14 VCC:v:l10 BIAS:p:r10 RT:i:l20 SS:i:l26 FB:i:r20 AGND:p:b-10 AGND:p:b-7 AGND:p:b-4 PGOOD:c:r26 SYNC:i:l15 EN:i:l0 NC:n:t-14 PVIN:p:l-24 PVIN:p:l-19 PVIN:p:l-14 NC:n:t14 PGND:p:b0 PGND:p:b3 PGND:p:b6 NC:n:t-9 NC:n:t-5 NC:n:t5 NC:n:t9 EP:p:b10')
 def w(*a):wire(*[(x+i,y+j) for i,j in a])
 for z in [-24,-19,-14]:w((-20,z),(-35,z))
 w((-35,-14),(-35,-24),(-102,-24));label(x-102,y-24,V);bank(x-102,y-24,3,'10uHV',G,15);C(x-52,y-18,'100nHV');label(x-52,y-12,G)
 R(x-60,y-6,'127k');R(x-60,y+6,'10k');label(x-60,y+12,G);w((-60,-12),(-60,-24));w((-60,0),(-20,0))
 w((-20,10),(-46,10));C(x-46,y+16,'2.2u');label(x-46,y+22,G);label(x-20,y+15,G)
 for a,b in [(-20,20),(-20,26),(20,26)]:nc(x+a,y+b)
 w((-10,36),(10,36));w((-10,36),(-10,41));label(x-10,y+41,G)
 for z in [-19,-15,-11,-7,-3]:w((20,z),(34,z))
 w((34,-19),(34,-3));w((20,-26),(43,-26));C(x+43,y-20,'470n');w((34,-14),(56,-14));ind(x+62,y-14,l);w((68,-14),(173,-14));tp(x+163,y-14,o);label(x+173,y-14,o,0);flag(x+151,y-14)
 w((20,10),(60,10));w((60,10),(74,10),(74,-14));C(x+43,y+16,'1u');label(x+43,y+22,G)
 w((20,20),(97,20));R(x+97,y+14,fb);R(x+97,y+26,'10k');label(x+97,y+32,G);w((97,8),(97,5),(108,5),(108,-14))
 bank(x+82,y-14,min(n,6),'22u',G,14)
 if n>6:bank(x+118,y+14,n-6,'22u',G,14);w((171,-14),(171,14),(118,14))
start('04_9V_And_5V_Logic','04    Auxiliary conversion','400 kHz internal oscillator   /   Internal soft-start   /   RT and SS open')
buck(133,84,'S','153','80.6k',5,'STM32    /    9 V   1 A')
buck(133,196,'L','103','40.2k',8,'BTS7960 logic and sensor    /    5 V   3 A total')
finish()

start('05_5V_NeoPixel_And_Battery_Monitor','05    LEDs and battery measurement','4 A continuous    /    ADC disconnect controlled by STM32 supply')
buck(133,84,'N','682','40.2k',10,'NeoPixel    /    5 V   4 A')
section(14,139,323,220,'B    /    BATTERY MONITOR     •     Ground shunt and normally open output')
label(32,161,'REV');R(48,161,'49.9k',False);R(72,161,'49.9k',False);wire((32,161),(42,161));wire((54,161),(66,161));wire((78,161),(155,161))
R(87,167,'10k');C(106,167,'100n');wire((87,173),(106,173));label(87,173,G)
chip(131,184,13,9,'LM4040A25IDBZR','Package_TO_SOT_SMD:SOT-23','lm4040','K:i:t0 A:p:b0 NC:n:r0')
wire((131,161),(131,171));label(131,197,G)
R(161,161,'4.7k',False)
chip(209,161,15,11,'AQY221N2S','Package_SO:SOP-4_4.4x2.6mm_P1.27mm','https://industry.panasonic.com/global/en/products/control/relay/photomos/number/aqy221n2s','LED+:a:l6 LED-:a:r6 B:b:r0 A:b:l0','K','Panasonic')
label(167,161,'ADC_IN',90);label(190,161,'ADC_SW',90);label(228,167,G,0);R(180,173,'390');wire((180,167),(190,167));label(180,179,'REF3V3')
wire((228,161),(285,161));label(251,161,'BAT_ADC',90);R(249,167,'47k');label(249,173,G);tp(265,161,'BAT_ADC');jack(285,161,'BAT_ADC','0-2.29','signal','A',G)
text(232,207,'REF3V3 must track MCU VDD. Check shutdown timing before connection.',1.65)
finish()
branches([('J_REG','JETSON',19,3,'P','931','158k',G),('S_REG','STM32',9,1,'X','2.55k','71.5k',G),('N_REG','NEOPIXEL',5,4,'T','750','36.5k',G)],'06_Sensitive','06    Compute and LED protection')
for i in range(2):
 branches([('M_REG','MOTOR_'+str(j+1),18,3,'T','931','150k','MGND') for j in range(i*2,i*2+2)],'0'+str(7+i)+'_Drives','0'+str(7+i)+'    Motor power   /   pair '+str(i+1))
 branches([('L_REG','BTS_LOGIC_'+str(j+1) if j<5 else 'ULTRASONIC',5,0.5,'X','5.11k','36.5k',G) for j in range(i*3,i*3+3)],('09' if not i else '10')+'_Logic','Logic distribution   /   group '+str(i+1))
start('11_Sequencing','11    Startup and ADC interlocks','Power supervision')
section(14,26,324,108,'A    /    HOLD CONVERTERS OFF DURING BUS CHARGE')
label(41,45,'HS_GOOD');wire((41,45),(276,45))
for j,name in enumerate(['JET_RUN','S_EN','L_EN','N_EN','MOT_RUN']):
 x=48+57*j
 part('D',x,56,'BAS70H,115',('Nexperia','BAS70H,115','Diode_SMD:D_SOD-123F','https://assets.nexperia.com/documents/data-sheet/BAS70H.pdf'))
 wire((x,45),(x,50))
 if j<4:label(x,62,name)
 else:
  R(x,68,'1.5k');label(x,74,name);C(x,80,'1u');label(x,86,'MGND');net(x,62,'M_HOLD')
note(24,79,'U2 pin 8 sinks the five EN currents until the pass device approaches conduction.',2.03,blue,True)
note(24,89,'The diode cathodes share HS_GOOD. Keep the motor delay capacitor on MGND.',1.96)
note(24,99,'Scope all five enable pins at low line and on fast restart. Only the motor path has an added delay.',1.87)
section(14,117,324,221,'B    /    MCU SUPPLY MONITOR AND POWERED-OFF ISOLATION')
chip(81,166,16,12,'TLV803EA30DBZR','Package_TO_SOT_SMD:SOT-23','tlv803e','GND:p:b0 RESET_N:c:r0 VDD:p:t-10')
chip(222,171,26,24,'TMUX1511PWR','Package_SO:TSSOP-14_4.4x5mm_P0.65mm','tmux1511','SEL1:i:l-5 S1:b:l-15 D1:b:r-15 SEL2:i:l3 S2:b:l9 D2:b:l15 GND:p:b0 D3:b:r15 S3:b:r9 SEL3:i:r3 D4:b:b16 S4:b:b9 SEL4:i:b-10 VDD:p:t-19')
wire((40,136),(203,136),(203,143));label(40,136,'REF3V3');flag(51,136);wire((71,136),(71,150))
C(40,152,'100n');wire((40,136),(40,146));label(40,158,G)
C(152,147,'100n');wire((152,136),(152,141));label(152,153,G)
R(123,150,'10k');wire((123,136),(123,144));wire((123,156),(123,166));wire((101,166),(192,166));net(134,166,'ADC_VALID')
label(81,182,G);label(192,156,'ADC_IN');label(252,156,'ADC_SW',0)
label(192,174,G);label(252,174,G,0);label(212,199,G);wire((222,199),(222,204));label(222,204,G)
wire((192,180),(180,180),(180,210),(265,210),(265,180),(252,180))
wire((180,186),(192,186));wire((252,186),(265,186))
for x in [231,238]:wire((x,199),(x,210))
R(280,210,'10k',False);wire((265,210),(274,210));label(286,210,G,0);net(246,210,'SPARE_BIAS')
note(23,198,'3.08 V nominal falling threshold',2,blue,True);note(23,207,'ADC_IN to ADC_SW to K1 on sheet 05',1.9)
finish()
def dump(i,y):
 g='MGND';a='MOTOR_'+str(i);z='BR'+str(i)+'_';cath=z+'12V'
 section(14,y,324,y+96,'CHANNEL '+str(i)+'    /    '+a+'    •    LOCAL BRAKING AFTER REVERSE BLOCKING')
 label(38,y+17,a);wire((38,y+17),(120,y+17))
 for x in (40,57):
  part('C',x,y+29,'+82u 35V',('Panasonic','35SVPF82M','Capacitor_SMD:CP_Elec_8x11.9','https://industrial.panasonic.com/cdbs/www-data/pdf/AAB8000/AAB8000C177.pdf'))
  wire((x,y+17),(x,y+23));label(x,y+35,g)
 for x in (79,96):
  R(x,y+23,'2k');wire((x,y+29),(x,y+36))
 wire((38,y+36+10),(38,y+40),(70,y+40),(70,y+36),(96,y+36))
 label(96,y+36,cath,0);flag(86,y+36)
 part('D',38,y+52,'12 V',('Diodes Inc','BZT52C12-7-F','Diode_SMD:D_SOD-123','https://www.diodes.com/part/view/BZT52C12'))
 C(63,y+52,'2.2u');wire((63,y+40),(63,y+46));wire((38,y+58),(63,y+58));label(38,y+58,g)
 R(79,y+48,'10k');wire((79,y+36),(79,y+42));wire((79,y+54),(79,y+62),(144,y+62))
 net(90,y+62,z+'REF')
 chip(79,y+75,11,8,'LM4040A25IDBZR','Package_TO_SOT_SMD:SOT-23','lm4040','K:i:t0 A:p:b0 NC:n:r0')
 wire((79,y+62),(79,y+63));label(79,y+87,g)
 R(120,y+35,'68.1k');wire((120,y+17),(120,y+29));wire((120,y+41),(120,y+50),(144,y+50))
 R(120,y+78,'10k');wire((120,y+50),(120,y+72));label(120,y+84,g)
 chip(167,y+56,19,13,'TLV1805DBVR','Package_TO_SOT_SMD:SOT-23-6','tlv1805','OUT:o:r0 V-:p:b8 IN-:i:l6 IN+:i:l-6 SHDN:i:b-8 V+:p:t-14')
 label(153,y+39,cath);wire((159,y+73),(175,y+73));label(159,y+73,g)
 R(167,y+22,'1M',False);wire((161,y+22),(135,y+22),(135,y+50));wire((173,y+22),(199,y+22),(199,y+56))
 net(135,y+42,z+'SENSE',90);net(199,y+48,z+'DRIVE',90)
 R(213,y+56,'390',False);wire((190,y+56),(207,y+56));wire((219,y+56),(238,y+56));net(222,y+56,z+'G')
 R(226,y+68,'100k');wire((226,y+56),(226,y+62));wire((226,y+74),(249,y+74),(249,y+66));label(226,y+74,g)
 fet(249,y+56)
 label(249,y+19,a);wire((249,y+19),(295,y+19));wire((249,y+37),(295,y+37));wire((249,y+37),(249,y+46));net(253,y+37,z+'SW')
 part('D',263,y+28,'B560C-13-F',('Diodes Inc','B560C-13-F','Diode_SMD:D_SMC','https://www.diodes.com/datasheet/download/B560C.pdf'))
 wire((263,y+19),(263,y+22));wire((263,y+34),(263,y+37))
 sym('J','BRAKE_'+str(i),307,y+28,[('BUS','passive',-12,-9,0),('SW','passive',-12,9,0)],rect(8,11),('JST','B2P-VH','Connector_JST:JST_VH_B2P-VH_1x02_P3.96mm_Vertical','https://www.jst-mfg.com/product/pdf/eng/eVH.pdf'))
 note(270,y+67,'HSC2003R3J',1.88,blue,True);note(270,y+74,'External   /   3.3 ohm',1.73)
 note(142,y+87,'Ideal trip 19.70 V    /    release 18.88 V    /    pin 2 switches to MGND',1.8,blue,True)
for k in [0,1]:
 n=str(12+k);start(n+'_Braking','%s    Motor braking   /   pair %d'%(n,k+1),'Shunt control')
 dump(1+2*k,25);dump(2+2*k,128);finish()


directory()
Path('Review.kicad_sym').write_text('(kicad_symbol_lib(version 20241209)(generator "kicad_symbol_editor")'+''.join(libs).replace('symbol "Review:', 'symbol "')+')')
for part,qty in [('XHP-2',6),('XHP-3',1),('SXH-001T-P0.6',15)]:bom.append(['Harness',qty,'Mate','JST',part,'Cable','https://www.jst-mfg.com/product/pdf/eng/eXH.pdf','Harness','Review','India source unverified'])
bom.append(['F1 holder',1,'MAXI vertical','Keystone Electronics','3581','Review:Keystone_3581_MAXI_REVIEW','https://ken.keyeuro.eu/pdf/3581.pdf','01','Hold','Review'])
for q,p in [(1,'39012020'),(1,'430250200'),(2,'39000038'),(2,'430300007')]:
 bom.append(['Harness',q,'Housing' if q==1 else 'Crimp','Molex',p,'Cable','https://www.molex.com/en-us/products/part-detail/'+p,'Harness','Hold','Review'])
for q,p in [(1,'PHR-2'),(2,'SPH-002T-P0.5S')]:
 bom.append(['Harness',q,'Housing' if q==1 else 'Crimp','JST',p,'Cable','https://www.jst-mfg.com/product/pdf/eng/ePH.pdf','Harness','Hold','Review'])

for q,m,p,v,d in [(4,'TE Connectivity','HSC2003R3J','3.3R 5% 200W chassis','https://www.mouser.in/c/?q=HSC2003R3J'),(4,'JST','VHR-2N','Brake mate','https://www.jst-mfg.com/product/pdf/eng/eVH.pdf'),(8,'JST','SVH-41T-P1.1','Brake crimp','https://www.jst-mfg.com/product/pdf/eng/eVH.pdf')]:
 bom.append(['Harness',q,v,m,p,'Off board',d,'12/13','Review','India source unverified'])
for row in bom:row[6]=datasheet(row[4],row[6])
for f,h,rows in [('BOM','Ref Qty Value Manufacturer MPN Footprint Datasheet Sheet Verification Sourcing',bom),('Connectors','Ref MPN Function Pin Signal V A Mate Status',sch)]:
 with open('sourcing/'+f+'.csv','w',newline='') as file:
  z=csv.writer(file);z.writerow(h.split());z.writerows(rows)