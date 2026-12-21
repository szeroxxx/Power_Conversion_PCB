import pymupdf as f,csv,xml.etree.ElementTree as et
from pathlib import Path
d=f.open('reports/Schematic.pdf')
for i,p in enumerate(d):
 p.get_pixmap(matrix=f.Matrix(.53,.53)).save(f'img{i}.png')
if Path('reports/Nets.xml').exists():
 def groups(p):
  return {frozenset((z.get('ref'),z.get('pin')) for z in x.findall('node')):x.get('name') for x in et.parse(p).findall('.//net')}
 a=groups('../snapshots/008-before-2C/actual.xml');b=groups('reports/Nets.xml');print('nets',len(a),len(b),'symmetric diff',len(a.keys()^b.keys()))
 for s in list(a.keys()^b.keys())[:10]:print(a.get(s),b.get(s),sorted(s)[:7])
 print('named by KiCad',len([k for k in b.values() if k.startswith('Net-')]))

