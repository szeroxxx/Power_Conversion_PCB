from pathlib import Path
import csv,urllib.parse as u,re
old=Path('../snapshots/013-20261221-231717-before-2E/sourcing')
def read(path):return list(csv.DictReader(open(path,encoding='utf-8-sig')))
def write(n,a):
 with open('sourcing/'+n+'.csv','w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(a[0]));w.writeheader();w.writerows(a)
a=read(old/'BOM.csv')
M={r['MPN']:r for r in a}
mm={'J1':('XT90-F','11.00','Integral','45 at up to 85 K rise'),'J3':('39012020','4.20 family / 5.50 rows','39000038','9 header max, qualify harness at 3'),'J4':('PHR-2','2.00','SPH-002T-P0.5S','2 with AWG24'),'J5':('430250200','3.00','430300007','8.5 header max, qualify harness at 4')}
for j in [6,7,11,12]:mm['J'+str(j)]=('XT30 female','5.00','Integral','3 required, verify exact pair')
info={'F1':('MAXI 25 A 32 VDC','Confirm breaking capacity against pack, derate at 20 A, verify time-current and terminal heat'),'F1 holder':('40 A MAXI TH','Plating, corner fit, removal space and contact temperature'),'R1':('2.30 mOhm 1% 5 W at 70 C terminal','Validate Kelvin pads and hot effective resistance'),'R6':('23.2 kOhm 0.1% 0603','90.52 W nominal at VDS 25.2 V. Q2 fails'),'Q2':('60 V switch, SOA insufficient','DO NOT FIT. 3.59 A at 25.2 V for 15.53 ms exceeds 10 ms curve')}
b=[]
for r in read('raw.csv'):
 ref=r['Ref'];m=r['MPN'];x=dict.fromkeys(a[0],'')
 if m in M:x.update(M[m])
 else:
  x.update(OrderCode=m,Mount='Harness' if ref=='Harness' else 'SMD' if ref in ['R1','R6'] else 'Through-hole',MouserSearch='https://www.mouser.in/c/?q='+u.quote(m),DigiKeySearch='https://www.digikey.in/en/products/result?keywords='+u.quote(m),DataBasis='Manufacturer drawing or series specification, see link',CheckedRating='Harness candidate',StillRequired='Verify mating family, exact terminal, gauge, key, retention, derating and availability')
  x['IndiaURL']=x['MouserSearch']
  if ref=='F1':x['IndiaURL']=x['Listing']='https://www.mouser.in/en/ProductDetail/Littelfuse/0299025.ZXNV?qs=rkYlxpo0zrE2w85Lw%2Fgu1g%3D%3D'
 x.update(r)
 if ref in mm:
  x['Mate'],x['Pitch_mm'],x['Contact'],x['Rating_A']=mm[ref]
  x['CheckedRating']='Vertical TH / '+x['Rating_A']+' (A), see schedule'
  x['StillRequired']='Verify keyed polarity, drill, envelope, wire, temperature and supply'
 if ref in info:x['CheckedRating'],x['StillRequired']=info[ref]
 if ref=='Q2':x.update(DataBasis='Infineon diagram 3, TI LM5069 eq 9',Qty='0',Value='BSC016N06NS / DNP')
 if ref=='F1':x['Mount']='In 3581'
 if ref=='F1 holder':x['Sheet']='01_Input_Protection'
 if ref=='Harness':x['Mount']='Harness'
 x.update(Release='FAIL' if ref=='Q2' else 'HOLD',DNP='YES' if ref=='Q2' else 'NO',Verification='SOA FAIL' if ref=='Q2' else '2E review only',Sourcing='No purchase' if x['Mount']=='PCB feature' else 'Verify India stock, lifecycle and MOQ' if x['Listing'] else 'Lookup only. No availability claim')
 b.append(x)
write('BOM',b)
I={r['Ref']:r for r in b};p={}
for x in b:
 if x['Mount']=='PCB feature':continue
 k=x['OrderCode'],x['DNP']
 y=p.setdefault(k,dict(x,Qty=0,Ref=[],Sheet=[]))
 y['Qty']+=int(x['Qty']);y['Ref'].append(x['Ref']);y['Sheet'].append(x['Sheet'][:2] if x['Mount']!='Harness' else 'External')
for x in p.values():
 x['Ref']=', '.join(x['Ref']);x['Sheet']=', '.join(sorted(set(x['Sheet'])))
print('order rows',len(p))
write('Purchase',list(p.values()))
write('DatasheetAudit',[{k:x[k] for k in 'OrderCode Ref Qty Value DataBasis CheckedRating StillRequired Datasheet Release'.split()} for x in p.values()])
c=[]
for x in read(old/'Connectors.csv'):
 ref=x['Ref'];r=I[ref]
 if ref=='J3' and x['Pin']=='3':continue
 if ref in mm:
  for k in ['MPN','Mate','Pitch_mm','Contact','Rating_A']:x[k]=r[k]
  x['Status']='HOLD for keyed continuity and assembly fit. '+('Cable to 5.5 x 2.5 centre positive, verify carrier' if ref=='J3' else 'Physical polarity unconfirmed')
  if ref=='J1':x['A']='20'
  if ref=='J3' and x['Pin']=='1':x['Role']='Positive to centre'
 c.append(x)
write('Connectors',c)

