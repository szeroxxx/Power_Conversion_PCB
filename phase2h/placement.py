import pymupdf as f
from place import *
doc=f.open()
dark=(.045,.14,.22);ink=(.1,.24,.34);teal=(.016,.42,.39);hot=(.77,.31,.11);gray=(.3,.42,.51)
for bot in [False,True]:
 p=doc.new_page(width=1210,height=870)
 def txt(x,y,t,k=10,c=dark,bold=False):
  p.insert_text((x,y),t,fontname='hebo' if bold else 'helv',fontsize=k,color=c)
 def X(x):return 43+(240-x if bot else x)*4
 def Y(y):return 100+y*4
 def box(a,b,c,d):
  x,u=sorted([X(a),X(c)]);return f.Rect(x,Y(b),u,Y(d))
 name='Bottom' if bot else 'Top'
 txt(43,36,'POWER CONVERSION   /   6S   +   REVISION 2H',12,teal,True)
 txt(43,75,name+' placement',26,dark,True)
 txt(710,72,'VIEWED FROM '+name.upper()+'    /    '+('MIRRORED X' if bot else 'COMPONENT SIDE'),12,gray,True)
 p.draw_rect(box(0,0,138,180),fill=(.94,.975,.985),color=None)
 p.draw_rect(box(138,0,240,180),fill=(1,.955,.92),color=None)
 p.draw_rect(box(0,0,240,180),color=dark)
 p.draw_line((X(138),100),(X(138),820),color=hot,dashes='[3 3]')
 for r,bb in boxes.items():
  if (r in back)!=bot:
   if not bot:continue
   if not (r.startswith(('Q','J','U','L','F')) or r in ('C4','C5')):continue
   p.draw_rect(box(*bb),color=(.67,.74,.78),width=.45,dashes='[2 2]')
 for r,bb in boxes.items():
  if (r in back)!=bot:continue
  u,v,w,h=bb;col=hot if r.startswith(('J','F','Q','L')) else teal if r.startswith(('U','TP','NT','K')) else ink
  a=box(*bb);p.draw_rect(a,fill=col,color=None)
  size=min(8,a.height*.69,a.width/(len(r)*.74));textlen=f.get_text_length(r,fontname='hebo',fontsize=size)
  txt((a.x0+a.x1-textlen)/2,(a.y0+a.y1)/2+.32*size,r,size,(1,1,1),True)
 for x,y,r in json.load(open('jobs.json'))[2]:
  p.draw_circle((X(x),Y(y)),4*r,color=gray,width=.7)
  p.draw_circle((X(x),Y(y)),2 if r<2 else 5,fill=gray,color=None)
 rows=[('ASSEMBLIES','167 bottom' if bot else '279 top'),('FIDUCIALS','FD4 - FD6' if bot else 'FD1 - FD3'),('NORTH','Battery and fuse','STM32, M1 and M2','Brake 1 and 2'),('WEST','ADC, Jetson, LED'),('SOUTH','BTS logic, sonar','M3 and M4','Brake 3 and 4'),('REFERENCE','Blue field   GND','Tan field   MGND','NT1 at 138, 28'),('SERVICE','8 mm standoffs','7 mm hardware OD','Withdraw vertically')]
 y=130
 for title,*lines in rows:
  txt(1025,y,title,10.5,teal,True);y+=22
  for l in lines:txt(1025,y,l,12);y+=19
  y+=20
 txt(43,846,'240 x 180 mm     /     4 layers     /     2 - 1 - 1 - 2 oz     /     Dashed outlines show opposite-side equipment on the bottom map.',11,gray)
 p.get_pixmap(matrix=f.Matrix(2,2)).save('reports/views/Placement-'+name+'.png')
doc.save('reports/views/Placement.pdf',deflate=True)
