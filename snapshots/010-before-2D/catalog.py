import csv,collections,urllib.parse as url,re,json
from pathlib import Path
def read(p):
 with open(p,encoding='utf-8-sig') as file:return list(csv.DictReader(file))
def write(p,rows):
 with open(p,'w',encoding='utf-8-sig',newline='') as file:
  w=csv.DictWriter(file,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
sources=json.loads(Path('links.json').read_text(encoding='utf-8-sig'))
original=read('../snapshots/008-before-2C/sourcing/BOM.csv')
india={r['MPN']:r['IndiaURL'] for r in original if r.get('IndiaURL')}
bom=read('sourcing/BOM.csv')
connect=read('../snapshots/008-before-2C/sourcing/Connectors.csv')
for r in connect:
 if r['Signal']=='BAT':r['Signal']='BAT_IN'
 if r['Ref']=='J1':r['Function']='BAT_IN'
 r['Status']='XML checked. Verify mating side and fit before layout.'
write('sourcing/Connectors.csv',connect)
byconn={r['Ref']:r for r in connect}
groups=collections.defaultdict(list)
for r in bom:
 p=r['MPN'];ref=r['Ref'];q=r['Footprint']
 if ref.startswith('TP'):r['Value']={'BUS':'VBUS_PROT','REV':'BAT_REV','J_REG':'JET_19V','M_REG':'MOT_18V','S_REG':'MCU_9V','N_REG':'LED_5V','L_REG':'LOGIC_5V','BAT':'BAT_IN'}.get(r['Value'],r['Value'])
 r['Mount']='PCB feature' if ref.startswith(('NT','TP')) else 'Harness' if ref=='Harness' else 'Clip-in' if ref=='F1' else 'Through-hole' if ref=='F1 holder' or ref.startswith('J') or '_THT:' in q else 'SMD'
 r['Verification']='Numbering checked, final land review open' if ref not in ['F1 holder','Harness'] else 'Mechanical review open'
 r['OrderCode']={'LM5175PWP':'LM5175PWPR','BSC028N06NS':'BSC028N06NSATMA1'}.get(p,p)
 r['IndiaURL']=india.get(p,'')
 link=sources.get(p,'')
 if 'mouser.in/' in link:r['IndiaURL']=link
 r['Listing']=link
 r['Sourcing']='On board' if r['Mount']=='PCB feature' else 'Listing only, check stock and MOQ' if link else 'No exact listing confirmed'
 r['MouserSearch']='https://www.mouser.in/c/?q='+url.quote(r['OrderCode'],safe='') if r['Mount']!='PCB feature' else ''
 r['DigiKeySearch']='https://www.digikey.in/en/products/result?keywords='+url.quote(r['OrderCode'],safe='') if r['Mount']!='PCB feature' else ''
 c=byconn.get(ref,{})
 for field in ['Mate','Pitch_mm','Rating_A','Contact']:r[field]=c.get(field,'')
 if r['Mount']!='PCB feature':groups[p].append(r)
write('sourcing/BOM.csv',bom)
def order(k):
 r=groups[k][0]
 return ('UQDLKRCJFH'.find(r['Ref'][0]),k)
out=[]
for p in sorted(groups,key=order):
 a=groups[p]
 row=dict(a[0])
 row['Qty']=sum(int(s['Qty']) for s in a)
 row['Ref']=', '.join(r['Ref'] for r in a)
 row['Sheet']=', '.join(dict.fromkeys(s['Sheet'].split('_')[0] for s in a))
 row['Value']=p if row['Ref'].startswith('J') else row['Value']
 out.append(row)
write('sourcing/Purchase.csv',out)
print(len(out),len([r for r in out if r['Listing']]),[r['MPN'] for r in out if not r['Listing']])
print(collections.Counter(r['Mount'] for r in bom),len([r for r in out if r['IndiaURL']]))

