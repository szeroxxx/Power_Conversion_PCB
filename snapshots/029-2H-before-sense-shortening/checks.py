from book2 import *
import math,itertools
def dc(v):
 x=98.9417+(284.5071-98.9417)*math.log10(10*v)/4
 x0,y0,x1,y1=(157.9943,101.8066,185.6966,121.5165) if x<185.6966 else (185.6966,121.5165,238.1053,179.9576)
 y=y0+(x-x0)*(y1-y0)/(x1-x0)
 return 10**((210.5937-y)*4/(210.5937-78.7935)-1)
def i(v):return min(.0615,1.24*(13713.7/130000+.00118*v)/v)/.00225975
data=[]
for v in [x/10 for x in range(20,253)]+[28.15,45.4]:
 for tc in [50,75,85,100]:
  h=dc(v)*(175-tc)/150
  data.append(dict(VDS=v,Case_C=tc,Id_A=round(i(v),5),P_W=round(v*i(v),4),DeratedDC_A=round(h,4),ScreenRatio=round(h/i(v),4),Case='Pack' if v<=25.2 else 'Sensitivity only'))
out('calculations/SOA_sweep',data)
print(min((a['ScreenRatio'],a['VDS']) for a in data if a['Case_C']==85 and a['Case']=='Pack'))
a=[]
for label,v,current,ms,limit,energy,case,tj in [
 ('Ramp start, worst instantaneous power',25.2,i(25.2),12.79,dc(25.2)*.6,.435,85,115),
 ('Hard short in regulated foldback',25.2,i(25.2),89.83,dc(25.2)*.6,6.67,85,115),
 ('Reapply only after fault cleared and case cool',25.2,i(25.2),89.83,dc(25.2)*.6,6.67,85,115),
 ('OVLO forced gate discharge, screening rectangle',45.4,20,.1,108,.0908,85,106.8),
 ('Breaker edge, assume 2 uH, 4.6 us response',25.2,116,.0046,225,.0135,85,108.4),
 ('Conduction 1 second reference',.0816,20,1000,'package',1.632,73.66,74.32)]:
 a.append(dict(Ref='Q2',Event=label,VDS=v,Id=round(current,3),Power_W=round(current*v,3),Duration_ms=ms,Energy_J=energy,Bound_A=limit,Ratio=round(limit/current,3) if isinstance(limit,(float,int)) else 'see thermal',Case_C=case,Tj_C=tj))
out('reports/MOSFET_SOA',a)
ef=[];pins0=[]
for j,I,ilm,top,ov,vi in [('Jetson',3,926.4,100,150,[18.68,19,19.32]),('Motor each',3,926.4,100,158,[17.7,18,18.3]),('MCU',1,2564,49.9,61.9,[8.93,9.06,9.23]),('Logic / ultrasonic each',.5,5128.2,29.4,27.4,[4.95,5.02,5.11]),('LED',4,707.09,29.4,27.4,[4.95,5.02,5.11])]:
 lo=(2970 if I>=1 else 2822)/(ilm*1.0035);hi=(3700 if I>=1 else 3833)/(ilm*.9965)
 ef.append(dict(Rail=j,A=I,Ilm_R=ilm,TripLow=round(lo,3),Nom=round(3334/ilm,3),High=round(hi,3),Spare_pct=round(100*(lo/I-1),2),Drop_mV=I*45,Watts=round(I*I*.045,5),Tj_C=round(50+74.5*.045*I*I,2),OVlow=round(1.183*(1+(ov+8.87)*.9965/10.035)-.0001*(ov+8.87),3),OVnom=round(1.2*(1+(ov+8.87)/10),3),OVhigh=round(1.223*(1+(ov+8.87)*1.0035/9.965)+.0001*(ov+8.87),3)))
 for v in vi+[23,25.2,28.15,45.4]:
  en=[];ovp=[]
  for b,d,e,t,l in itertools.product([.9965,1.0035],repeat=5):
   inj=.0001 if l>1 else -.0001
   en.append(min(2.52 if top<100 else 100,(v+inj*top*b)*10*d/(top*b+10*d)))
   ovp.append(min((v+inj*(ov*b+8.87*t))*10*d/(ov*b+8.87*t+10*d),(2.52+inj*8.87*t)*10*d/(8.87*t+10*d)))
  pins0.append(dict(Rail=j,Vin=v,ENlow_est=round(min(en),4),ENhigh=round(max(en),4),OVlow_est=round(min(ovp),4),OVhigh=round(max(ovp),4),Scope='pin stress only, IN outside operating range' if v>23 else 'energized'))
out('calculations/eFuse',ef);out('calculations/PinSweep',pins0)
print(ef[-1],ef[1])
thermal=[]
for r,name,pw,theta in [('Q1','reverse FET',1.088,35),('Q2','pass FET',1.632,14.9),('R1','shunt',.9361,35),('F1','fuse element',1.2,35),('F1 holder','contacts',.32,40),('J1','both poles',.4,30),('Input pours','loop allocation',1.2,None),('U3','control and gate drive',.88,33.1),('U4','control and gate drive',.88,33.1),('Q3-Q6','hottest device',.41,32),('Q7-Q10','hottest device',2.21,30),('L1','winding plus core allowance',.46,30),('L2','winding plus core allowance',1.55,30),('L3','winding plus core allowance',.16,35),('L4','winding plus core allowance',.34,35),('L5','winding plus core allowance',.44,35),('R16','pulse',.29,38),('R17','average',.117,38),('R25','pulse',.75,38),('R26,R27','average each',.252,38),('U5','converter',.84,32),('U6','converter',1.514,32),('U7','converter',1.782,32),('U9,U12,U13,U17,U18','per protected output',.405,74.5),('U10','protected output',.045,74.5),('U11','protected output',.72,74.5),('U14-U16,U19-U21','per protected output',.01125,74.5),('J3,J6,J7,J11,J12','per pair 4 mohm',.036,50),('J5','pair',.064,50),('J4','pair',.004,50),('J8-J10,J13-J15','pair',.001,50),('Q11-Q14','per pulsed brake, duty averaged',.04,40)]:
 thermal.append(dict(Ref=r,Source=name,Loss_W=pw,Assumed_K_W=theta,Estimate_C=round(50+theta*pw,1) if theta else 'distributed',Ambient_C=50,Airflow='200 LFM local minimum, forced'))
out('calculations/Thermal',thermal)

