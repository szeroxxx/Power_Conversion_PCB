import pymupdf as f,csv,math,re
from pathlib import Path
def read(file):
 with open('sourcing/'+file+'.csv',encoding='utf-8-sig') as q:return list(csv.DictReader(q))
items=read('Purchase')
bom=read('BOM')
doc=f.open('reports/Schematic.pdf')
blue=(.09,.24,.52);dk=(.08,.19,.27);teal=(0,.38,.43);muted=(.28,.37,.46)
def txt(p,x,y,t,size=14,col=dk,bold=False,width=None):
 font='hebo' if bold else 'helv'
 if width:size=min(size,size*width/max(1,f.get_text_length(str(t),fontname=font,fontsize=size)))
 p.insert_text((x,y),str(t),fontname=font,fontsize=size,color=col)
def goto(p,rect,n,pt=(0,0)):
 p.insert_link({'kind':f.LINK_GOTO,'from':f.Rect(rect),'page':n,'to':f.Point(*pt)})
def uri(p,rect,url):
 p.insert_link({'kind':f.LINK_URI,'from':f.Rect(rect),'uri':url})
def fmt(refs):
 a=refs.split(', ')
 if not all(re.fullmatch(r'[A-Z]+[0-9]+',s) for s in a):return refs
 prefix=re.match(r'[A-Z]+',a[0])[0];ns=sorted(int(s[len(prefix):]) for s in a)
 intervals=[]
 for n in ns:
  if intervals and intervals[-1][-1]+1==n:intervals[-1].append(n)
  else:intervals.append([n])
 return prefix+', '.join(str(s[0]) if len(s)==1 else str(s[0])+'-'+str(s[-1]) for s in intervals)
toc=doc.get_toc()
cols=(69,408,461,604,868,1170,1320,1450)
dest={};xref={}
for i in range(14):
 xref[i]={}
 for x0,y0,x1,y1,t,*_ in doc[i].get_text('words'):
  if x0<1235 and re.fullmatch(r'(U|K|D|Q|J|R|C|L|F)\d+',t):xref[i][t]=f.Rect(x0-2,y0-2,x1+2,y1+2)
for i in range(math.ceil(len(items)/23)):
 pg=doc.new_page(width=doc[0].rect.width,height=doc[0].rect.height)
 toc.append([1,'Order codes   /   '+str(i+1),15+i])
 txt(pg,67,69,'POWER CONVERSION PCB     /     REV 2G',16,teal,True)
 txt(pg,67,119,'Component and supplier index',35,dk,True)
 txt(pg,67,154,'Select a reference to return to the circuit, an order code for technical data or a supplier for a lookup. Review only. Purchasing on hold.',15,muted)
 txt(pg,1450,76,'INDEX     %02d  /  05'%(i+1),18,blue,True)
 txt(pg,1450,117,'Sheet directory',16,teal,True)
 goto(pg,(1448,94,1615,126),0)
 pg.draw_rect(f.Rect(59,182,1620,214),fill=blue,color=None)
 for a,b in zip(cols,['REFERENCES','QTY','MAKER','ORDER CODE','VALUE OR DEVICE','MOUNT','SHEET','LISTING']):txt(pg,a,204,b,13,(1,1,1),True)
 for j,r in enumerate(items[23*i:23*i+23]):
  y=215+j*37
  if j%2==0:pg.draw_rect(f.Rect(59,y,1620,y+32),fill=(.947,.966,.984),color=None)
  link=r['IndiaURL'] or r['Listing'];p=r['MPN']
  supplier='Mouser IN' if 'mouser.in/' in link else 'Mouser' if 'mouser.' in link else 'DigiKey' if 'digikey.' in link else 'Unverified'
  vs=[fmt(r['Ref']),r['Qty'],r['Manufacturer'],r['OrderCode'],r['Value'],r['Mount'],r['Sheet'],supplier]
  for k,t in enumerate(vs):
   if k==0 and len(t)>48:
    import textwrap
    parts=textwrap.wrap(t.replace(', ',','),58,break_long_words=True)
    if len(parts)==2:
     for z,v in enumerate(parts):txt(pg,cols[0],y+13+13*z,v,11.6,blue,False,326)
     continue
    if len(parts)>2:
     txt(pg,cols[0],y+21,r['Ref'].split(',')[0]+' and '+str(int(r['Qty'])-1)+' more   /   see BOM.csv',13,blue)
     continue
   if k==6 and len(t)>23:t=t.replace(', ',',')

   txt(pg,cols[k],y+21,t,14.5,teal if k==7 and link else blue if k==0 else dk,k in [3,7],(cols+(1620,))[k+1]-cols[k]-9)
  if r['Datasheet'].startswith('https'):uri(pg,(600,y+1,865,y+30),r['Datasheet'])
  if link:uri(pg,(1448,y+1,1617,y+30),link)
  dest[p,r['DNP']]=(14+i,y)
  first=r['Ref'].split(',')[0]
  if first=='HS1':first='Q2'
  if first.startswith('F1'):first='F1'
  for idx in xref:
   if first in xref[idx]:
    goto(pg,(62,y,398,y+30),idx);break
 txt(pg,67,1120,'Review only. Verify harness continuity and cooling. A listing does not establish stock or approve a component for assembly.',15,dk)
 txt(pg,67,1150,'Full ratings, application limits and electrical checks are in calculations/Power.md and reports/Review.md. Copper pads and NT1 are board features.',14,muted)
n=0;missing=[]
for r in bom:
 if r['Mount'] in ('PCB feature','Harness') or r['Ref'] in ['F1 holder','HS1']:continue
 s=int(r['Sheet'][:2]);ref=r['Ref'];target,y=dest[r['MPN'],r['DNP']]
 if ref not in xref[s]:missing.append(ref);continue
 goto(doc[s],xref[s][ref],target,(0,max(y-90,0)));n+=1
for i in range(1,14):
 p=doc[i]
 goto(p,(1250,137,1540,189),14)
 goto(p,(100,72,224,126),0)
for i in range(13):
 x=(18+198*(i//7)+17)*3.6;y=(62+25*(i%7)+14)*3.6
 goto(doc[0],(x,y,x+186*3.6,y+19*3.6),i+1)
txt(doc[0],120,1100,'Select a sheet above, then select a component reference to find its order code.     /     Open parts index',14,teal,True)
goto(doc[0],(119,1078,890,1108),14)
doc.set_toc(toc)
doc.set_metadata({'title':'6S Power Conversion PCB | Schematic and order codes | 2G','subject':'Design review • No manufacturing release'})
doc.save('reports/Power_Conversion_2G.pdf',garbage=3,deflate=True)
d=f.open('reports/Power_Conversion_2G.pdf')
print('References',n,'Missing',missing,'links',sum(len(p.get_links()) for p in d))
for i in [0,14,15,16,17,18]:d[i].get_pixmap(matrix=f.Matrix(.5,.5)).save('pub%d.png'%i)


