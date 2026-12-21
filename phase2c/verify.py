from pathlib import Path
import pymupdf as f,xml.etree.ElementTree as E,csv,hashlib
def rows(n):return list(csv.DictReader(open('sourcing/'+n+'.csv',encoding='utf-8-sig')))
def nw(path):return {frozenset((z.get('ref'),z.get('pin')) for z in x.findall('node')):x.get('name') for x in E.parse(path).findall('.//net')}
a=nw('snapshots/008-before-2C/actual.xml');b=nw('reports/Nets.xml')
assert a.keys()==b.keys()
assert all(not name.startswith('Net-') for name in b.values())
nets={t:v for ls,v in b.items() for t in ls}
for c in rows('Connectors'):
 n=nets[c['Ref'],c['Pin']]
 assert n==c['Signal'] or (c['Signal']=='NC' and n.startswith('unconnected')),c
assert len(rows('Connectors'))==32
k=f.open('reports/Schematic.pdf');s=f.open('phase2c/reports/Schematic.pdf');pdf=f.open('reports/Power_Conversion_2C.pdf')
assert len(k)==11 and len(pdf)==14
assert all(p.get_pixmap().digest==s[i].get_pixmap().digest for i,p in enumerate(k))
print('Identical connectivity across',len(a),'net groups and',len(nets),'pin records. All 32 connector rows matched. All 11 PDF pages match staged exports.')
refs=[r for r in rows('BOM') if r['Mount'] not in ('Harness','PCB feature') and r['Ref']!='F1 holder']
print('Missing order codes on native sheets',[(r['Ref'],r['MPN']) for r in refs if r['MPN'] not in k[int(r['Sheet'][:2])].get_text()][:12])
print('PDF link targets',sum(len(p.get_links()) for p in pdf))
for p in pdf:
 for j in p.get_links():
  if j['kind']==1:assert 0<=j['page']<len(pdf)
for x in [p for p in Path('.').glob('*.kicad_pcb')]:
 assert x.read_bytes()==(Path('snapshots/008-before-2C')/x.name).read_bytes()
print('PCB unchanged.')

