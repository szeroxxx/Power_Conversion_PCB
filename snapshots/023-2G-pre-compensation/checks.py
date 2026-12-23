from pathlib import Path
import re,xml.etree.ElementTree as E,csv,collections,hashlib
o=Path('reports');snapshot=Path('../snapshots/015-20261221-233203-before-2F')
def rd(name):return list(csv.DictReader(open('sourcing/'+name+'.csv',encoding='utf-8-sig')))
def write(name,rows):
 with (o/name).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
t=E.parse(o/'Nets.xml')
def nets(t):
 return {(a.get('ref'),a.get('pin')):n.get('name') for n in t.findall('.//net') for a in n.findall('node')}
N=nets(t);O=nets(E.parse(snapshot/'reports/Nets.xml'))
prev={k:v for k,v in O.items() if k[0]!='Q2'}
prev.update({('Q2',str(i)):O['Q2',str(p)] for i,p in enumerate([4,5,1],1)})
print('changed unexpectedly',list(N.items()-prev.items())[:6]);assert N==prev
print(len(N),len(set(N.values())))
C=t.findall('.//comp');refs=[c.get('ref') for c in C]
assert len(set(refs))==len(refs)
B={r['Ref']:r for r in rd('BOM') if re.fullmatch('[A-Z]+[0-9]+',r['Ref'])}
assert set(B)==set(refs)
A={r['OrderCode']:r for r in rd('DatasheetAudit')}
root=Path('C:/Program Files/KiCad/10.0/share/kicad')
L=[]
sheets=[]
for sh in t.findall('.//design/sheet'):
 name=sh.findtext('title_block/source');raw=Path(name).read_text(encoding='utf8');assert raw.startswith('(kicad_sch')
 sheet=sh.get('name')
 sheets.append(dict(File=name,Rev=sh.findtext('title_block/rev'),Components=sum(c.find('sheetpath').get('names')==sheet for c in C),SHA256=hashlib.sha256(raw.encode()).hexdigest()))
write('Sheets.csv',sheets)
for c in C:
 r=c.get('ref');b=B[r];fp=c.findtext('footprint');part=c.findtext('./fields/field[@name="MPN"]')
 assert len(c.findall('footprint'))==1 and fp==b['Footprint'] and part==b['MPN'],r
 lib,key=fp.split(':');base=Path('.') if lib=='Review' else root/'footprints'
 file=base/(lib+'.pretty')/(key+'.kicad_mod')
 s=file.read_text(encoding='utf8')
 pads=set(re.findall(r'\(pad\s+"([^"]+)"',s))
 pn={n for ref,n in N if ref==r}
 models=re.findall(r'\(model\s+"([^"]+)"',s)
 found=[m for m in models if Path(re.sub(r'\$\{KICAD\d+_3DMODEL_DIR\}',(root/'3dmodels').as_posix(),m)).is_file()]
 gate='Pending application and land review'
 if r.startswith('J'):gate='HOLD - verify physical mating face, retention and loaded cable'
 if r in ['F1','R1']:gate='HOLD - verify custom land on coupon'
 if r=='Q2':gate='HOLD - hot SOA, retry heat and tab cooling'
 L.append(dict(Ref=r,Sheet=c.find('sheetpath').get('names'),MPN=part,Value=c.findtext('value'),Footprint=fp,NumberSet='MATCH' if pn==pads else 'FAIL',Pins=' | '.join(k+'='+N[r,k] for k in sorted(pn,key=int)),Model='Local file' if found else 'Unresolved' if models else 'No model specified',Courtyard='present' if 'CrtYd' in s else 'missing',Gate=gate,ApplicationReview=A.get(b['OrderCode'],{}).get('StillRequired','Copper feature'),File=str(file)))
write('FootprintVerification.csv',L)
X=rd('Connectors')
for q in X:
 ref=q['Ref'];net=N[ref,q['Pin']];q['ExportedNet']=net
 q['SignalMatch']='MATCH' if net.split('/')[-1]==q['Signal'] or net.startswith('unconnected-') and q['Signal']=='NC' else 'FAIL'
 q['Orientation']='Vertical TH'
 q['HardwarePolarity']='Pending verification'
write('ConnectorChecks.csv',X)
print('NC',sum(n.startswith('unconnected-') for n in N.values()),'singles',sum(k==1 for k in collections.Counter(N.values()).values()),'named',sum(not n.startswith('unconnected-') for n in set(N.values())))
print(len(set(a['Footprint'] for a in L)),collections.Counter(a['Model'] for a in L),collections.Counter(a['Courtyard'] for a in L),collections.Counter(a['NumberSet'] for a in L),collections.Counter(q['SignalMatch'] for q in X))
for typ in ['missing','No model specified','Unresolved']:
 print(typ,collections.Counter(a['MPN'] for a in L if typ in (a['Model'],a['Courtyard'])).most_common(12))
for a in L:
 if a['Ref'] in ['J1','F1','R1','Q1','Q2','U2','C4','NT1','R6','D1','U9']:print(a['Ref'],a['Pins'])

def pin(r,n):return N[r,str(n)].rsplit('/',1)[-1]
def expect(r,*v):
 assert [pin(r,i+1) for i in range(len(v))]==list(v),r
expect('Q1','BAT_FUSED','BAT_FUSED','BAT_FUSED','REV_GATE','BAT_REV')
expect('Q2','HS_GATE','PASS_D','VBUS_PROT')
expect('U1','PUMP','GND','BAT_FUSED','BAT_REV','REV_GATE','BAT_FUSED')
expect('U2','KELVIN_N','KELVIN_P','UV','OV_TRIP','GND','TMR','PWR_SET','HS_GOOD','VBUS_PROT','HS_GATE')
expect('NT1','GND','MGND')
expect('R1','BAT_REV','PASS_D','KELVIN_P','KELVIN_N')
expect('U22','GND','ADC_VALID','REF3V3')
expect('K1','K1_LED','GND','BAT_ADC','ADC_SW')
expect('D1','BAT_REV','GND')
for i,(p,q) in enumerate([('JET','J'),('MOT','M')]):
 for j in [0,1,2,3]:
  sn=p+['_SW1','_CS','_SW2','_CS'][j];dn=['VBUS_PROT',p+'_SW1',p+'_ISNS_P',p+'_SW2'][j]
  expect('Q'+str(3+i*4+j),sn,sn,sn,p+['_GH1','_GL1','_GH2','_GL2'][j],dn)
 for j in [1,2]:expect('D'+str(1+2*i+j),p+'_BS'+str(j),q+'_VCC')
for i,p in enumerate(['JET_RUN','S_EN','L_EN','N_EN','M_HOLD']):expect('D'+str(i+6),'HS_GOOD',p)
for i in range(4):
 p='BR'+str(i+1)+'_';v='MOTOR_'+str(i+1)
 expect('Q'+str(11+i),'MGND','MGND','MGND',p+'G',p+'SW')
 expect('D'+str(11+i*2),p+'12V','MGND')
 expect('D'+str(12+i*2),v,p+'SW')
 expect('U'+str(25+i*2),p+'DRIVE','MGND',p+'REF',p+'SENSE','MGND',p+'12V')
 for j in [154,155]:expect('C'+str(j+3*i),v,'MGND')
for i in [4,5]:expect('C'+str(i),'VBUS_PROT','GND')
for i in [3,4,5,6,7]:assert pin('U'+str(i),29 if i in [3,4] else 31)==('MGND' if i==4 else 'GND')
for i in range(9,22):
 r='U'+str(i);v=pin(r,6)
 assert pin(r,8)==('MGND' if v.startswith('MOTOR') else 'GND')
 assert pin(r,5)==({'JETSON':'JET_19V','STM32':'MCU_9V','NEOPIXEL':'LED_5V'}.get(v,'MOT_18V' if v.startswith('MOTOR') else 'LOGIC_5V'))
assert len(X)==sum(k[0].startswith('J') for k in N)
assert all(x['SignalMatch']=='MATCH' for x in X) and all(l['NumberSet']=='MATCH' for l in L)
assert B['Q2']['DNP']=='NO' and B['Q2']['Qty']=='1'
assert all(s['Rev']=='2F' for s in sheets) and len(sheets)==14
Y=[]
for l in L:
 r=l['Ref'];fp=l['Footprint'];s=Path(l['File']).read_text(encoding='utf-8')
 l['Datasheet']=B[r]['Datasheet']
 l['PolarityReview']='Nonpolar passive' if r.startswith(('R','L','C')) else 'Copper feature'
 if 'CP_' in fp:l['PolarityReview']='1 positive, 2 return. Network checked'
 if r.startswith('J'):l['PolarityReview']='Electrical order checked against schedule. Mating face HOLD'
 if r.startswith('D'):l['PolarityReview']='1 K band, 2 A. Network checked'
 if r.startswith('Q'):
  l['PolarityReview']='1-3 S, 4 G, 5 common D incl. thermal land. Network checked'
  i=int(r[1:])
  if i==2:l['PolarityReview']='1 G, 2 D including tab, 3 S. Network checked against TI'
  usage,stress,proof=('Reverse battery','20 A enhanced, 1.09 W hot channel. 45.4 V clamp screen','Surge load line, reverse interruption, gate differential and hot plug') if i==1 else ('Hot swap','25.2 V, 3.59 A nominal, up to 29.61 ms timer screen','See HotSOA.md. Qualify maximum pre-fault case, controller limits and retries') if i==2 else ('Jetson bridge','25.2 V input, 4.72 A high-line peak','VDS/ID overlap at transitions, dead time, fault pulse and hot repetition') if i<7 else ('Motor bridge','25.2 V input, 14.74 A high-line peak','Switching overlap, transition mode, saturation and regenerative waveforms') if i<11 else ('Brake','4.71 A pulse, 0.060 W channel at 2.72 mOhm fully on','Regen duration, cable overshoot, hot repetitive edges and unpowered events')
  Y.append(dict(Ref=r,MPN=l['MPN'],Use=usage,TerminalNets=l['Pins'],Screen=stress,SOA='HOLD' if i==2 else 'OPEN',Action=proof,Datasheet=l['Datasheet']))
 if r.startswith('U'):l['PolarityReview']='Check pin 1 index and orientation. See exported pin map'
 if r=='K1':l['PolarityReview']='LED 1 anode 2 cathode. Contact 3-4'
 if r=='F1':l['PolarityReview']='Nonpolar MAXI. Two slots per contact'
 l['LandSignoff']='OPEN - independent dimensional and assembly verification required'
 l['FootprintSHA256']=hashlib.sha256(s.encode('utf8')).hexdigest()
write('FootprintVerification.csv',L)
write('MOSFET_SOA.csv',sorted(Y,key=lambda x:int(x['Ref'][1:])))
print('Network and polarity assertions passed',len(Y))


assert next(c for c in C if c.get('ref')=='Q2').findtext('value')=='CSD19536KTT'
assert N['Q2','1']==N['U2','10'] and N['Q2','2']==N['R1','2'] and N['Q2','3']==N['U2','9']
assert all('dnp yes' not in Path(q['File']).read_text() for q in sheets)
