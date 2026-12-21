from pathlib import Path
import csv
links={"LM74700QDBVTQ1":"https://www.mouser.in/en/ProductDetail/Texas-Instruments/LM74700QDBVTQ1?qs=j%252B1pi9TdxUYH9gWxbZdnXw%3D%3D","SMCJ28A":"https://www.mouser.in/en/ProductDetail/Eaton-Electronics/SMCJ28A?qs=efUn273yAhc1lyHffXuIVw%3D%3D","BSC016N06NS":"https://www.mouser.in/en/ProductDetail/Infineon-Technologies/BSC016N06NS?qs=EUA%2Fg8wssK2vQ3XDzweisA%3D%3D","XAL1010-103MED":"https://www.mouser.in/en/ProductDetail/Coilcraft/XAL1010-103MED?qs=zCSbvcPd3pZbLXLmozd3Bg%3D%3D","XAL1010-682MED":"https://www.mouser.in/en/ProductDetail/Coilcraft/XAL1010-682MED?qs=sGAEpiMZZMv126LJFLh8y87RAMOD9eCRsBcHM5OJ8qU%3D","B160-13-F":"https://www.mouser.in/en/ProductDetail/Diodes-Incorporated/B160-13-F?qs=SQxTiZ%252BdFLDKHRPMwjkKCg%3D%3D","XAL1510-472MED":"https://www.mouser.in/en/ProductDetail/Coilcraft/XAL1510-472MED?qs=41NYZ3YTmyqPR2IOzbdxdQ%3D%3D","XAL1010-153MED":"https://www.mouser.in/en/ProductDetail/Coilcraft/XAL1010-153MED?qs=zCSbvcPd3pbD%252B8AmCA547A%3D%3D","178.6165.0001":"https://www.mouser.in/en/ProductDetail/Littelfuse/178.6165.0001?qs=CSLd874fYV1KI1oBGU5EQg%3D%3D","TPS259470ARPWR":"https://www.mouser.in/en/ProductDetail/Texas-Instruments/TPS259470ARPWR?qs=sGAEpiMZZMv0DJfhVcWlK2REO%252BJ0kxIkJv38tW%252B4MTFbv%2FpSl4zvIw%3D%3D","GRM32EC72A106KE05L":"https://www.mouser.in/en/ProductDetail/Murata-Electronics/GRM32EC72A106KE05L?qs=5aG0NVq1C4yOgpL0%2FICNsw%3D%3D","LM5069MM-2/NOPB":"https://www.mouser.in/en/ProductDetail/Texas-Instruments/LM5069MM-2-NOPB?qs=QbsRYf82W3EdgSJlau%252Bfzw%3D%3D","EEU-FR1H471":"https://www.mouser.in/en/ProductDetail/Panasonic-Industry/EEU-FR1H471?qs=sGAEpiMZZMvwFf0viD3Y3Xe9KBDOhtHVEeQ5mf4ny8c%3D","LM76005RNPR":"https://www.mouser.in/en/ProductDetail/Texas-Instruments/LM76005RNPR?qs=sGAEpiMZZMt1hubY80%2Fs8K8nBFR9vNoYjj%252BehLmVLGZflla9JRK7ag%3D%3D"}
def process(file,fn):
 p=Path('sourcing/'+file+'.csv')
 data=list(csv.DictReader(p.open(encoding='utf8')))
 for row in data:fn(row)
 with p.open('w',newline='',encoding='utf-8-sig') as f:
  w=csv.DictWriter(f,fieldnames=data[0].keys());w.writeheader();w.writerows(data)
def bom(r):
 p=r['MPN'];r['IndiaURL']=links.get(p,'')
 if r['IndiaURL']:r['Sourcing']='Mouser India listing, check stock'
 r['Package']=r['Footprint'].split(':')[-1]
 r['Verification']='Pin numbers checked, land and order code review open' if r['Ref'] not in ['F1 holder','Harness'] else 'Mechanical review open'
 if p=='XT30PW-M':r['Datasheet']='https://store.comet.bg/download-file.php?id=30571'
 if p.startswith('XT90'):r['Datasheet']='https://www.bto.pl/pdf/09025/XT90PW-M.pdf'
 if p=='SMCJ28A':r['Datasheet']='https://www.littelfuse.com/assetdocs/littelfuse_tvs_diode_smcj_datasheet.pdf'
 if r['Value']=='10uHV':r['Value']='10u 100V'
 if r['Value']=='100nHV':r['Value']='100n 100V'
 if p=='B160-13-F':r['Value']='Bootstrap 1 A 60 V Schottky'
 if p=='WSL36372L300FEA':r['Value']='2.30 mOhm 1% 3W Kelvin'
 if p=='TPS259470ARPWR':r['Value']='Auto retry eFuse 2.7-23 V 5.5 A'
def conn(r):
 p=r['MPN'];r['Pitch_mm']='2.50' if 'XH' in p else '10.90' if '90' in p else '5.00' if '30' in p else 'See drawing'
 r['Contact']='SXH-001T-P0.6' if 'XH' in p else 'Integral'
 r['Role']='Return' if 'GND' in r['Signal'] else 'Centre positive' if p=='PJ-102BH' and r['Pin']=='1' else 'Unused switch' if r['Signal']=='NC' else 'Signal or supply' if r['Ref']=='J2' else 'Positive'
 r['Status']='Schedule matches XML. Check physical mating face'
 r['Rating_A']='15 family' if '30PW' in p else '30 family' if '90PW' in p else '5' if 'PJ' in p else 'Confirm wire and crimp'
process('BOM',bom);process('Connectors',conn)
p=Path('docs/Matrix.md');s=p.read_text(encoding='utf8');s=s[s.index('# Power Conversion PCB | Compliance matrix'):].replace('Phase 2 status','Revision 2B status')
p.write_text("""# Revision 2B | Approval pending
Owner changes are recorded in [Phase2B.txt](Phase2B.txt). See [calculations](../calculations/Power.md) and [verification limits](../reports/Review.md). Historical missing inputs below are evidence gaps, not a request to repeat Phase 1.

IDs | Where addressed | Evidence still needed
---|---|---
B1 B2 P | 01 J1 F1 Q1 Q2 U1 U2 R1, 18–25.2 V, 24 A target, 25 A fuse | SOA, clamp, BMS and fuse coordination
J | 02 and 06 J3 19 V 3 A | Priority during shared faults and carrier tolerance
M | 03 and 07–08 J6 J7 J11 J12 18 V 3 A each | Surge, braking, shared limit
S D U | 04 and 06 J4 9 V 1 A, 09–10 J8–10 J13–15 5 V 0.5 A each | Logic thresholds and load tests
L A | 05–06 J5 5 V 4 A and J2 ADC | Hot trip, signal accuracy, power sequencing
G T | NT1 star, planned 2/1/1/2 oz | Physical isolation review, routing, airflow and heat
C E | sourcing/BOM.csv and Connectors.csv | Part, footprint and India purchasing review
W F | calculations/Power.md | Model validation and bench tests
K | 11 A3 pages, reports/ERC.rpt and Nets.xml | ERC clean. PCB untouched, DRC and release deferred
V | Test points present | No bench verification

"""+s,encoding='utf8')

