from pathlib import Path
import re
s=Path('../snapshots/021-2G-before-OVLO/gen.py').read_text(encoding='utf8')
s=s.replace('768240006','1700010106')
s=s.replace('def branches(items,n,desc):','ovcount=0;guardcount=0\ndef branches(items,n,desc):\n global ovcount,guardcount')
a=s.index('   wire((x,y),(x,y+dy-6))')
b=s.index('  chip(154,y+13',a)
s=s[:a]+"""   if dy==9:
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
"""+s[b:]
s=s.replace("19:'20.16',18:'19.20',9:'9.78',5:'5.58'","19:'20.26',18:'21.22',9:'9.69',5:'5.55'")
s=s.replace("if k=='Z':r='U'+str(31+count[k]);uid=ids.get(r,u());dx=10;dy=-3;","if k=='Z':r='U'+str(31+count[k]);uid=ids.get(r,u());dx=10 if x>80 else -10;dy=-3;")
s=s.replace("if k=='F':art=","if k=='F':art=")
s=s.replace("REV  2G      /      HOLD   •   DO NOT BUILD","REV  2G      /      ENGINEERING REVIEW")
Path('gen.py').write_text(s,encoding='utf8')

