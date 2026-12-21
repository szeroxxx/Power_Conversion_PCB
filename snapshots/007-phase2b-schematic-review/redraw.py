from pathlib import Path
import csv,uuid,collections,math,re
P='Power_Conversion_PCB'
root='8714e5ff-686a-4ea5-ba55-2aab63e03eb2'
def u():return str(uuid.uuid4())
def m(x):return round(1.27*x,4)
def pt(x,y):return f'{m(x)} {m(y)}'
def fx(s=1.35,h=False):return f'(effects(font(size {s} {s}))'+(' (hide yes)' if h else '')+')'
def text(x,y,t,z=2):B.append(f'(text "{t}"(exclude_from_sim no)(at {pt(x,y)} 0){fx(z)}(uuid {u()}))')
def wire(*p):
 for a,b in zip(p,p[1:]):
  if a!=b:lines.append((a,b))
def label(x,y,t,rot=180):
 B.append(f'(global_label "{t}"(shape bidirectional)(at {pt(x,y)} {rot}){fx()}(uuid {u()}))');points.add((x,y))
def nc(x,y):B.append(f'(no_connect(at {pt(x,y)})(uuid {u()}))')
def start(n,title,desc):
 global B,L,lines,points,sid,path,sname,heading
 sname=n;heading=title;sid=u();path='/'+root+'/'+sid;pages.append((n,sid,title,desc));B=[];L=[];lines=[];points=set()
 text(85,18,title,3);text(221,18,desc,1.85)
def finish():
 deg=collections.Counter();edges=set()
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
 Path(n+'.kicad_sch').write_text(f'(kicad_sch(version 20250114)(generator "eeschema")(uuid {id})(paper "A3")(title_block(title "{title}")(date "2026-12-18")(rev "2B")(company "Power Conversion PCB | Engineering review"))(lib_symbols '+''.join(l)+')'+''.join(b)+')',encoding='utf8')
pages=[];libs=[];bom=[];sch=[];count=collections.Counter()
def line(*pp):return '(polyline(pts'+''.join(f'(xy {pt(x,-y)})' for x,y in pp)+')(stroke(width 0.3)(type default))(fill(type none)))'
def rect(w,h):return f'(rectangle(start {pt(-w,h)})(end {pt(w,-h)})(stroke(width 0.3)(type default))(fill(type background)))'
def sym(k,v,x,y,pins,art,info,dx=0,dy=-6,hidden=False):
 count[k]+=1;r=k+str(count[k]);uid=u()
 maker,part,fp,ds=info
 if not hidden:bom.append([r,1,v,maker,part,fp,ds,sname,'Review','India source unverified'])
 def props(a,b):return ''.join(f'(property "{key}" "{val}"(at {pt(a,b+2.4*i)} 0){fx(1.35,hidden or i>1)})' for i,(key,val) in enumerate(zip(['Reference','Value','Footprint','Datasheet','Manufacturer','MPN'],[r,v,fp,ds,maker,part])))
 lid='Review:'+r;lib=f'(symbol "{lid}"'+('(pin_names(hide yes))(pin_numbers(hide yes))' if k not in ['U','J','Q','K'] else '')+('(in_bom no)(on_board no)' if hidden else '(in_bom yes)(on_board yes)')+props(0,0)+f'(symbol "{r}_0_1"{art})(symbol "{r}_1_1"'
 for i,(name,typ,a,b,ang) in enumerate(pins,1):
  points.add((x+a,y+b))
  lib+=f'(pin {typ} line(at {pt(a,-b)} {ang})(length {m(4)})(name "{name}"{fx(1.2)})(number "{i}"{fx(1.15)}))'
  
 L.append(lib+'))')
 B.append(f'(symbol(lib_id "{lid}")(at {pt(x,y)} 0)(unit 1)'+('(in_bom no)(on_board no)' if hidden else '(in_bom yes)(on_board yes)')+f'(uuid {uid})'+props(x+dx,y+dy)+''.join(f'(pin "{i+1}"(uuid {u()}))' for i in range(len(pins)))+f'(instances(project "{P}"(path "{path}"(reference "{r}")(unit 1)))))')
 return r
def flag(x,y):sym('#FLG','PWR_FLAG',x,y,[('PWR','power_out',0,0,90)],line((-2,-4),(0,-5),(2,-4),(0,-3),(-2,-4)),('','','',''),hidden=True)
def tp(x,y,v):sym('TP',v,x,y,[('TP','passive',0,0,90)],line((-1,-4),(0,-5),(1,-4),(0,-3),(-1,-4)),('PCB','Copper test pad','TestPoint:TestPoint_Pad_D1.5mm','Board drawing'),0,-10)
def part(k,x,y,v,info,vert=True):
 a=[(-6,0,0),(6,0,180)];b=[(0,-6,270),(0,6,90)]
 art=rect(1,2) if vert else rect(2,1)
 if k=='C':art=line((0,-2),(0,-.6))+line((-2,-.6),(2,-.6))+line((0,2),(0,.6))+line((-2,.6),(2,.6))
 if k=='D' and v=='B160-13-F':b=b[::-1];art=line((-2,2),(2,2))+line((-2,-2),(2,-2),(0,2),(-2,-2))
 elif k=='D':art=line((-2,-2),(2,-2))+line((-2,2),(2,2),(0,-2),(-2,2)) if vert else line((-2,-2),(-2,2))+line((2,-2),(2,2),(-2,0),(2,-2))
 if k=='L':art=line((-2,0),(-1.5,-1),(-1,0),(-.5,-1),(0,0),(.5,-1),(1,0),(1.5,-1),(2,0))
 if k=='NT':art=line((-2,0),(2,0))
 return sym(k,v,x,y,[(str(i),'passive',*p) for i,p in enumerate(b if vert else a)],art,info,8 if vert else 0,-2 if vert else (3 if v in ['9.09','17.4','18.2','14.0'] else -7))
def R(x,y,v,vert=True):
 code=v.replace('k','').replace('.','K') if '.' in v else v.upper()+('R' if v.isdigit() else '')
 if v=='1000k':code='1000k'
 if v in ['9.09','17.4','18.2','14.0']:code=v.replace('.','R')
 return part('R',x,y,v,('Yageo','RT0603BRD07'+code+'L','Resistor_SMD:R_0603_1608Metric','https://www.yageo.com/en/Product/Index/rchip'),vert)
def sh(x,y,z,vert=False):
 part('R',x,y,str(int(z)/10)+'m',('Vishay','WSLP2512R'+z+'FEA','Resistor_SMD:R_2512_6332Metric','https://www.vishay.com/docs/30122/wslp.pdf'),vert)
def C(x,y,v):
 if v=='470u+':return part('C',x,y,'+470u 50V',('Panasonic','EEU-FR1H471','Capacitor_THT:CP_Radial_D12.5mm_P5.00mm','https://industrial.panasonic.com/ww/products/pt/aluminum-cap-lead/models/EEUFR1H471'))
 p,sz=caps[v];return part('C',x,y,v,('Murata',p,'Capacitor_SMD:C_'+sz,'https://psearch.en.murata.com/capacitor/product/'+p+'.html'))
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
 pins=[('S','passive',i,10,90) for i in [-3,0,3]]+[('G','input',-11,0,0),('D','passive',0,-10,270)]
 sym('Q',p,x,y,pins,rect(7,6),('Infineon',p,'Package_SON:Infineon_PG-TDSON-8_6.15x5.15mm','https://www.infineon.com/part/'+p),16,-3)
 wire((x-3,y+10),(x+3,y+10))
def divider(x,y,top,bot,net,g):
 R(x,y-6,top);R(x,y+6,bot);label(x,y-12,net);label(x,y+12,g)
def jack(x,y,a,v,i,kind,g):
 p,mk,fp,mate={'X':('B2B-XH-A','JST','Connector_JST:JST_XH_B2B-XH-A_1x02_P2.50mm_Vertical','XHP-2'),'A':('B3B-XH-A','JST','Connector_JST:JST_XH_B3B-XH-A_1x03_P2.50mm_Vertical','XHP-3'),'T':('XT30PW-M','Amass','Connector_AMASS:AMASS_XT30PW-M_1x02_P2.50mm_Horizontal','XT30-F'),'B':('XT90PW-M30.G.Y','Amass','Connector_AMASS:AMASS_XT90PW-M_1x02_P10.90mm_Horizontal','XT90-F'),'P':('PJ-102BH','Same Sky','Review:PJ102BH','5.5x2.5 centre +')}[kind]
 ns=[a,g]+(['REF3V3'] if kind=='A' else ['NC'] if kind=='P' else [])
 if kind in 'TB':ns.reverse()
 r=sym('J',a,x+12,y+3,[(('RET' if t==g else 'TIP+' if kind=='P' and j==0 else '+' if t==a and kind!='A' else t),'passive',-12,(0 if t==a else 6 if t==g else 12)-3,0) for j,t in enumerate(ns)],rect(8,8),(mk,p,fp,{'Amass':'https://www.china-amass.com/','JST':'https://www.jst-mfg.com/product/pdf/eng/eXH.pdf','Same Sky':'https://www.sameskydevices.com/product/resource/pj-102bh.pdf'}[mk]),0,-15)
 for j,t in enumerate(ns):sch.append([r,p,a,j+1,t,'0' if t==g else v if t==a else '3.3' if t=='REF3V3' else 'NC',i,mate,'Check mating face'])
 label(x,y+6,g)
 if kind=='P':nc(x,y+12)
 if kind=='A':label(x,y+12,'REF3V3')
 text(x+12,y+16,str(v)+' V   '+str(i)+' A' if kind!='A' else 'STM32 ADC',1.65)

ws='(footprint "WSL3637"(version 20240108)(generator "pcbnew")(layer "F.Cu")(attr smd)'
for j in range(4):
 ws+=f'(pad "{j+1}" smd rect(at {3.735 if j%2 else -3.735} {1.145 if j<2 else -4.115})(size 2.95 {7.62 if j<2 else 1.68})(layers "F.Cu" "F.Paste" "F.Mask"))'
Path('Review.pretty/WSL3637.kicad_mod').write_text(ws+')')

caps=eval(Path('../build.py').read_text().split('caps=')[1].splitlines()[0])
caps.update({'1n':('GRM1885C1H102JA01D','0603_1608Metric'),'10uHV':('GRM32EC72A106KE05L','1210_3225Metric'),'100nHV':('GRM31CR72A104KA01L','1206_3216Metric'),'330n':('GRM188R71C334KA01D','0603_1608Metric'),'33n':('GRM188R71H333KA61D','0603_1608Metric')})
G='GND';V='BUS'
start('01_Input_Protection','01    Battery entry and disconnect','6S   /   18.0 to 25.2 V   /   24 A nominal    •    Auto-restart')
jack(26,51,'BAT','18-25.2',24,'B',G)
label(16,51,'BAT',90);wire((26,51),(16,51),(16,77),(46,77));tp(28,77,'BAT');part('F',52,77,'25 A ATO',('Littelfuse','0ATO025.V','Fuse:FuseHolder_Blade_ATO_Littelfuse_FLR_178.6165','https://www.littelfuse.com/products/fuses/automotive-passenger-car/blade-fuses/ato.aspx'),False)
wire((58,77),(87,77),(87,66));fet(87,56);wire((87,46),(87,34),(143,34))
label(66,77,'FUSED',90);flag(61,77);label(112,34,'REV',90);flag(101,34)
part('D',122,48,'SMCJ28A',('Littelfuse','SMCJ28A','Diode_SMD:D_SMC','https://www.littelfuse.com/assetdocs/littelfuse_tvs_diode_smcj_datasheet.pdf'))
wire((122,34),(122,42));label(122,54,G)
chip(72,119,17,18,'LM74700QDBVTQ1','Package_TO_SOT_SMD:SOT-23-6','lm74700-q1','VCAP:o:l0 GND:p:l12 EN:i:l6 CATHODE:i:r0 GATE:o:r-10 ANODE:p:l-12')
wire((51,107),(33,107),(33,92),(64,92),(64,77));C(39,113,'1u');wire((39,119),(51,119));wire((51,125),(33,125),(33,107));label(51,131,G)
wire((93,109),(110,109),(110,92),(72,92),(72,56),(76,56));wire((93,119),(116,119),(116,34))
sym('R','2.30m  3W',157,34,[('I+','passive',-14,0,0),('I-','passive',14,0,180),('V+','passive',-5,9,90),('V-','passive',5,9,90)],rect(10,5),('Vishay','WSL36372L300FEA','Review:WSL3637','https://www.vishay.com/docs/30099/wsl3637.pdf'),0,-11)
wire((171,34),(249,34),(249,50));fet(249,60);wire((249,70),(249,78),(300,78));label(300,78,V,0);flag(297,78);tp(284,78,V)
chip(199,105,18,30,'LM5069MM-2/NOPB','Package_SO:MSOP-10_3x3mm_P0.5mm','lm5069','SENSE:i:l-18 VIN:p:l-24 UVLO:i:l0 OVLO:i:l18 GND:p:b-10 TIMER:b:b0 PWR:i:b10 PGD:c:r18 OUT:i:r0 GATE:o:r-20')
wire((152,43),(152,81),(177,81));wire((162,43),(162,87),(177,87));flag(152,57)
C(138,63,'100nHV');wire((138,57),(152,57));label(138,69,G)
wire((221,85),(232,85),(232,60),(238,60));wire((221,105),(249,105),(249,78))
divider(169,105,'53.6k','10k','REV',G);wire((169,105),(177,105))
divider(142,123,'19.6k','2k','REV',G);wire((142,123),(177,123))
label(189,139,G);C(199,145,'330n');wire((209,139),(219,139));R(219,145,'24.9k');wire((199,151),(219,151));label(199,151,G)
wire((221,123),(244,123));tp(244,123,'PGD');R(232,129,'100k');label(232,135,V)
for x in [267,289]:C(x,84,'470u+')
wire((267,90),(289,90));label(267,90,G)
bank(266,112,2,'10uHV',G,22);label(266,112,V)
part('NT',89,174,'STAR',('PCB','Net tie','NetTie:NetTie-2_SMD_Pad2.0mm','Board drawing'),False)
wire((83,174),(53,174));wire((95,174),(125,174));label(53,174,G);label(125,174,'MGND',0);flag(63,174);flag(114,174);tp(76,174,G);tp(104,174,'MGND')
text(88,191,'Join returns only at the protected bulk bank. Route sense leads separately.')
text(232,175,'OVLO 27.0 V nominal   /   UVLO divider senses REV')
text(232,187,'PGD is diagnostic only. Verify pass FET SOA before power-up.')
finish()
def branches(items,n,desc):
 start(n,desc,'TPS259470A   /   Auto-retry   /   FLT and AUX are open-drain test nodes')
 for i,(src,a,v,amps,k,ilm,ov,g) in enumerate(items):
  y=43+i*57
  text(39,y-15,a+'    /    '+str(v)+' V',2)
  label(35,y,src);wire((35,y),(132,y));C(47,y+6,'100n');label(47,y+12,g)
  for x,dy,val in [(85,9,{19:'100k',18:'100k',9:'49.9k',5:'20k'}[v]),(61,18,ov)]:
   wire((x,y),(x,y+dy-6));R(x,y+dy,val);wire((x,y+dy+6),(x,y+dy+8),(132,y+dy+8));bx=96 if dy==9 else x;wire((bx,y+dy+8),(bx,y+dy+8 if dy!=9 else y+29));R(bx,y+(35 if dy==9 else 32),'10k');label(bx,y+(41 if dy==9 else 38),g)
  chip(154,y+13,18,18,'TPS259470ARPWR','Review:RPW0010A','tps25947','EN:i:l4 OVLO:i:l13 AUXOFF:c:l-3 FLT:c:l-8 IN:p:l-13 OUT:v:r-13 DVDT:i:r-7 GND:p:b0 ILM:i:r0 ITIMER:b:r8')
  wire((132,y+5),(108,y+5),(108,y-5));tp(108,y-5,'FLT')
  wire((132,y+10),(120,y+10),(120,y-5));tp(120,y-5,'AUX')
  label(154,y+35,g)
  for x,d,val in [(233,6,'3.3n'),(211,13,ilm),(186,21,'33n' if v==18 else '2.2n')]:
   if d==13:
    base,trim={'931':('909','17.4'),'750':('732','9.09'),'2.55k':('2.55k','14.0'),'5.11k':('5.11k','18.2')}[ilm]
    wire((176,y+d),(193,y+d));R(199,y+d,trim,False);wire((205,y+d),(211,y+d));R(211,y+d+6,base)
   else:wire((176,y+d),(x,y+d));C(x,y+d+6,val)
   label(x,y+d+12,g)
  wire((176,y),(285,y));label(265,y,a,90);tp(248,y,a);C(257,y+6,'1u');label(257,y+12,g)
  if v==18:C(272,y+6,'10u');label(272,y+12,g)
  jack(285,y,a,v,amps,k,g)
 finish()

for motor in [False,True]:
 t='M' if motor else 'J';o=t+'_REG';g='MGND' if motor else G
 start('03_18V_Motors' if motor else '02_19V_Jetson','03    Motor power   /   18 V   12 A' if motor else '02    Jetson   /   19 V   3 A','LM5175   /   200 kHz   /   CCM with hiccup    •    Trial compensation')
 chip(121,112,19,54,'LM5175PWP','Package_SO:HTSSOP-28-1EP_4.4x9.7mm_P0.65mm_EP3.4x9.5mm','lm5175','EN:i:l-36 VIN:p:l-48 VISNS:i:l-43 MODE:i:l-28 DITH:i:l-22 RT:i:l-15 SLOPE:i:l-8 SS:i:l-2 COMP:o:l4 AGND:p:l10 FB:i:l18 VOSNS:i:l26 ISNS-:i:l32 ISNS+:i:l38 CSG:i:b-12 CS:i:r48 PGOOD:c:l48 SW2:i:r-4 HDRV2:o:r-16 BOOT2:i:r-10 LDRV2:o:r22 PGND:p:b0 VCC:v:r30 BIAS:p:r38 LDRV1:o:r14 BOOT1:i:r-42 HDRV1:o:r-48 SW1:i:r-34 EP:p:b12')
 bank(36,33,6 if motor else 3,'10uHV',g,18);label(36,33,V)
 wire((98,64),(30,64),(30,33),(36,33));wire((98,69),(90,69),(90,64))
 divider(43,76,'127k','10k',V,g);wire((43,76),(98,76))
 for y,x,v in [(84,72,'93.1k'),(97,59,'133k'),(104,46,'470p' if motor else '220p'),(110,29,'100n')]:
  wire((98,y),(x,y));(R if v.endswith('k') else C)(x,y+6,v);label(x,y+12,g)
 for y in [90,122]:label(98,y,g)
 wire((98,116),(65,116));C(79,122,'1n');label(79,128,g);R(65,122,'1.3k' if motor else '2.21k');C(65,134,'100n');label(65,140,g)
 wire((98,130),(87,130),(87,142),(53,142),(53,158),(35,158));divider(35,158,'215k' if motor else '226k','10k',o if motor else 'J_TRIM',g)
 if not motor:R(29,146,'1.5k',False);label(23,146,o)
 for y,d in [(138,o),(144,o),(150,t+'_PRE')]:label(98,y,d)
 nc(98,160)
 for x in [109,121,133]:label(x,170,g)
 for x in [210,279]:
  fet(x,68,not motor);fet(x,132,not motor)
  wire((x,78),(x,122));wire((x,142),(x,160))
 label(210,58,V);wire((144,64),(149,64),(149,51),(189,51),(189,68),(199,68));wire((144,126),(185,126),(185,132),(199,132))
 wire((144,96),(150,96),(150,85),(220,85),(220,96),(254,96),(254,68),(268,68));wire((144,134),(249,134),(249,132),(268,132))
 ind(243,100,'472' if motor else '682');wire((210,100),(237,100));wire((249,100),(279,100))
 wire((144,78),(178,78),(178,88),(210,88))
 wire((144,108),(279,108))
 for x,y in [(164,70),(184,102)]:
  wire((144,y),(x,y));C(x,y+6,'470n');wire((x,y+12),(x+8,y+12),(x+8,y+6 if y==102 else 78))
  if y==70:wire((x+8,78),(178,78))
  part('D',x,y-6,'B160-13-F',('Diodes Incorporated','B160-13-F','Diode_SMD:D_SMA','https://www.diodes.com/assets/Datasheets/B120.pdf'))
  label(x,y-12,t+'_VCC')
 wire((144,142),(176,142));label(176,142,t+'_VCC',0);bank(152,142,2,'2.2u',g)
 wire((144,150),(148,150),(148,177),(184,177));label(184,177,o,0);C(184,183,'1u');label(184,189,g)
 wire((144,160),(279,160));sh(239,166,'0030' if motor else '0100',True);label(239,172,g)
 wire((279,58),(279,33),(263,33));label(279,33,t+'_PRE',0);sh(257,33,'0070' if motor else '0130');wire((251,33),(246,33));label(246,33,o);flag(246,33)
 if motor:sh(257,47,'0070');wire((251,47),(246,47),(246,33));wire((263,47),(279,47))
 bank(40,188,10 if motor else 5,'10u',g,15);label(40,188,o);tp(48,188,o)
 text(255,188,'Kelvin sense both shunts. Boot diode cathodes face BOOT.',1.65)
 finish()
def buck(x,y,t,l,fb,n,title):
 o=t+'_REG';text(x-17,y-46,title,2.1)
 chip(x,y,16,32,'LM76005RNPR','Package_DFN_QFN:Texas_RNP0030B_WQFN-30-1EP_4x6mm_P0.5mm_EP1.8x4.5mm','lm76005','SW:b:r-19 SW:b:r-15 SW:b:r-11 SW:b:r-7 SW:b:r-3 BOOT:i:r-26 NC:n:b-14 VCC:v:l10 BIAS:p:r10 RT:i:l20 SS:i:l26 FB:i:r20 AGND:p:b-10 AGND:p:b-7 AGND:p:b-4 PGOOD:c:r26 SYNC:i:l15 EN:i:l0 NC:n:t-14 PVIN:p:l-24 PVIN:p:l-19 PVIN:p:l-14 NC:n:t14 PGND:p:b0 PGND:p:b3 PGND:p:b6 NC:n:t-9 NC:n:t-5 NC:n:t5 NC:n:t9 EP:p:b10')
 def w(*a):wire(*[(x+i,y+j) for i,j in a])
 for z in [-24,-19,-14]:w((-20,z),(-35,z))
 w((-35,-14),(-35,-24),(-110,-24));label(x-110,y-24,V);bank(x-109,y-24,3,'10uHV',G,19);C(x-52,y-18,'100nHV');label(x-52,y-12,G)
 divider(x-60,y,'130k','10k',V,G);w((-60,0),(-20,0))
 w((-20,10),(-46,10));C(x-46,y+16,'2.2u');label(x-46,y+22,G);label(x-20,y+15,G)
 for a,b in [(-20,20),(-20,26),(20,26)]:nc(x+a,y+b)
 w((-10,36),(10,36));label(x-10,y+36,G)
 for z in [-19,-15,-11,-7,-3]:w((20,z),(34,z))
 w((34,-19),(34,-3));w((20,-26),(43,-26));C(x+43,y-20,'470n');w((34,-14),(56,-14));ind(x+62,y-14,l);w((68,-14),(173,-14));tp(x+163,y-14,o);label(x+173,y-14,o,0);flag(x+151,y-14)
 w((20,10),(60,10));w((60,10),(74,10),(74,-14));C(x+43,y+16,'1u');label(x+43,y+22,G)
 w((20,20),(97,20));divider(x+97,y+20,fb,'10k',o,G)
 bank(x+82,y-14,min(n,6),'10u',G,14)
 if n>6:bank(x+118,y+14,n-6,'10u',G,14);w((171,-14),(171,14),(118,14))
start('04_9V_And_5V_Logic','04    Auxiliary conversion','400 kHz internal oscillator   /   Internal soft-start   /   RT and SS open')
buck(133,74,'S','153','80.6k',5,'STM32    /    9 V   1 A')
buck(133,169,'L','103','40.2k',8,'BTS7960 logic and sensor    /    5 V   3 A total')
finish()

start('05_5V_NeoPixel_And_Battery_Monitor','05    LEDs and battery measurement','4 A continuous    /    ADC disconnect controlled by STM32 supply')
buck(133,74,'N','682','40.2k',10,'NeoPixel    /    5 V   4 A')
text(95,126,'Battery measurement    /    shunt clamp to ground and normally open PhotoMOS',2)
label(32,161,'REV');R(48,161,'49.9k',False);R(72,161,'49.9k',False);wire((32,161),(42,161));wire((54,161),(66,161));wire((78,161),(155,161))
R(87,167,'10k');C(106,167,'100n');wire((87,173),(106,173));label(87,173,G)
chip(131,184,13,9,'LM4040A25IDBZR','Package_TO_SOT_SMD:SOT-23','lm4040','K:i:t0 A:p:b0 NC:n:r0')
wire((131,161),(131,171));label(131,197,G)
R(161,161,'4.7k',False)
chip(209,161,15,11,'AQY221N2S','Package_SO:SOP-4_4.4x2.6mm_P1.27mm','https://industry.panasonic.com/global/en/products/control/relay/photomos/number/aqy221n2s','LED+:a:l6 LED-:a:r6 B:b:r0 A:b:l0','K','Panasonic')
wire((167,161),(190,161));label(228,167,G);R(180,173,'390');wire((180,167),(190,167));label(180,179,'REF3V3')
wire((228,161),(285,161));label(251,161,'BAT_ADC',90);R(249,167,'1M');label(249,173,G);tp(265,161,'BAT_ADC');jack(285,161,'BAT_ADC','0-2.29','signal','A',G)
text(232,194,'REF3V3 must track MCU VDD. Check shutdown timing before connection.',1.65)
finish()
branches([('J_REG','JETSON',19,3,'P','931','158k',G),('S_REG','STM32',9,1,'X','2.55k','71.5k',G),('N_REG','NEOPIXEL',5,4,'T','750','36.5k',G)],'06_Sensitive','06    Compute and LED protection')
for i in range(2):
 branches([('M_REG','MOTOR_'+str(j+1),18,3,'T','931','150k','MGND') for j in range(i*2,i*2+2)],'0'+str(7+i)+'_Drives','0'+str(7+i)+'    Motor power   /   pair '+str(i+1))
 branches([('L_REG','BTS_LOGIC_'+str(j+1) if j<5 else 'ULTRASONIC',5,0.5,'X','5.11k','36.5k',G) for j in range(i*3,i*3+3)],('09' if not i else '10')+'_Logic','Logic distribution   /   group '+str(i+1))
B=[];text(100,21,'POWER CONVERSION PCB     /     6S Li-ion     •     317 W simultaneous',3)
text(238,21,'REV 2B   /   Engineering review only',2)
for i,(name,id,title,d) in enumerate(sorted(pages)):
 x=31+145*(i//5);y=42+31*(i%5)
 B.append(f'(sheet(at {pt(x,y)})(size {pt(126,16)})(stroke(width 0.3)(type default))(fill(color 0 0 0 0))(uuid {id})(property "Sheetname" "{name}"(at {pt(x,y-2)} 0){fx()})(property "Sheetfile" "{name}.kicad_sch"(at {pt(x,y+18)} 0){fx()})(instances(project "{P}"(path "/{root}"(page "{i+2}")))))')
 text(x+63,y+8,title,2.3)
text(91,199,'BUS feeds sheets 02 to 05. REG nets link to branch protection.')
B.append('(sheet_instances(path "/"(page "1")))')
save(P,root,'Power distribution | Sheet directory',B,[])
Path('Review.kicad_sym').write_text('(kicad_symbol_lib(version 20241209)(generator "kicad_symbol_editor")'+''.join(libs).replace('symbol "Review:', 'symbol "')+')')
for part,qty in [('XHP-2',7),('XHP-3',1),('SXH-001T-P0.6',17)]:bom.append(['Harness',qty,'Mate','JST',part,'Cable','https://www.jst-mfg.com/product/pdf/eng/eXH.pdf','Harness','Review','India source unverified'])
bom.append(['F1 holder',1,'ATO','Littelfuse','178.6165.0001','Fuse:FuseHolder_Blade_ATO_Littelfuse_FLR_178.6165','https://www.littelfuse.com/~/media/commercial-vehicle/datasheets/automotive-fuse-holders/ato/littelfuse-fuse-holder-ato-flr-pcb-datasheet.pdf','01','Review','India source unverified'])
for f,h,rows in [('BOM','Ref Qty Value Manufacturer MPN Footprint Datasheet Sheet Verification Sourcing',bom),('Connectors','Ref MPN Function Pin Signal V A Mate Status',sch)]:
 with open('sourcing/'+f+'.csv','w',newline='') as file:
  z=csv.writer(file);z.writerow(h.split());z.writerows(rows)

