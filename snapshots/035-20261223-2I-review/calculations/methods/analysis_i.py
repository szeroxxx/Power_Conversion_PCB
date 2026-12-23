from nets import *
C,V,P,N=net('reports')
def num(r):
 s=re.search(r'([0-9.]+)([Mkmnu]?)',V[r]);return float(s[1])*{'k':1000,'M':1e6,'m':.001,'u':1e-6,'n':1e-9,'':1}[s[2]]
def R(i):return num('R'+str(i))
def emit(fn,a):
 for d in a:
  for k,x in d.items():
   if isinstance(x,float):d[k]=round(x,6)
 out('calculations/'+fn,a)
a=[];b=[];t=[];vnom=[18,22.2,25.2];tol=.0035;ratio=(1+tol)/(1-tol)
for i in range(9,22):
 r='U'+str(i);k=46+6*(i-9);s=P[r];rail=s['6'];I=3 if rail.startswith(('JET','MOTOR'))else 4 if i==11 else 1 if i==10 else .5
 lm=R(k+4)+R(k+5);e=.15 if I<=1 else .11;ilim=3334/lm;tr=150+i
 assert s['9']==P[f'R{k+4}']['1'] and s['2'] in P[f'R{tr}'].values()
 ct=next(r for r in V if r.startswith('C')and s['10']in P[r].values())
 ro=(R(k+2)+R(tr))/R(k+3);ru=R(k)/R(k+1)
 def ov(x):return x*(1+ro)
 z=next(x for x in C if x.startswith('J')and rail in P[x].values())
 a.append(dict(IC=r,Source=s['5'],Out=rail,Port=z,Rated_A=I,EN_R=f'R{k}/R{k+1}',OV_R=f'R{k+2}+R{tr}/R{k+3}',ILM_R=f'R{k+4}+R{k+5}',Ohm=lm,Min_A=ilim*(1-e)/(1+tol),Nom_A=ilim,Max_A=ilim*(1+e)/(1-tol),UVmin=1.183*(1+ru/ratio),UVnom=1.2*(1+ru),UVmax=1.223*(1+ru*ratio),OVmin=1.183*(1+ro/ratio),OVnom=ov(1.2),OVmax=1.223*(1+ro*ratio),EN28V_unclamped=28/(1+ru/ratio),ENclamp='/'.join(x for x in C if x.startswith('U')and P[x].get('1')==s['1']and x!=r)or 'none',OV28V_unclamped=28/(1+ro/ratio),OVclamp=next((x for x in C if x.startswith('U')and P[x].get('1')in set(P[f'R{tr}'].values())- {s['2']}),'-'),Tcap=ct,Blank_min_ms=.9*num(ct)*1.286/2.5e-6*1000,Blank_max_ms=1.1*num(ct)*1.741/1.2e-6*1000,Drop45_mV=45*I,Loss45_W=.045*I**2,Latch='L',Status='UNVERIFIED dynamic trip'))
emit('eFuse',a)
for z,(r,vo,io,ind,sat,irms,dcr,f,c,rt,rb) in enumerate([('U3',19,3,6.8,21.8,14,8.9,180,51,R(13)+R(15),R(14)),('U4',18,12,4.7,39,21,3.8,180,101,R(23),R(24)),('U5',9,1,15,15.5,9.9,18.6,350,111,R(30),R(31)),('U6',5,3,10,17.5,11.5,14.8,350,177,R(34),R(35)),('U7',5,4,6.8,21.8,14,8.9,350,221,R(38),R(39))]):
 lo,nom,hi=(.788,.8,.812)if z<2 else(.987,1.006,1.017)
 for bat in vnom:
  vi=bat-.30;boost=vo>vi;d=1-vi/vo if boost else vo/vi
  di=(vi*d if boost else (vi-vo)*d)/(ind*.8*f)*1e3
  avg=io*vo/(.9*vi) if boost else io;pk=avg+di/2;rr=math.hypot(avg,di/math.sqrt(12))
  dv=(io*d*1e6 if boost else di*1e6/8)/(.4*c*f)
  b.append(dict(IC=r,FBpin=P[r]['11'if z<2 else '12'],L='L'+str(z+1),Input=bat,Bus=vi,Io=io,IdealMode='boost' if boost else 'buck',Duty=d,VoLo=lo*(1+rt/rb/ratio),VoNom=nom*(1+rt/rb),VoHi=hi*(1+rt/rb*ratio),Fmin_kHz=f,Lmin_uH=.8*ind,Ripple_pp_A=di,Peak=pk,RMS=rr,Sat_A=sat,Irms20_A=irms,HotCu_W=rr**2*dcr*.001*1.4,Cnom_uF=c,CapRipple_A=io*math.sqrt(d/(1-d)) if boost else di/math.sqrt(12),RippleCapOnly_mV=dv,CapIn_RMS_A=di/math.sqrt(12)if boost else io*math.sqrt(d*(1-d)),Loop='UNVERIFIED at light and full load'))
emit('Stability',b)
a=[]
for name,e in [('target',[.93,.94,.90,.89,.9]),('stress',[.90,.91,.86,.85,.86])]:
 # distribution losses at loads, pre-branch regulator conversion efficiencies
 po=[57,216,9,15,20];loss=[.045*3**2+.03,4*.045*9+.24,.045+.01,6*.045*.25+.06,.045*16+.07]
 rails=sum((p+pl)/eta for p,pl,eta in zip(po,loss,e))+.85
 for bat in vnom:
  # Rds 1.7; shunt, fuse, holder, J1 plus network
  res=(1.6*1.7+2.4*1.7+2.34+3.5+1+1+(22.8974+4.3182+1.8497+5.0791+19.8903+12.0541)/20)/1000
  inp=(bat-math.sqrt(bat**2-4*res*rails))/(2*res)
  a.append(dict(Corner=name,Battery=bat,Out_W=sum(po),Efficiencies='/'.join(map(str,e)),Bus_W=rails,Series_mOhm=res*1000,I_A=inp,Margin20_A=20-inp,Bus_V=bat-inp*res,TotalLoss_W=bat*inp-317,BoardEfficiency=317/bat/inp,Model='Assumptions only'))
emit('Power',a);print(a[0],a[3])
def thermal(r,loss,theta,free,limit,note):
 t.append(dict(Ref=r,W=loss,KperW_air=theta,KperW_still=free,Air50=50+theta*loss,AirPlus5=55+theta*loss,HalfwayPlus5=55+loss*(theta+free)/2,StillPlus5=55+free*loss,LimitOrGoal=limit,Air5Margin=limit-55-theta*loss,Model=note))
thermal('Q1',400*.0016*1.7,36,60,125,'RDS screen at 10 V x1.7')
thermal('Q2 case',400*.0024*1.7,14.5,22.5,75,'RDS screen + HS1 10 or 18 +4.5 interface')
thermal('Q2 stressed case',400*.0024*1.7*1.1,14.5,22.5,75,'10 percent additional thermal load')
thermal('F1',400*.0035,32,48,85,'hot fuse 3.5 mOhm provisional 85 C design target')
thermal('R1',400*.0023*1.0175,42,70,110,'hot shunt')
for j in range(5):
 i=max((x for x in b if x['L']==f'L{j+1}'),key=lambda x:x['HotCu_W'])
 thermal(i['L'],i['HotCu_W']+[.25,.6,.15,.24,.3][j],28,48,110,'I rms hot winding + assumed core')
 if j<2:
  for k in range(4):
   x=i['RMS'];w=.0028*1.7*x*x+.5*25.2*x*30e-9*220000+.22
   thermal('Q'+str(3+4*j+k),w,34,54,125,'per-device hard switching envelope, not simultaneous')
 else:
  x=i['RMS'];d=[9,5,5][j-2]/25.2
  thermal(f'U{j+3}',x*x*(.15*d+.085*(1-d))+.5*25.2*x*20e-9*450000+.12,31,50,115,'integrated buck')
for q in rd('calculations/eFuse'):
 thermal(q['IC'],float(q['Loss45_W']),68,100,115,'45 mOhm switch, check operating point')
emit('Thermal',t);print([(x['Ref'],x['AirPlus5'])for x in t if x['Ref']in ('Q7','U7','L2','Q2 stressed case','F1','U11')])
a=[]
for v in sorted(set([n/10 for n in range(10,282)]+[45.4,28.4])):
 x=98.941696+math.log10(v/.1)*(284.50711-98.941696)/4
 if x<157.9943:y=101.80661
 elif x<185.69661:y=101.80661+(x-157.9943)*(121.51653-101.80661)/(185.69661-157.9943)
 else:y=121.51653+(x-185.69661)*(179.95764-121.51653)/(238.105255-185.69661)
 dc=10**(3-4*(y-78.7935)/131.80017)
 im=min(.0615,1.24*(R(6)*(1+tol)/130000/v+.00118))/(R(1)*.9825)
 a.append(dict(Vds=v,Power_W=v*im,Limit_A=im,Need_A=im*1.3,DC25_A=dc,DC85_A=dc*.6,Margin75=dc*100/150/im,Margin85=dc*.6/im,Margin96=dc*79/150/im,TcaseMax_1p3=175-150*im*1.3/dc,Exposure='transient only, DC comparison inapplicable'if v>28.4 else 'steady limit screen'))
emit('SOA_sweep',a);print([x for x in a if x['Vds']==25.2],min((x['Margin85'],x['Vds']) for x in a if x['Vds']<=25.2))
for s in [-1,0,1]:
 print(s,((.4+.008*s)*200/1580*((1+tol*s)/(1-tol*s))/(1-s*.003)+s*.00055)/(.0023*(1-s*.0175)))
print([(x['IC'],x['Min_A'],x['Max_A'],x['UVmax'],x['OVmin'],x['OVclamp'])for x in rd('calculations/eFuse')[:6]])

