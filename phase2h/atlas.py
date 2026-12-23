from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
import pymupdf as f
from utilh import *
from pathlib import Path
H=761;W=1080
p=Path('tmp/pdfs');p.mkdir(exist_ok=True,parents=True)
v=Path('reports/views')
c=canvas.Canvas(str(p/'plates.pdf'),pagesize=(W,H))
ink='#102D40';sea='#096E70';orange='#A74717';gray='#466073';lite='#EAF1F3';green='#D2F0E8';sand='#FFE8D6'
def rect(x,y,w,h,k):
 c.setFillColor(HexColor(k));c.rect(x,H-y-h,w,h,stroke=0,fill=1)
def txt(x,y,t,size=15,k=ink,b=False):
 c.setFont('Helvetica-Bold' if b else 'Helvetica',size);c.setFillColor(HexColor(k));c.drawString(x,H-y,t)
def line(x,y,a,b,k,w=2):
 c.setStrokeColor(HexColor(k));c.setLineWidth(w);c.line(x,H-y,a,H-b)
def head(n,title,sub):
 rect(0,0,W,8,sea);txt(48,47,'POWER CONVERSION PCB     /     6S     +     317 W                                            DESIGN REVIEW     /     REV 2H',14,sea,1)
 txt(48,96,title,32,ink,1);txt(48,128,sub,16,gray)
 line(48,704,1032,704,ink,1);txt(48,731,'22 DEC 2026     /     PROTOTYPE REVIEW ONLY',12,gray,1);txt(974,731,'%02d'%n,14,gray,1)
def table(x,y,widths,rows,h=36,sz=14):
 for i,row in enumerate(rows):
  rect(x,y+i*h,sum(widths),h,ink if i==0 else (lite if i%2 else '#F8FAFB'))
  j=x
  for u,w in zip(row,widths):
   txt(j+10,y+i*h+h*.64,str(u),sz,'#FFFFFF' if i==0 else ink,i==0 or j==x);j+=w
head(1,'Double-sided power distribution','240 x 180 mm   /   4 copper layers   /   446 fitted assemblies   /   19 connectors   /   51 test pads')
c.drawImage(str(v/'3D-top.png'),35,192,width=589,height=455,mask='auto')
for i,(k,a) in enumerate([('279 top   /   167 bottom','Power stages above, monitor and controls below.'),('2,589 segments   /   1,213 vias','All vias pass through the full board.'),('240 functional nets','498 schematic references matched to pads.'),('0 errors   /   0 warnings','0 opens and 0 schematic parity issues.'),('20 A continuous design input','Forced air required. Validate hot operation.')]):
 y=199+i*83;txt(645,y,k,21,sea,1);txt(645,y+27,a,14,gray)
txt(48,664,'Read with Layout_Review.md for the stackup basis, mesh assumptions, assembly limits and external harness checks.',15,gray);c.showPage()
head(2,'Layer stack and field solution','FR-4   /   1.60 mm nominal   /   ENIG   /   PCBWay option 4 reference geometry   /   illustration enlarged at the surfaces')
rows=[['Layer','Material','mm','Dk','Df','Role']]
for i,(layer,mat,h,dk,df,role) in enumerate([
('Mask','Epoxy','0.020','3.80','0.025','Top coating'),('L1','2 oz finished','0.070','-','-','Top stages and signals'),('PP','7628 RC46%','0.1855','4.74','0.020','Pressed dielectric'),('L2','1 oz','0.035','-','-','GND and MGND'),('Core','FR-4','0.930','4.60','0.020','Core dielectric'),('L3','1 oz','0.035','-','-','Bus and rail pours'),('PP','7628 RC46%','0.1855','4.74','0.020','Pressed dielectric'),('L4','2 oz finished','0.070','-','-','Bottom and returns'),('Mask','Epoxy','0.020','3.80','0.025','Bottom coating')]):
 rows.append([layer,mat,h,dk,df,role])
table(48,163,[73,121,82,64,66,191],rows,36,14)
y=173
for k,h,a in zip([sea,orange,lite,orange,lite,orange,lite,orange,sea],[13,30,40,21,122,21,40,30,13],['','L1     70 um','','L2     35 um','0.930 mm core','L3     35 um','','L4     70 um','']):
 rect(682,y,349,h,k)
 if a:txt(740,y+h/2+5,a,14,ink if k==lite else '#FFFFFF',1)
 y+=h
txt(48,565,'50 ohm reference only     /     L1 over L2 or L4 over continuous L3',20,sea,1)
txt(48,596,'0.268 mm width    +    0.1855 mm dielectric    +    0.070 mm copper    +    0.020 mm mask    =    50.07 ohm model',16)
txt(48,629,'No impedance class assigned. The field solver assumes a rectangular section and an uninterrupted reference plane.',15)
txt(48,657,'Modeled sum 1.551 mm. Confirm pressed thickness, mask, Df, etch and final tolerance with the selected process.',15,gray)
c.showPage()
head(3,'Return paths and single-point bond','Top view   /   west and east zones shown schematically   /   the only board connection between GND and MGND is NT1')
for x,k,col,title in [(48,green,sea,'WEST     /     GND'),(575,sand,orange,'EAST     /     MGND')]:
 rect(x,168,457,394,k);txt(x+22,205,title,20,col,1)
for i,(a,b) in enumerate([('J1 negative    /    C4 + C5 return','NT1 motor-side pad'),('L1    Jetson, MCU and lighting','L1    Motor converter and braking'),('L2    GND reference plane','L2    MGND reference plane'),('L3    Local ground under monitor','L3    Motor return assistance'),('L4    GND pour and ADC network','L4    MGND pour and driver returns')]):
 y=231+63*i
 for x,k,t in [(68,sea,a),(596,orange,b)]:
  rect(x,y,416,42,'#FFFFFF');txt(x+15,y+27,t,16,k,1)
  if i:line(x+395,y-21,x+395,y,k,3)
line(484,252,596,252,ink,6);rect(509,233,62,36,ink);txt(521,257,'NT1',15,'#FFFFFF',1)
txt(48,601,'NT1     /     8 mm bond at (138, 28) mm beside the protected bus bulk capacitors',18,ink,1)
txt(48,636,'310 GND vias and 230 MGND vias. Keep mounting hardware insulated. The Q2 heatsink is electrically live.',15)
txt(48,667,'Check external BTS logic returns, cable shields, USB and test equipment for a second bond before applying power.',15,gray)
c.showPage()
head(4,'Copper and temperature screens','Analytical lane widths at hot copper resistivity. Dimensions describe equivalent paths, not minimums at every pad.')
table(48,158,[241,74,105,105,115,115,105,120],[['Path','A','mm wide','Cu, um','mm long','Drop, mV','Rise, K','Vias*']]+[list(i.values())[:5]+[i['Drop_mV'],i['Rise_K_screen'],i['ParallelViasIfFullTransfer']]for i in rd('calculations/Copper')],29,13)
txt(48,568,'* Full layer transfer at 0.75 A per barrel. The filled board also carries current on parallel pours and plated terminals.',15)
txt(48,601,'Q2 case 73.7 C     /     motor FET 116.3 C     /     U7 107.0 C     /     U11 103.6 C',19,sea,1)
txt(48,632,'Estimates use 50 C local air and 200 LFM forced flow. Q2 case target is 75 C. Verify on a thermally soaked assembly.',15)
txt(48,662,'The thermal and voltage-drop CSVs separate device estimates, plane areas and numerical copper-path results.',15,gray)
c.showPage();c.save()
doc=f.open(p/'plates.pdf');toc=[[1,s,i+1] for i,s in enumerate(['Overview','Stackup','Grounding','Thermal and copper'])]
for n in ['Placement','Top','Bottom','Layers','3D-top','3D-bottom']:
 if '3D' in n:
  toc.append([1,n,len(doc)+1]);page=doc.new_page(width=W,height=H);page.insert_image(f.Rect(0,0,W,H),filename=str(v/(n+'.png')))
 else:
  other=f.open(v/(n+'.pdf'))
  for i,page in enumerate(other):
   s=({'Layers':['L1 top','L2 return','L3 distribution','L4 bottom','Front silkscreen','Back silkscreen'],'Placement':['Placement top','Placement bottom']}.get(n,[n+' routing']))[i]
   toc.append([1,s,len(doc)+1]);new=doc.new_page(width=W,height=H)
   if n=='Placement':new.show_pdf_page(new.rect,other,i)
   else:
    m=page.rect.width-681 if n=='Bottom' else 0
    new.insert_text((58,33),'2H    /    '+s.upper()+'     +     '+('MIRRORED' if n=='Bottom' else 'BOARD COORDINATES'),fontsize=14,fontname='hebo',color=(.05,.3,.36))
    new.show_pdf_page(f.Rect(32,51,1048,744),other,i,clip=f.Rect(m,0,m+681,511))
doc.set_toc(toc);doc.save('reports/Review_2H.pdf',garbage=4,deflate=True)
for i,n in [(1,'Stackup'),(2,'Grounding')]:doc[i].get_pixmap(matrix=f.Matrix(2,2)).save(str(v/(n+'.png')))
print(len(doc))
