from pathlib import Path
import re,csv,xml.etree.ElementTree as et
r=et.parse('reports/Nets.xml')
nets={(a.get('ref'),a.get('pin')):n.get('name') for n in r.findall('.//net') for a in n.findall('node')}
for fp in sorted(set(row['Footprint'] for row in csv.DictReader(open('sourcing/BOM.csv',encoding='utf-8-sig')) if ':' in row['Footprint'])):
 lib,n=fp.split(':')
 p=(Path('.') if lib=='Review' else Path('C:/Program Files/KiCad/10.0/share/kicad/footprints'))/(lib+'.pretty')/(n+'.kicad_mod')
 pins=set(re.findall(r'\(pad "([0-9]+)"',p.read_text(encoding='utf8')))
 for row in csv.DictReader(open('sourcing/BOM.csv',encoding='utf-8-sig')):
  if row['Footprint']==fp and row['Ref']!='F1 holder':
   a={pin for ref,pin in nets if ref==row['Ref']}
   if a!=pins:print(row['Ref'],a^pins,fp)
print('Netlist pin count',len(nets))

