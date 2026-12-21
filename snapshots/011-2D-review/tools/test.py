from pathlib import Path
import csv,re,xml.etree.ElementTree as et, pymupdf as f,collections
def nets(p):
 t=et.parse(p)
 return {(a.get('ref'),int(a.get('pin'))):n.get('name') for n in t.findall('.//net') for a in n.findall('node')}
N=nets('reports/Nets.xml');O=nets('../snapshots/010-before-2D/reports/Nets.xml')
def groups(d):return {frozenset(k for k,v in d.items() if v==s) for s in set(d.values())}
M={k:v for k,v in N.items() if k in O and k[0]!='Q2'}
for a,b in [(1,3),(2,3),(3,3),(4,1),(5,2)]:M['Q2',a]=N['Q2',b]
assert M['R43',2]=='ADC_IN' and M['K1',4]=='ADC_SW'
M['R43',2]='ADC_SW'
assert groups(M)==groups(O),[list(v)[:3] for v in groups(M)-groups(O)]
print(len(O),'original pins,',len(groups(O)),'groups preserved after normalizing Q2 replacement, ADC series switch and removing new pins.')
def check(r,nums):
 for i,s in enumerate(nums.split(),1):
  a=N[r,i].split('/')[-1]
  assert a==s or (s=='NC' and a.startswith('unconnected-')),(r,i,s,a)
check('Q2','HS_GATE PASS_D VBUS_PROT')
check('U22','GND ADC_VALID REF3V3')
check('U23','ADC_VALID ADC_IN ADC_SW GND SPARE_BIAS SPARE_BIAS GND SPARE_BIAS SPARE_BIAS GND SPARE_BIAS SPARE_BIAS GND REF3V3')
for i,s in enumerate(['JET_RUN','S_EN','L_EN','N_EN','M_HOLD'],6):check('D'+str(i),'HS_GOOD '+s)
check('R124','M_HOLD MOT_RUN')
for i in range(4):
 a='MOTOR_'+str(i+1);z='BR'+str(i+1)+'_'
 check('U'+str(24+2*i),z+'REF MGND NC')
 check('U'+str(25+2*i),f'{z}DRIVE MGND {z}REF {z}SENSE MGND {z}12V')
 check('Q'+str(11+i),f'MGND MGND MGND {z}G {z}SW')
 check('D'+str(11+i*2),z+'12V MGND')
 check('D'+str(12+i*2),a+' '+z+'SW')
 for j,pair in enumerate([a+' #12V',a+' #12V','#12V #REF',a+' #SENSE','#SENSE MGND','#SENSE #DRIVE','#DRIVE #G','#G MGND']):
  check('R'+str(127+8*i+j),pair.replace('#',z))
 for j,v in enumerate([a,a,z+'12V']):check('C'+str(154+3*i+j),v+' MGND')
def rows(p):return list(csv.DictReader(open('sourcing/'+p+'.csv',encoding='utf-8-sig')))
for row in rows('Connectors'):
 s=N[row['Ref'],int(row['Pin'])]
 assert s.split('/')[-1]==row['Signal'] or s.startswith('unconnected') and row['Signal']=='NC',(s,row)
xml=et.parse('reports/Nets.xml')
b={r['Ref']:r for r in rows('BOM') if re.fullmatch('[A-Z]+[0-9]+',r['Ref'])}
assert set(b)=={c.get('ref') for c in xml.findall('.//comp')}
d=f.open('reports/Schematic.pdf')
assert len(d)==14
texts=[''.join(p.get_text().split()) for p in d]
for c in xml.findall('.//comp'):
 r=b[c.get('ref')]
 assert r['MPN']==c.findtext('./fields/field[@name="MPN"]') and c.findtext('footprint')==r['Footprint'],r['Ref']
 assert r['Mount']=='PCB feature' or r['MPN'] in texts[int(r['Sheet'][:2])],(r['MPN'],r['Ref'])
assert len(rows('Purchase'))==len(rows('DatasheetAudit'))==91
assert all(v.startswith('unconnected') or n>=2 for v,n in collections.Counter(N.values()).items())
print(len(N),'pins,',len(groups(N)),'groups,',len(b),'symbols,',len(rows('Connectors')),'scheduled pins checked.')
print('MPNs and footprint fields match XML. Fitted symbol MPNs found on all plotted sheets. No unintended singleton nets.')
print('No proof of physical fit or electrical, transient or thermal performance.')

