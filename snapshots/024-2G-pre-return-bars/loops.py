import numpy as np,csv
F=np.geomspace(10,1e6,50000);s=2j*np.pi*F
rows=[]
for key,vo,I,L,C,Rs,R in [('Jetson',19,3,6.8,51,.01,1300),('Motors',18,12,4.7,101,.003,560),('STM32',9,1,15,110,0,0),('Logic',5,3,10,176,0,0),('LED',5,4,6.8,220,0,0)]:
 for v in [18,22.2,25.2]:
  for lf in [.1,1]:
   for ce in ([1,.6,.4,9.5] if key=="Motors" else [1,.6,.4]):
    fs=200000 if R else 400000;C0=C*1e-6*ce;g=lf*I/vo
    mode='boost' if v<vo else 'transition' if v==vo else 'buck'
    if R:
     z=1/(1/(R+1/s/1e-6)+s*1e-9)
     m=min(1,v/vo) if mode!='transition' else .9
     H=.00127*z*(.8/vo)/(5*Rs)*m/(g+s*C0)
     if v<=vo:H*=1-s*(L*1e-6)*g/m**2
    else:
     H=(2*np.pi*15.46/vo)*(1+2*np.pi*2500/s)/(g+s*C0)
    H*=np.exp(-s/(2*fs))/(1+s/(np.pi*fs))
    db=20*np.log10(abs(H));ph=np.unwrap(np.angle(H))*180/np.pi
    j=np.where(db<0)[0][0];k=np.where(ph<-180)[0][0]
    rows.append(dict(Rail=key,Vin=v,LoadFraction=lf,EffectiveC=ce,Mode=mode,Fc_kHz=round(F[j]/1000,2),PM_deg=round(180+ph[j],2),GM_dB=round(-db[k],2),Crossover180_kHz=round(F[k]/1000,2)))
 for ce in sorted(set(x['EffectiveC'] for x in rows if x['Rail']==key)):
  d=[x for x in rows if x['Rail']==key and x['EffectiveC']==ce]
  print(key,ce,min(i['Fc_kHz'] for i in d),max(i['Fc_kHz'] for i in d),min(i['PM_deg'] for i in d),min(i['GM_dB'] for i in d))
with open('calculations/Stability.csv','w',newline='') as o:w=csv.DictWriter(o,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
