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
 lm=R(k+4)+R(k+5);e=.15 if I<=1 else .11;ilim=3334/lm;tr=150+i;ilt=tol+.012*R(k+4)/lm
 assert s['9']==P[f'R{k+4}']['1'] and s['2'] in P[f'R{tr}'].values()
 ct=next(r for r in V if r.startswith('C')and s['10']in P[r].values())
 ro=(R(k+2)+R(tr))/R(k+3);ru=R(k)/R(k+1)
 def ov(x):return x*(1+ro)
 z=next(x for x in C if x.startswith('J')and rail in P[x].values())
 a.append(dict(IC=r,Source=s['5'],Out=rail,Port=z,Rated_A=I,EN_R=f'R{k}/R{k+1}',OV_R=f'R{k+2}+R{tr}/R{k+3}',ILM_R=f'R{k+4}+R{k+5}',Ohm=lm,Min_A=ilim*(1-e)/(1+ilt),Nom_A=ilim,Max_A=ilim*(1+e)/(1-ilt),UVmin=1.183*(1+ru/ratio),UVnom=1.2*(1+ru),UVmax=1.223*(1+ru*ratio),OVmin=1.183*(1+ro/ratio),OVnom=ov(1.2),OVmax=1.223*(1+ro*ratio),EN28V_unclamped=28/(1+ru/ratio),ENclamp='/'.join(x for x in C if x.startswith('U')and P[x].get('1')==s['1']and x!=r)or 'none',OV28V_unclamped=28/(1+ro/ratio),OVclamp=next((x for x in C if x.startswith('U')and P[x].get('1')in set(P[f'R{tr}'].values())- {s['2']}),'-'),Tcap=ct,Blank_min_ms=.9*num(ct)*1.286/2.5e-6*1000,Blank_max_ms=1.1*num(ct)*1.741/1.2e-6*1000,Drop45_mV=45*I,Loss45_W=.045*I**2,Latch='L',Status='UNVERIFIED dynamic trip'))
emit('eFuse',a)
for z,(r,vo,io,ind,sat,irms,dcr,f,c,rt,rb) in enumerate([('U3',19,3,6.8,21.8,14,8.9,180,51,R(13)+R(15),R(14)),('U4',18,12,4.7,39,21,3.8,180,101,R(23),R(24)),('U5',9,1,10,17.5,11.5,14.8,350,111,R(30),R(31)),('U6',5,3,10,17.5,11.5,14.8,350,177,R(34),R(35)),('U7',1.006*(1+R(38)/R(39)),4,10,17.5,11.5,14.8,220,221,R(38),R(39))]):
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
  res=(1.6*1.7+2.4*1.7+2.035+3.5+1+1+sum(float(x["Drop_mV"])for x in rd("calculations/PathDrop") if x["Net"]in ("BAT_IN","BAT_FUSED","BAT_REV","PASS_D","VBUS_PROT","GND")and float(x["A"])==20)/20)/1000
  inp=(bat-math.sqrt(bat**2-4*res*rails))/(2*res)
  a.append(dict(Corner=name,Battery=bat,Out_W=sum(po),Efficiencies='/'.join(map(str,e)),Bus_W=rails,Series_mOhm=res*1000,I_A=inp,Margin20_A=20-inp,Bus_V=bat-inp*res,TotalLoss_W=bat*inp-317,BoardEfficiency=317/bat/inp,Model='Assumptions only'))
emit('Power',a);print(a[0],a[3])
def thermal(r,loss,theta,free,limit,note):
 t.append(dict(Ref=r,W=loss,KperW_air=theta,KperW_still=free,Air50=50+theta*loss,AirPlus5=55+theta*loss,HalfwayPlus5=55+loss*(theta+free)/2,StillPlus5=55+free*loss,LimitOrGoal=limit,Air5Margin=limit-55-theta*loss,Model=note))
thermal('Q1',400*.0016*1.7,36,60,125,'RDS screen at 10 V x1.7')
thermal('Q2 case',400*.0024*1.7,14.5,22.5,75,'RDS screen + HS1 10 or 18 +4.5 interface')
thermal('Q2 stressed case',400*.0024*1.7*1.1,14.5,22.5,75,'10 percent additional thermal load')
thermal('F1',400*.0035,32,48,85,'hot fuse 3.5 mOhm provisional 85 C design target')
thermal('R1',400*.002*1.0175,42,70,110,'hot shunt')
for j in range(5):
 i=max((x for x in b if x['L']==f'L{j+1}'),key=lambda x:x['HotCu_W'])
 thermal(i['L'],i['HotCu_W']+[.25,.6,.15,.24,.3][j],28,48,110,'I rms hot winding + assumed core')
 if j<2:
  for k in range(4):
   x=i['RMS'];w=.0028*1.7*x*x+.5*25.2*x*30e-9*220000+.22
   thermal('Q'+str(3+4*j+k),w,34,54,125,'per-device hard switching envelope, not simultaneous')
 else:
  x=i['RMS'];d=[9,5,1.006*(1+R(38)/R(39))][j-2]/25.2
  thermal(f'U{j+3}',x*x*(.15*d+.085*(1-d))+.5*25.2*x*20e-9*(285000 if j==4 else 450000)+.12,31,50,115,'integrated buck')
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

# Check critical pins against the actual exported XML
for group in ['R1.3 R172.1 R176.1 U2.2','R1.4 R173.1 R177.1 U2.1','U53.6 R182.1 R174.1','U53.5 R182.2 C169.1','U54.6 U54.5 R178.1','U54.3 R181.1','R181.2 R19.1 R18.2 U4.1','U53.3 R175.2 R3.1 U2.3','J20.1 R2.2','J20.2 J20.3','J20.4 R175.1','U7.10 R179.1','R45.1 R180.1 J2.1']:
 assert len(set(P[r][i]for r,i in [x.split('.')for x in group.split()]))==1,group
def trip(u,s,h):
 k=174 if u==53 else 178
 return ((.400+s*(.005+(R(182)+R(174))*1.004*50e-9*(u==53)))*R(k-2)/R(k)*(1+tol*s)/(1-tol*s)/(1-s*.003)+s*.00035)/(R(1)*(1+h*.0175))
p=[]
for h in [-1,0,1]:
 for s in [-1,0,1]:
  shed,pack=[trip(u,s,h)for u in [54,53]]
  p.append(dict(ShuntFraction=h*.0175,ElectronicsCorner=s,Shed_A=shed,Pack_A=pack,GapAtSharedR1_A=trip(53,-1,h)-trip(54,1,h),U2_low_A=.0485/(R(1)*(1+h*.0175)),U2_hi_A=.0615/(R(1)*(1+h*.0175))))
emit('Priority',p)
print(p[0],p[4],p[-1])
# Delay at 25.2 V. Include independent 50 mV return offset, compare to conservative falling target
g=1/R(18)+1/R(19); v0=(25.2/R(18)+8.5e-6)/g
v1=(v0*g+(.22+.05)/R(181))/(g+1/R(181))
ts=1.1*num('C151')/(g+1/R(181))*math.log((v0-v1)/(1.11-v1))
tmin=.5*num('C169')*(R(174)+R(182))*(1-tol)
tr=trip(53,-1,1)
emit('Step',[dict(From_A=pre,To_A=to,ENinitial_V=v0,ENlow_V=v1,ENdelay_us=ts*1e6,PackRCmin_us=tmin*1e6*math.log((to-pre)/(to-tr)),Reserve_us=1e6*(tmin*math.log((to-pre)/(to-tr))-ts),Limit='RC only. No propagation, inductor tail or cycle limit')for pre in [0,20]for to in [24,25,30,40,60,100]])
print(rd('calculations/Step')[5])
# Interface check: rectangular clearance on rear, no projecting leads. Keep all contacts on insulator.
M=rd('reports/ModelBounds');vias=json.load(open('auditboard.json'))[1];a=[];tt=[]
for n,x,y,w,h,keys,rspread in [('F1',49.9,8,16,10,['F1'],11),('Q2',98,19,18,18,['Q2 stressed case'],7),('Q7+8',172,85,14,18,['Q7','Q8'],10),('Q9+10',197,85,14,18,['Q9','Q10'],10),('U7',76,125,8,8,['U7'],10),('U11',23,126,7,4,['U11'],12)]:
 gap=min((math.hypot(max(0,x-w/2-float(r['Xmax']),float(r['Xmin'])-x-w/2),max(0,y-h/2-float(r['Ymax']),float(r['Ymin'])-y-h/2)),r['Ref']) for r in M if float(r['Zmin'])<0)
 assert gap[0]>.45,(n,gap)
 vv=Counter(i.split('/')[-1]for i,u,v in vias if abs(x-u)<w/2 and abs(y-v)<h/2)
 nv=sum(vv.values());rbar=.001636/(380*math.pi*.0003*20e-6*nv);rpad=.0008/(4*w*h*1e-6)
 rp=rbar+rpad+rspread
 a.append(dict(Zone=n,X=x,Y=y,Width=w,Height=h,Nearest=gap[1],Gap_mm=gap[0],Barrels=nv,Nets=str(dict(vv)),Barrel_KW=rbar,Pad_KW=rpad,AssumedSpread_KW=rspread,PlatePath_KW=rp))
 for key in keys:
  q=next(q for q in t if q['Ref']==key);r=q['KperW_air'];W=q['W'];lim=q['LimitOrGoal']
  # Conservative simultaneous full losses at both FETs per pair. Shared plate area.
  for ta,tp in [(55,60),(55,65)]:
   z=rp*len(keys);tj=(W+ta/r+tp/z)/(1/r+1/z)
   tt.append(dict(Part=key,Load_W=W,Air_C=ta,Plate_C=tp,AirOnly_C=ta+W*r,Plate_KW=z,Estimated_C=tj,Goal_C=lim,Margin_C=lim-tj,MaxPlateKperW=(lim-tp)/(W-(lim-ta)/r)if W>(lim-ta)/r else 'air passes',Qualification='conditional on measured heat path'))
emit('CoolingFootprints',a);emit('Cooled',tt);print([(v['Part'],v['Estimated_C'],v['MaxPlateKperW'])for v in tt[::2]])
# LS and HS conduction combined per bridge, no duplicated gate losses. Budget uses maximum RMS screen for all input corners.
losses=[]
for i,(vo,io) in enumerate([(19,3),(18,12),(9,1),(5,3),(5,4)]):
 rows=[x for x in b if x['IC']=='U'+str(i+3)];il=max(x['RMS']for x in rows)
 mag=max(x['HotCu_W']for x in rows)+[.25,.6,.15,.24,.3][i]
 if i<2:
  silicon=2*.0028*1.7*il**2 + 2*.5*25.2*il*30e-9*220000 + 4*50e-9*8*220000+.45
  shunt=1.025*(il**2*R(16+9*i)+io**2*(R(17)if not i else 1/(1/R(26)+1/R(27))))
 else:silicon=next(q['W']for q in t if q['Ref']==rows[0]['IC']);shunt=0
 losses.append(dict(Rail=rows[0]['IC'],Output_W=vo*io,Mag_W=mag,Silicon_W=silicon,Shunt_W=shunt,Branch_W=loss[i],StageLoss_W=mag+silicon+shunt+loss[i]))
emit('LossBuild',losses)
budget=sum(x['StageLoss_W']for x in losses)+317+.85
print('bus',budget,'i',(18-math.sqrt(324-4*res*budget))/(2*res))

import itertools
# Resistive transfer with closed ideal isolation channels, worst +/-0.35% corners, independent resistor faults.
adc=[]
for vin in [18,22.2,25.2,45.4]:
 for fault in ['none','R40 short','R41 short','R42 open','R43 short','R45 open','R180 open','U8 open']:
  vs=[];isink=[];un=[];rp=[]
  for sg in itertools.product([-1,1],repeat=6):
   r={i:R(i)*(1+x*tol)for i,x in zip([40,41,42,43,45,180],sg)}
   if fault!='none' and fault!='U8 open':r[int(fault.split()[0][1:])]=1e15 if 'open'in fault else 0
   a=r[40]+r[41];b=r[42];z=1/(1/r[45]+1/r[180]);e=r[43]+z
   u=vin/(1+a/b+a/e);sh=(vin-2.55)/a-2.55/b-2.55/e
   un.append(u*z/e);isink.append(sh*1e6)
   vs.append((min(2.55,u)if fault!='U8 open'and sh>=100e-6 else u)*z/e)
   rp.append((vin-min(u,2.55))**2/a**2*max(r[40],r[41])*1000)
  adc.append(dict(BAT_REV=vin,Fault=fault,PassiveMax_V=max(un),ScreenMax_V=max(vs),MinAvailable_uA=min(isink),Upper_mW=max(rp),Bound='Assumed 2.55 V clamp above 100 uA. Open REF or dynamic response not covered.'))
emit('ADC',adc)
# Maximum load including external switch/mesh drops. Sensitivity, not guaranteed regulation.
a=[]
for q in rd('calculations/eFuse'):
 k={'JET_19V':'U3','MOT_18V':'U4','MCU_9V':'U5','LOGIC_5V':'U6','LED_5V':'U7'}[q['Source']]
 z=next(x for x in rd('calculations/Stability')if x['IC']==k);i=float(q['Rated_A'])
 y=[float(u['Drop_mV'])for u in rd('calculations/PathDrop')if u['Net'] in (q['Source'],q['Out'])]
 g=4.683 if k=='U4'else 12.719
 dv=(sum(y)+g+45*i)/1000;nom={'U3':19,'U4':18,'U5':9,'U6':5,'U7':5}[k]
 a.append(dict(Port=q['Port'],Net=q['Out'],Current_A=i,ILIMmin_A=q['Min_A'],SenseMinimum_V=float(z['VoLo']),Drop_V=dv,LoadedLow_V=float(z['VoLo'])-dv,IdleHigh_V=float(z['VoHi']),GoalLow_V=nom*.95,GoalHigh_V=nom*1.05,LowMargin_V=float(z['VoLo'])-dv-nom*.95,PathsInMesh=len(y),Basis='Weighted returns. No lead/contact or dynamic allowance.'))
emit('Ports',a)
print('negative',[(q['Port'],q['LowMargin_V'])for q in a if q['LowMargin_V']<0])
print('adc',[(q['Fault'],q['ScreenMax_V'])for q in adc if q['BAT_REV']==25.2])

