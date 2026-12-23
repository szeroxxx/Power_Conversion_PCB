from pathlib import Path
import csv,json,xml.etree.ElementTree as E,collections,re,urllib.parse
def rd(f):return list(csv.DictReader(open(f+'.csv',encoding='utf-8-sig')))
def out(f,a):
 with open(f+'.csv','w',encoding='utf-8-sig',newline='') as q:
  w=csv.DictWriter(q,fieldnames=list(dict.fromkeys(k for i in a for k in i)));w.writeheader();w.writerows(a)
t=E.parse('reports/Nets.xml')
N={(a.get('ref'),a.get('pin')):n.get('name') for n in t.findall('.//net') for a in n.findall('node')}
C={c.get('ref'):c for c in t.findall('.//comp')}
pos,boxes,pads=json.load(open('places.json'))
raw=rd('raw');old={a['MPN']:a for a in rd('../sourcing/BOM')}
pc={r['Ref']:r for r in rd('../sourcing/Connectors')}
pr=json.load(open('prices.json',encoding='utf-8-sig'))
cs=[]
for r in rd('pins')+[z for z in rd('../sourcing/Connectors') if int(z['Ref'][1:])>15]:
 k,p=r['Ref'],r['Pin'];i=int(k[1:]);v=N[k,p];s=pc[k]
 pitch,contact,rate=(s[x] for x in ('Pitch_mm','Contact','Rating_A'))
 if i==1:pitch,contact,rate='5.70','768230322','12/contact design, three per polarity AWG12'
 if i in [6,7,11,12]:pitch,contact,rate='3.96','SVH-41T-P1.1','10 with AWG16'
 if i>15:r['A']='6.70 pulse'
 if k=='J2' and p=='1':r['V']='0 to 1.775 nominal full scale'
 x,y,z=pos[k]
 pad=next(a for a in pads if (a[0],a[1])==(k,p))
 role='Return' if v in ('MGND','GND') else 'Switched drain' if i>15 and p=='2' else 'ADC out' if v=='BAT_ADC' else 'Switched reference in' if v=='REF3V3' else 'Positive'
 r.update(Signal=v,Pitch_mm=pitch,Contact=contact,Rating_A=rate,Role=role,Status='Numbered from component side. HSC2003R3J only, floating.' if i>15 else 'Component side. Mirror for mating face.',Edge='North' if y<20 else 'West' if x<10 else 'South',X_mm=round((pad[3]+pad[5])/2,3),Y_mm=round((pad[4]+pad[6])/2,3),Orientation_deg=z)
 cs.append(r)
out('sourcing/Connectors',cs)
conn={r['Ref']:r for r in cs}
for k,q,v,maker,ds in [('1700010106',1,'J1 mate','Molex',''),('768230322',6,'J1 contacts','Molex',''),('VHR-3N',4,'Motor mate','JST',conn['J6']['MPN']),('573300D00010G',1,'Q2 solder-on sink','Boyd','https://www.digikey.com/en/products/result?keywords=573300D00010G')]:
 raw.append(dict(Ref='Harness' if k!='573300D00010G' else 'HS1',Qty=q,Value=v,Manufacturer=maker,MPN=k,Footprint='Off board' if q!=1 or maker=='Molex' else 'Q2 integrated feet',Datasheet=('https://www.molex.com/en-us/products/part-detail/'+k if maker=='Molex' else 'https://www.jst-mfg.com/product/pdf/eng/eVH.pdf' if maker=='JST' else ds),Sheet='Harness' if maker!='Boyd' else '01'))
B=[];group={}
for r in raw:
 k=r['Ref'];pn=r['MPN'];a=old.get(pn,{});on=k in C;feature=pn in ['Net tie','Copper test pad'];code={'BSC016N06NS':'BSC016N06NSATMA1','BSC028N06NS':'BSC028N06NSATMA1','LM5175PWP':'LM5175PWPR'}.get(pn,pn)
 if pn=='SVH-41T-P1.1':r['Qty']=20;r['Value']='Brake and motor contacts'
 if k in conn:
  for key in ['Mate','Pitch_mm','Contact','Rating_A']:r[key]=conn[k][key]
 if k in ['J6','J7','J11','J12'] or pn in ['B2P-VH','SVH-41T-P1.1','VHR-2N']:r['Datasheet']='https://www.jst-mfg.com/product/pdf/eng/eVH.pdf'
 if k=='HS1':r['Datasheet']=pr[code]['url']
 if pn=='HSC2003R3J':r['Datasheet']='https://www.te.com/en/product-1-1630019-9.html'
 if k in ['J1','R6','C3','R45','U2','R63','F1','R1','Q2']:r['CheckedRating']={'J1':'20A aggregate','R6':'13.7k 0.1%','C3':'1uF 50V X7R','R45':'47k 0.1%','U2':'9-80V latch','R63':'698 ohm 0.1%','F1':'32V 25A 1kA interrupt','R1':'2.30m 5W','Q2':'100V 2.4m at 10V'}[k]
 elif pn in ['GRM188R71C105KA12D','GRM32ER71E226KE15L']:r['CheckedRating']='1u 16V X7R' if pn.startswith('GRM188') else '22u 25V X7R'
 else:r['CheckedRating']=r.get('Rating_A') or a.get('CheckedRating') or r['Value']
 mount='PCB feature' if feature else 'Harness' if not on else 'Through-hole' if k.startswith(('J','F')) or 'Radial' in r['Footprint'] else 'SMD'
 if k=='HS1':mount='Soldered'
 if k=='F1 holder':mount='Through-hole'
 s=pr.get(code,{});esc=urllib.parse.quote(code,safe='')
 u='https://www.mouser.in/c/?q='+esc;d='https://www.digikey.in/en/products/result?keywords='+esc
 url=s.get('url') or a.get('Listing') or d
 r.update(Verification='Rev 2G engineering sample',Mount=mount,OrderCode=code,IndiaURL=(url if '.in/' in url else d) if not feature else '',Listing=url if not feature else '',MouserSearch=u if not feature else '',DigiKeySearch=d if not feature else '',DistributorSKU=s.get('sku') or {'PHR-2':'455-1165-ND','B2P-VH':'455-1639-ND'}.get(code,''),IndexedQty=s.get('qty',''),IndexedPrice1=s.get('price',''),IndexAge=s.get('age',''),Sourcing='Search snapshot only. Recheck quantity, price, region and packaging.' if not feature else 'Copper',DNP='NO',Release='Engineering only')
 B.append(r)
 if feature:continue
 if code not in group:group[code]=dict(r,Qty=0,Ref='',Sheet='')
 g=group[code];g['Qty']+=int(r['Qty']);g['Ref']+=(', ' if g['Ref'] else '')+k
 sh=r['Sheet'].split('_')[0]
 if sh not in g['Sheet'].split(','):g['Sheet']+=(',' if g['Sheet'] else '')+sh
assert len(C)==len(set(r['Ref'] for r in B if r['Ref'] in C))==498
out('sourcing/BOM',B);out('sourcing/Purchase',list(group.values()))
out('sourcing/DatasheetAudit',[{k:v for k,v in r.items() if k in ('Ref','Manufacturer','OrderCode','Datasheet','Value','Footprint','CheckedRating','Verification','Release')} for r in group.values()])
print(len(group),len(B),len(cs),sum(1 for i in group.values() if i['DistributorSKU'] and i['IndexedPrice1'] and i['IndexedQty']),[k for k,v in group.items() if not v['DistributorSKU']])
