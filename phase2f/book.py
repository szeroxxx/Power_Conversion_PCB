from pathlib import Path
import csv,shutil
src=Path('../snapshots/015-20261221-233203-before-2F/sourcing')
def rd(p):return list(csv.DictReader(open(p,encoding='utf-8-sig')))
def write(n,a):
 with open('sourcing/'+n+'.csv','w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(a[0]));w.writeheader();w.writerows(a)
raw=Path('raw.csv')
if not raw.exists():shutil.copy2('sourcing/BOM.csv',raw)
b={r['Ref']:r for r in rd(raw)}
new=b['Q2']
q=next(r for r in rd('../snapshots/013-20261221-231717-before-2E/sourcing/BOM.csv') if r['Ref']=='Q2')
q.update(new)
q['IndiaURL']='https://www.mouser.in/en/ProductDetail/Texas-Instruments/CSD19536KTT?qs=MiqG6Kq1qKP2NIsb3jZrDg%3D%3D'
q['Listing']='https://www.digikey.in/en/products/detail/texas-instruments/CSD19536KTT/5215835'
q.update(DNP='NO',DataBasis='TI SLPS540C sections 4.1 and 4.2, fig. 4-10, KTT0002A. LM5069 eq 9 and 19',CheckedRating='100 V, +/-20 V GS, 2.4 mOhm max at VGS 10 V and 25 C, 175 C max, RthJC 0.4 K/W max',StillRequired='Hot SOA, case cooling, startup, retry, interruption and assembly process. See calculations/HotSOA.md',Verification='2F pin map and land checked. Hot SOA conditional',Sourcing='Distributor listing. Check quantities, date code and availability',Release='HOLD',Manufacturer='Texas Instruments')
for n in ['BOM','Purchase','DatasheetAudit']:
 a=rd(src/(n+'.csv'))
 for r in a:
  if r['Ref']=='Q2':
   sheet=r.get('Sheet')
   r.update({k:q[k] for k in r})
   if sheet:r['Sheet']=sheet
  elif 'Verification' in r:r['Verification']='2F review only'
  if r['MPN' if n!='DatasheetAudit' else 'OrderCode']=='RT0603BRD0723K2L':r['StillRequired']='90.52 W programmed at 25.2 V. Verify controller tolerance under actual bias and Q2 hot SOA.'
  if n=='BOM' and r['Ref'] in b and r['Ref']!='Harness':
   assert all(r[k]==b[r['Ref']][k] for k in ['Qty','MPN','Footprint','Value']),r['Ref']
  assert r['Release']=='HOLD'
 write(n,a)
shutil.copy2(src/'Connectors.csv','sourcing/Connectors.csv')

