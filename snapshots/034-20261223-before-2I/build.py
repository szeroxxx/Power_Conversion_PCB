from pathlib import Path
Path('Review.pretty').mkdir(exist_ok=True)
a='(footprint "RPW0010A"(version 20240108)(generator "pcbnew")(layer "F.Cu")(attr smd)'
for side in [-1,1]:
 for i,y in enumerate([-.7,-.225,.225,.7]):
  j=i+1 if side<0 else 10-i
  def pad(j,x,y,w,h):return f'(pad "{j}" smd roundrect(at {x} {y})(size {w} {h})(layers "F.Cu" "F.Paste" "F.Mask")(roundrect_rratio 0.15))'
  a+=pad(j,side*.9,y,.6,.3 if i in [0,3] else .25)
  if i in [0,3]:a+=pad(j,side*.725,.875 if i else -.875,.25,.65)
 a+=pad(5 if side<0 else 6,side*.25,0,.3,2.4)
Path('Review.pretty/RPW0010A.kicad_mod').write_text(a+')')
Path('fp-lib-table').write_text('(fp_lib_table(version 7)(lib(name "Review")(type "KiCad")(uri "${KIPRJMOD}/Review.pretty")(options "")(descr "Review only")))')
from pathlib import Path
import csv,uuid,collections
P='Power_Conversion_PCB'
root='8714e5ff-686a-4ea5-ba55-2aab63e03eb2'
def uid():return str(uuid.uuid4())
def fx(size=1.27,h=False):return f'(effects(font(size {size} {size}))'+(' (hide yes)' if h else '')+')'
def note(x,y,t):return f'(text "{t}" (exclude_from_sim no)(at {x} {y} 0){fx(2)}(uuid {uid()}))'
def save(name,u,body,lib='',paper='A0'):
 Path(name+'.kicad_sch').write_text(f'(kicad_sch(version 20250114)(generator "eeschema")(uuid {u})(paper "{paper}")(lib_symbols {lib}){body})')
index=note(129,17,'POWER CONVERSION  /  6S   |   Engineering review only   |   NO RELEASE')
bom=[];schedule=[];count=collections.Counter()
def sheet(n,title):
 global index,lib,body,sid,name,col,row,g
 name=n;sid=uid();lib=body='';col=row=0;g='GND'
 y=32+30*(int(n[:2])-1)
 index+=f'(sheet(at 25.4 {y})(size 90 17)(stroke(width 0.25)(type default))(fill(color 0 0 0 0))(uuid {sid})(property "Sheetname" "{n}" (at 25.4 {y-1} 0){fx()})(property "Sheetfile" "{n}.kicad_sch" (at 25.4 {y+18} 0){fx()})(instances(project "{P}"(path "/{root}"(page "{int(n[:2])+1}")))))'+note(190,y+8,title)
 body=note(220,21,n+'   /   '+title+'    |    DRAFT - verify ratings and land patterns')
libs=[]
def end():
 libs.append(lib.replace('symbol "Review:', 'symbol "'))
 save(name,sid,body,lib)
def add(k,v,nets,pins='',maker='',part='',fp='',ds='',types={}):
 global col,row,lib,body
 count[k]+=1;r=k+str(count[k]);u=uid()
 nets=nets.split();pins=pins.split() or ['1','2'];assert len(nets)==len(pins),(r,nets,pins)
 h=5.08+5.08*len(nets)
 if row+h+13>740:col+=1;row=0
 x=round(68.58+101.6*col,2);y=round(35.56+row,2);row+=h+12.7
 assert col<11
 if k=='R' and not part:
  maker='Yageo';fp='Resistor_SMD:R_0603_1608Metric';part='RT0603BRD07'+v.upper()+('R' if v.isdigit() else '')+'L' if '.' not in v else 'RT0603BRD07'+v.replace('k','').replace('.','K')+'L'
  ds='https://www.yageo.com/en/Product/Index/rchip'
 if k=='C' and not part:
  maker='Murata';part,sz=caps[v];fp='Capacitor_SMD:C_'+sz;ds='https://www.murata.com/en-global/products/capacitor/ceramiccapacitor'
 if maker=='TI':ds='https://www.ti.com/lit/ds/symlink/'+ds+'.pdf'
 if part=='PJ-102BH':ds='https://www.sameskydevices.com/product/resource/pj-102bh.pdf'
 if not ds:ds='https://www.digikey.in/en/products/result?keywords='+part
 bom.append([r,1,v,maker,part,fp,ds,'https://www.mouser.in/c/?q='+part,'HOLD'])
 def props(a,b):return ''.join(f'(property "{key}" "{val}" (at {a} {b+2.54*i} 0){fx(1.27,i>1)})' for i,(key,val) in enumerate(zip(['Reference','Value','Footprint','Datasheet','Manufacturer','MPN'],[r,v,fp,ds,maker,part])))
 lid='Review:'+r
 lib+=f'(symbol "{lid}"(in_bom yes)(on_board yes){props(0,5.08)}(symbol "{r}_0_1"(rectangle(start -15.24 0)(end 15.24 {-h+2.54})(stroke(width 0.254)(type default))(fill(type background))))(symbol "{r}_1_1"'
 for i,(pin,net) in enumerate(zip(pins,nets)):
  dy=5.08*(i+1);a=x-20.32;b=y+dy
  lib+=f'(pin {types.get(pin,"passive")} line(at -20.32 {-dy} 0)(length 5.08)(name "{pin}"{fx()})(number "{i+1}"{fx()}))'
  if net=='-':body+=f'(no_connect(at {a:.2f} {b:.2f})(uuid {uid()}))'
  else:body+=f'(wire(pts(xy {a:.2f} {b:.2f})(xy {a-12.7:.2f} {b:.2f}))(stroke(width 0)(type default))(uuid {uid()}))(global_label "{net}" (shape bidirectional)(at {a-12.7:.2f} {b:.2f} 180){fx()}(uuid {uid()}))'
 lib+='))'
 body+=f'(symbol(lib_id "{lid}")(at {x} {y} 0)(unit 1)(in_bom yes)(on_board yes)(uuid {u})'+props(x,y-5.08)+''.join(f'(pin "{j+1}"(uuid {uid()}))' for j in range(len(nets)))+f'(instances(project "{P}"(path "/{root}/{sid}"(reference "{r}")(unit 1)))))'
 return r
caps={'100n':('GRM188R71H104KA93D','0603_1608Metric'),'10u':('GRM32ER71H106KA12L','1210_3225Metric'),'2.2u':('GRM21BR71E225KA73L','0805_2012Metric'),'1u':('GRM21BR71H105KA12L','0805_2012Metric'),'470n':('GRM188R71C474KA88D','0603_1608Metric'),'3.3n':('GRM188R71H332KA01D','0603_1608Metric'),'2.2n':('GRM188R71H222KA01D','0603_1608Metric'),'10n':('GRM188R71H103KA01D','0603_1608Metric'),'220p':('GRM1885C1H221JA01D','0603_1608Metric'),'470p':('GRM1885C1H471JA01D','0603_1608Metric'),'100p':('GRM1885C1H101JA01D','0603_1608Metric')}
def C(a,v='100n',b=None,num=1):
 for _ in range(num):add('C',v,a+' '+(b or g))
def R(a,v,b=None):add('R',v,a+' '+(b or g))
def div(a,m,v,l='10k'):R(a,v,m);R(m,l)
def tp(a):add('TP',a,a,'TP','PCB','Bare pad','TestPoint:TestPoint_Pad_D1.5mm')
def fet(s,t,d,p='BSC016N06NS'):add('Q',p,' '.join([s]*3+[t]+[d]),'S S S G D5-8','Infineon',p,'Package_SON:Infineon_PG-TDSON-8_6.15x5.15mm','https://www.infineon.com/part/'+p,{'G':'input'})
def ic(p,n,pins,fp,d):
 add('U',p,n,pins,'TI',p,fp,d,{a:'input' for a in 'EN FB OVLO SYNC VISNS VOSNS CS CSG'.split()}|{a:'output' for a in 'GATE HDRV1 HDRV2 LDRV1 LDRV2'.split()}|{'PG':'open_collector','PGOOD':'open_collector','FLT':'open_collector','AUXOFF':'open_collector'})
def sh(a,b,v):
 for z in {'2.27m':['0025','0250'],'3m':['0030'],'10m':['0100'],'3.5m':['0070','0070'],'13m':['0130']}[v]:
  add('R',str(int(z)/10)+'m',a+' '+b,'+ -','Vishay','WSLP2512R'+z+'FEA','Resistor_SMD:R_2512_6332Metric','https://www.vishay.com/docs/30122/wslp.pdf')
def jack(fn,v,i,kind):
 p,m,fp,mate={'X':('B2B-XH-A','JST','Connector_JST:JST_XH_B2B-XH-A_1x02_P2.50mm_Vertical','XHP-2'),'A':('B3B-XH-A','JST','Connector_JST:JST_XH_B3B-XH-A_1x03_P2.50mm_Vertical','XHP-3'),'T':('XT30PW-M','Amass','Connector_AMASS:AMASS_XT30PW-M_1x02_P2.50mm_Horizontal','XT30-F'),'B':('XT90PW-M30.G.Y','Amass','Connector_AMASS:AMASS_XT90PW-M_1x02_P10.90mm_Horizontal','XT90-F'),'P':('PJ-102BH','Same Sky','Review:PJ102BH','5.5x2.5 centre +')}[kind]
 nets=[fn,g]+(['REF3V3'] if kind=='A' else ['-'] if kind=='P' else [])
 if kind in 'TB':nets.reverse()
 r=add('J',f'{fn}  {v}V {i}A  '+('1RET 2+' if kind in 'TB' else '1+ 2RET') if kind!='A' else '1 ADC  2 GND  3 REF',' '.join(nets),'ADC GND REF' if kind=='A' else 'TIP SHELL SWITCH' if kind=='P' else 'RET +' if kind in 'TB' else '+ RET',m,p,fp)
 for j,a in enumerate(nets):schedule.append([r,p,fn,j+1,a,'0' if a==g else v if a==fn else '3.3' if kind=='A' else 'NC',i,mate,'Proposed - verify drawing'])
 tp(fn)
sheet('01_Input_Protection','18-25.2 V  /  22 A nominal limit  /  star return')
jack('BAT', '18-25.2',22,'B')
add('F','25A ATO','BAT FUSED','','Littelfuse','0ATO025.V','Fuse:FuseHolder_Blade_ATO_Littelfuse_FLR_178.6165')
bom.append(['F1 holder',1,'ATO','Littelfuse','178.6165.0001','Fuse:FuseHolder_Blade_ATO_Littelfuse_FLR_178.6165','','','HOLD'])
ic('LM74700QDBVTQ1','CAP GND FUSED REV RG FUSED','VCAP GND EN CATHODE GATE ANODE','Package_TO_SOT_SMD:SOT-23-6','lm74700-q1')
C('CAP','100n','FUSED');fet('FUSED','RG','REV')
add('D','SMCJ30A','REV GND','K A','Littelfuse','SMCJ30A','Diode_SMD:D_SMC')
ic('TPS2491DGSR','UV VREF PROG TIMER GND PG BUS HG SENSE REV','EN VREF PROG TIMER GND PG OUT GATE SENSE VCC','Package_SO:MSOP-10_3x3mm_P0.5mm','tps2491')
sh('REV','SENSE','2.27m');fet('BUS','HG','SENSE');div('REV','UV','115k');div('VREF','PROG','82.5k');C('TIMER','100n');tp('PG');R('VREF','100k','PG');tp('BUS');tp('GND');tp('MGND')
for _ in range(2):add('C','470u 35V','BUS GND','+ -','Panasonic','EEU-FR1V471','Capacitor_THT:CP_Radial_D10.0mm_P5.00mm')
C('BUS','10u',num=2)
add('NT','STAR at input bulk','GND MGND','','PCB','Net tie','NetTie:NetTie-2_SMD_Pad2.0mm')
end()
def branch(src,a,v,i,k,ilm,ov):
 ic('TPS259470LRPWR',f'{a}_EN {a}_OV - {a}_FLT {src} {a} {a}_DV {g} {a}_IL {a}_IT','EN OVLO AUXOFF FLT IN OUT DVDT GND ILM ITIMER','Review:RPW0010A','tps25947')
 div(src,a+'_EN',{19:'100k',18:'100k',9:'49.9k',5:'20k'}[v])
 div(src,a+'_OV',ov);R(a+'_IL',ilm);C(a+'_DV','3.3n');C(a+'_IT','2.2n');C(a,'1u');C(src)
 if v==18:add('D','Motor transient screen',a+' '+g,'K A','Littelfuse','SMBJ20A','Diode_SMD:D_SMB')
 tp(a+'_FLT');jack(a,v,i,k)
def ind(a,b,l):
 p='XAL'+l+'MED';add('L',p,a+' '+b,'','Coilcraft',p,'Inductor_SMD:L_Coilcraft_XAL'+('1010-XXX' if l.startswith('1010') else l),'https://www.coilcraft.com/en-us/products/power/shielded-inductors/molded-inductor/xal/xal'+l[:4]+'/xal'+l+'/')
for m in [False,True]:
 sheet('03_18V_Motors' if m else '02_19V_Jetson','18 V 12 A  /  four motor power feeds' if m else '19 V 3 A  /  dedicated priority rail')
 g='MGND' if m else 'GND';t='M_' if m else 'J_';o=t+'REG'
 def N(x):return ' '.join(t+w if w not in ['BUS','-','GND','MGND'] else w for w in x.split())
 ic('LM5175PWP',N(f'EN BUS BUS MODE {g} RT SLOPE SS COMP {g} FB REG REG PRE {g} CS - SW2 H2 B2 L2 {g} VCC REG L1 B1 H1 SW1 {g}'),'EN VIN VISNS MODE DITH RT SLOPE SS COMP AGND FB VOSNS ISNS- ISNS+ CSG CS PGOOD SW2 HDRV2 BOOT2 LDRV2 PGND VCC BIAS LDRV1 BOOT1 HDRV1 SW1 EP','Package_SO:HTSSOP-28-1EP_4.4x9.7mm_P0.65mm_EP3.4x9.5mm','lm5175')
 for s,h,d in [('SW1','H1','BUS'),('CS','L1','SW1'),('SW2','H2','PRE'),('CS','L2','SW2')]:fet(N(s),N(h),N(d),'BSC016N06NS' if m else 'BSC028N06NS')
 ind(t+'SW1',t+'SW2','1510-472' if m else '1010-682')
 sh(t+'CS',g,'3m' if m else '10m');sh(t+'PRE',o,'3.5m' if m else '13m')
 div('BUS',t+'EN','127k');R(t+'MODE','93.1k');R(t+'RT','133k');C(t+'SLOPE','470p' if m else '220p');C(t+'SS');C(t+'VCC','2.2u');C(t+'COMP','100p');R(t+'COMP','10k',t+'ZERO');C(t+'ZERO','10n')
 if m:div(o,t+'FB','215k')
 else:R(o,'226k','J_TRIM');div('J_TRIM',t+'FB','1.5k')
 for j in '12':
  C(t+'B'+j,'470n',t+'SW'+j)
  add('D','Bootstrap',t+'B'+j+' '+t+'VCC','K A','Diodes Incorporated','B160-13-F','Diode_SMD:D_SMA')
 C(t+'VCC','2.2u');C(o,'1u')
 C('BUS','10u',num=6 if m else 3);C(o,'10u',num=10 if m else 5);tp(o)
 if m:
  for j in range(1,5):branch(o,'MOTOR_'+str(j),18,3,'T','953','150k')
 else:branch(o,'JETSON',19,3,'P','1.05k','158k')
 end()
def buck(t,l,fb,n):
 o=t+'REG';w=t+'SW'
 ic('LM76005RNPR',' '.join([w]*5+[t+'BOOT','-',t+'VCC',o,'-','-',t+'FB']+['GND']*3+['-','GND',t+'EN','-']+['BUS']*3+['-']+['GND']*3+['-']*4+['GND']),'SW SW SW SW SW BOOT NC VCC BIAS RT SS FB AGND AGND AGND PGOOD SYNC EN NC PVIN PVIN PVIN NC PGND PGND PGND NC NC NC NC EP','Package_DFN_QFN:Texas_RNP0030B_WQFN-30-1EP_4x6mm_P0.5mm_EP1.8x4.5mm','lm76005')
 C(t+'BOOT','470n',w);C(t+'VCC','2.2u');C(o,'1u');C('BUS','10u',num=3);C('BUS');ind(w,o,'1010-'+l);C(o,'10u',num=n);div(o,t+'FB',fb);div('BUS',t+'EN','130k');tp(o)
sheet('04_9V_And_5V_Logic','9 V 1 A  /  5 V logic 3 A total')
buck('S_','153','80.6k',5);branch('S_REG','STM32',9,1,'X','2.8k','71.5k')
buck('L_','103','40.2k',8)
for i in range(1,7):branch('L_REG','BTS_LOGIC_'+str(i) if i<6 else 'ULTRASONIC',5,0.5,'X','6.65k','36.5k')
end()
sheet('05_5V_NeoPixel_And_Battery_Monitor','5 V 5 A  /  battery ADC and external 3.3 V reference')
buck('N_','682','40.2k',10);branch('N_REG','NEOPIXEL',5,5,'T','665','36.5k')
for a,v,p in [('REV DIV','100k','1206100K'),('DIV GND','10k','120610K0'),('DIV BAT_ADC','1k','06031K00')]:add('R',v,a,'','Vishay','CRCW'+p+'FKTA','Resistor_SMD:R_'+('1206_3216Metric' if p.startswith('12') else '0603_1608Metric'))
C('DIV');add('D','BAT54S','GND REF3V3 BAT_ADC','A1 K2 K1/A2','Diodes Incorporated','BAT54S','Package_TO_SOT_SMD:SOT-23','https://www.diodes.com/assets/Datasheets/BAT54.pdf')
jack('BAT_ADC','0-2.29','signal','A')
end()
Path('Review.kicad_sym').write_text('(kicad_symbol_lib(version 20241209)(generator "kicad_symbol_editor")'+''.join(libs)+')')
Path('sym-lib-table').write_text('(sym_lib_table(version 7)(lib(name "Review")(type "KiCad")(uri "${KIPRJMOD}/Review.kicad_sym")(options "")(descr "Project review symbols")))')
save(P,root,index+'(sheet_instances(path "/"(page "1")))',paper='A4')
for f,h,data in [('BOM','Ref Qty Value Manufacturer MPN Footprint Source_or_lookup India_search Status',bom),('Connectors','Ref MPN Function Pin Signal V A Mate Status',schedule)]:
 with open('sourcing/'+f+'.csv','w',newline='') as file:
  z=csv.writer(file);z.writerow(h.split());z.writerows(data)
print(len(bom))

from pathlib import Path
for t,d in [('sym','Review.kicad_sym'),('fp','Review.pretty')]:
 Path(t+'-lib-table').write_bytes(('('+t+'_lib_table\n\t(version 7)\n\t(lib (name "Review") (type "KiCad") (uri "${KIPRJMOD}/'+d+'") (options "") (descr "Review"))\n)\n').encode())


