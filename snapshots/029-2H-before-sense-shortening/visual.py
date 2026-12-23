from place import *
import pymupdf as f,csv
from pathlib import Path
navy=(.035,.14,.24);teal=(0,.39,.39);rust=(.70,.25,.07);sil=(.86,.89,.92);slate=(.32,.4,.46)
doc=f.open()
def tx(x,y,t,k=12,c=navy,b=False):
 p.insert_text((x,y),str(t),fontsize=k,color=c,fontname='hebo' if b else 'helv')
def page(head,num):
 global p
 p=doc.new_page(width=1120,height=776)
 tx(44,40,'POWER CONVERSION PCB     /     6S LI-ION       +       REV 2G',12,teal,True)
 tx(877,40,'ENGINEERING REVIEW       /       '+str(num).zfill(2),11,slate,True)
 tx(43,80,head,28,navy,True)
 p.draw_line((44,99),(1074,99),color=sil)
 tx(44,749,'240 x 180 mm     /     2 - 1 - 1 - 2 oz     /     1.60 mm FR-4',11,slate)
 tx(786,749,'Review only.  No manufacturing or power-up release.',11,rust,True)
page('Placement and vertical access',1)
def X(x):return 49+x*3.35
def Y(y):return 116+y*3.35
def box(a,b,c,d):return f.Rect(X(a),Y(b),X(c),Y(d))
p.draw_rect(box(0,0,240,180),color=navy,fill=(.97,.98,.99))
p.draw_rect(box(138,0,240,180),color=None,fill=(1,.959,.93))
for a,b,c,d,t in [(1,1,137,38,'INPUT'),(1,39,44,67,'ADC'),(45,39,86,68,'JETSON CONTROL'),(88,39,137,73,'9V'),(1,69,90,101,'19V'),(1,108,78,139,'5V  /  LED'),(80,106,137,139,'5V  /  LOGIC'),(1,141,137,179,'5V PORTS'),(139,1,239,43,'BRIDGES 1 + 2'),(139,57,239,119,'18V'),(139,136,239,179,'BRIDGES 3 + 4')]:
 p.draw_rect(box(a,b,c,d),color=sil,width=.65)
for r,(a,b,c,d) in boxes.items():
 col=rust if r.startswith('J') or r=='F1' else teal if r.startswith(('Q','L','U','NT')) else (.73,.80,.84)
 p.draw_rect(box(a,b,c,d),fill=col,color=None)
 if r.startswith(('J','L','NT')) or r in ['Q2','F1','C4','C5']:tx(X((a+c)/2)-6,Y((b+d)/2)+2,r,6.7,(1,1,1) if col!= (.73,.80,.84) else navy,True)
for x,y,r in json.load(open('jobs.json'))[2][:6]:p.draw_circle((X(x),Y(y)),3.35*r,color=slate,width=.9)
p.draw_line((X(138),Y(0)),(X(138),Y(180)),color=rust,dashes='[3 3]')
for x,y,s in [(25,32,'INPUT PROTECTION'),(12,65,'BAT ADC'),(12,101,'JETSON'),(89,74,'STM32'),(31,138,'NEOPIXEL'),(93,138,'LOGIC'),(170,53,'MOTOR POWER'),(176,129,'MGND')]:tx(X(x),Y(y),s,9,navy,True)
for i,(a,b) in enumerate([('NORTH EDGE','J1 battery   /   F1 MAXI'),('','J4 STM32'),('','J6 + J7 motors 1 + 2'),('','J16 + J17 dump loads'),('WEST EDGE','J2 ADC   /   J3 Jetson'),('','J5 NeoPixel'),('SOUTH EDGE','J8-10, J13-14 BTS logic'),('','J15 ultrasound'),('','J11 + J12 motors 3 + 4'),('','J18 + J19 dump loads'),('MECHANICAL','Vertical extraction only'),('','Isolated M3 hardware'),('','Keep live Q2 fins clear'),('','Forced air across board'),('','No hot plugging')]):
 y=140+38*i
 if a:tx(877,y,a,11,teal,True)
 tx(877,y+20,b,13,navy)
p.get_pixmap(matrix=f.Matrix(1.65,1.65)).save('reports/views/Placement.png')
page('Power flow and return paths',2)
for x,y,w,t,u,c in [(47,134,205,'J1 + F1','6S    /    25 A MAXI',navy),(290,134,210,'U1 + Q1 + D1','Reverse and surge',navy),(539,134,220,'R1 + U2 + Q2','Hot swap    /    latched',navy),(795,134,275,'C4 + C5','VBUS_PROT    /    filtered bus',navy),(47,320,180,'U3    /    Jetson','19 V   x   3 A',teal),(246,320,180,'U5    /    MCU','9 V   x   1 A',teal),(445,320,180,'U6    /    Logic','5 V   x   6 x 0.5 A',teal),(644,320,180,'U7    /    LED','5 V   x   4 A',teal),(843,320,227,'U4    /    Motor bridges','18 V   x   4 x 3 A',rust)]:
 p.draw_rect((x,y,x+w,y+72),color=None,fill=c);tx(x+15,y+28,t,14,(1,1,1),True);tx(x+15,y+52,u,12,(1,1,1))
for a,b in [(252,290),(500,539),(759,795)]:p.draw_line((a,170),(b,170),color=navy,width=2)
p.draw_polyline([(925,206),(925,262),(137,262)],color=navy,width=2)
for i,x in enumerate([137,336,535,734,925]):
 c=rust if i==4 else teal
 p.draw_line((x,262),(x,320),color=navy,width=2)
 p.draw_line((x,392),(x,509),color=c,width=2)
 tx(x+9,430,['U9','U10','U14-16,19-21','U11','U12-13,17-18'][i],11,c,True)
 tx(x+9,451,['J3','J4','J8-10,13-15','J5','J6-7,11-12'][i],11,c)
p.draw_line((66,509),(787,509),color=teal,width=5);p.draw_line((811,509),(1068,509),color=rust,width=5)
p.draw_rect((786,501,812,517),fill=navy,color=None)
tx(66,536,'GND   /   BATTERY RETURN, LOGIC, COMPUTE AND ADC',12,teal,True);tx(735,536,'NT1    8 mm',12,navy,True);tx(860,536,'MGND    /    MOTORS',12,rust,True)
for i,q in enumerate(['BAT_REV feeds the protected battery monitor. J2 returns to GND. Route REF3V3 from the switched MCU supply.','The motor converter and four local brake circuits return to MGND. J16-19 connect floating dump resistors across each motor rail and drain.','NT1 joins the two return domains beside the bus bulk bank. Isolate external control paths if driver grounds would bridge this connection.']):tx(47,594+i*34,q,14,navy)
p.get_pixmap(matrix=f.Matrix(1.4,1.4)).save('reports/views/Returns.png')
page('Q2   /   Derated steady-fault screen',3)
rows=[a for a in csv.DictReader(open('calculations/SOA_sweep.csv',encoding='utf-8-sig')) if a['Case_C']=='85' and 10<=float(a['VDS'])<=25.2]
xx=lambda v:102+(v-10)*42
yy=lambda i:630-24*i
for i in range(0,21,4):
 p.draw_line((102,yy(i)),(742,yy(i)),color=sil);tx(64,yy(i)+4,i)
for i in [10,13,16,19,22,25.2]:tx(xx(i)-6,652,i)
tx(99,133,'Current   /   A',12,slate);tx(615,683,'Drain voltage   /   V',12,slate)
for key,col in [('DeratedDC_A',teal),('Id_A',rust)]:p.draw_polyline([(xx(float(a['VDS'])),yy(float(a[key]))) for a in rows],color=col,width=3)
for i,(a,b,c) in enumerate([('4.44 A','85 C DC estimate',teal),('2.945 A','Controller corner',rust),('1.51x','Minimum ratio',navy),('73.7 C','20 A case estimate',navy),('89.73 ms','Timer upper estimate',navy)]):
 tx(805,181+101*i,a,24,c,True);tx(805,205+101*i,b,13,slate)
tx(48,712,'TI SLPS540C Figure 4-10. Assumed power-limit spread and fixed case. See HotSOA.md for pulse and cooling limits.',12,slate)
p.get_pixmap(matrix=f.Matrix(1.3,1.3)).save('reports/SOA.png')
a=f.open();a.insert_pdf(doc,from_page=2,to_page=2);a.save('reports/Q2_Hot_SOA.pdf')
for i,name in enumerate(['top','bottom']):
 page('Assembly view   /   '+name,4+i);p.insert_image(f.Rect(80,109,1040,724),filename='reports/views/3D-'+name+'.png')
doc.set_toc([[1,s,i+1] for i,s in enumerate(['Placement','Power and returns','Q2 stress','Top','Bottom'])]);doc.save('reports/Review_2G.pdf',garbage=4,deflate=True)
