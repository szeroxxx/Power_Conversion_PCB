from pathlib import Path
import math,csv,pymupdf as f
def dc(v):
 # TI SLPS540C figure 4-10, red curve. PDF page coordinates in points.
 x=98.9417+(284.5071-98.9417)*math.log10(10*v)/4
 assert 157.9943<=x<=238.1053
 x0,y0,x1,y1=(157.9943,101.8066,185.6966,121.5165) if x<185.6966 else (185.6966,121.5165,238.1053,179.9576)
 y=y0+(x-x0)*(y1-y0)/(x1-x0)
 return 10**((210.5937-y)*4/(210.5937-78.7935)-1)
def amps(v):return min(55/2.30,(23200/130000+.00118*v)/(.0023*v))
def limit(v):return 175-150*1.3*amps(v)/dc(v)
with open('calculations/SOA_sweep.csv','w',encoding='utf-8-sig',newline='') as out:
 w=csv.writer(out);w.writerow(['VDS_V','PreFault_Case_C','Demand_A','Power_W','DC25_A_est','HotBound_A_est','RatioToNominal','TI_1.3_screen','TC_for_1.3_C_est','Scope'])
 for v in sorted(set([i/10 for i in range(32,253)]+[28.13,45.4])):
  for tc in [25,50,70,75,80,85,100,125]:
   hot=dc(v)*(175-tc)/150
   w.writerow([v,tc,round(amps(v),4),round(amps(v)*v,3),round(dc(v),3),round(hot,3),round(hot/amps(v),3),'MEETS SCREEN' if hot>=1.3*amps(v) else 'INSUFFICIENT EVIDENCE',round(limit(v),2),'Pack envelope' if v<=25.2 else 'Separate transient sensitivity'])
assert min(range(32,253),key=lambda j:limit(j/10))==252
def retry(vh,vl,ic,idis):
 t=vh/ic;pause=7*(vh-vl)*(1/ic+1/idis)+(vh-.3)/idis
 return t/(t+pause)
print('Worst retry sensitivity',max((retry(h,l,i,d),h,l,i,d) for h in (3.76,4.16) for l in (1.187,1.313) for i in (51,120) for d in (1.25,3.75)))
doc=f.open();p=doc.new_page(width=660,height=778)
dark=(.06,.16,.26);red=(.71,.2,.1);green=(0,.42,.40);gray=(.29,.36,.42);line=(.82,.86,.88)
def label(x,y,s,size=11,c=dark,b=False):
 font='hebo' if b else 'helv'
 assert x+f.get_text_length(s,fontname=font,fontsize=size)<645,s
 p.insert_text((x,y),s,fontsize=size,fontname=font,color=c)
label(43,42,'POWER CONVERSION PCB     /     REVISION 2F                                         ELECTRICAL REVIEW',10,green,True)
label(42,88,'Q2   /   Hot short at full charge',26,dark,True)
label(43,114,'CSD19536KTT     25.2 V across drain and source     15.53 ms nominal     29.61 ms timer corner',11,gray)
p.draw_rect((42,137,618,198),fill=(.94,.96,.97),color=None)
for x,n,t in [(54,'3.59 A','Nominal fault'),(194,'4.67 A','Target with 1.3x'),(338,'4.44 A','DC bound at 85 C'),(484,'~80 C','Case boundary')]:
 label(x,164,n,17,dark,True);label(x,184,t,10,gray)
label(43,231,'Derated current vs. case temperature before the short',14,dark,True)
X=lambda t:80+(t-25)*5.18
Y=lambda a:456-(a-2)*31
for a in range(2,9):
 p.draw_line((80,Y(a)),(598,Y(a)),color=line,width=.6);label(48,Y(a)+3,str(a)+' A',9,gray)
for t in [25,40,55,70,85,100,115,125]:label(X(t)-8,475,str(t),9,gray)
p.draw_line((80,Y(dc(25.2))),(598,Y(dc(25.2)/3)),color=green,width=2.3)
for m,c in [(1.3,red),(1,gray)]:p.draw_line((80,Y(m*amps(25.2))),(598,Y(m*amps(25.2))),color=c,width=1.3,dashes='[5 3] 0')
p.draw_circle((X(limit(25.2)),Y(1.3*amps(25.2))),3.7,color=red,fill=red)
label(101,279,'Conservative DC bound',10,green,True);label(97,363,'1.3x target',10,red,True);label(97,398,'Nominal demand',10,gray,True)
label(286,498,'Case temperature (C)',10,gray)
label(42,537,'HOLD     /     Actual case temperature and retry history are unknown',13,red,True)
for i,t in enumerate(['The 10 ms curve is shorter than the programmed event. The DC curve gives a conservative','screen for longer pulses. At 85 C the ratio is about 1.24x. Missing the target on this screen','does not establish device failure. It means the required margin has not been demonstrated.','','At 20 A, the assumed hot channel dissipates 1.63 W. At 50 C local air, a 75 C case target','requires about 15.3 K/W case to local air, including the board and neighbouring heat sources.','These temperatures are design examples. Confirm thermal limits and pulse history before use.']):
 label(43,560+i*16,t,11,gray)
p.draw_line((42,687),(618,687),color=line)
label(43,710,'TI CSD19536KTT, Fig. 4-10      /      TI LM5069, Eqs. 9 and 19, pp. 20-22',10,green,True)
label(43,734,'See calculations/HotSOA.md and SOA_sweep.csv for assumptions and detailed results.',10,gray)
for x,w,url in [(43,167,'csd19536ktt.pdf#page=6'),(215,296,'lm5069.pdf#page=21')]:p.insert_link({'kind':f.LINK_URI,'from':f.Rect(x,696,x+w,717),'uri':'https://www.ti.com/lit/ds/symlink/'+url})
doc.save('reports/Q2_Hot_SOA.pdf')
p.get_pixmap(matrix=f.Matrix(1.4,1.4)).save('reports/SOA.png')

