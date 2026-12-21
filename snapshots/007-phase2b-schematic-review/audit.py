import xml.etree.ElementTree as et,pymupdf as f,csv
r=et.parse('reports/Nets.xml')
for n in r.findall('.//net'):
 a=[z.get('ref') for z in n.findall('node')]
 for s in set(a):
  if a.count(s)>1 and s.startswith(('C','R','J','D','L','F','K')):print('SHORT',n.get('name'),s)
 if len(a)==1 and 'unconnected' not in n.get('name'):print('single',a)
nets={(a.get('ref'),a.get('pin')):n.get('name') for n in r.findall('.//net') for a in n.findall('node')}
for row in csv.DictReader(open('sourcing/Connectors.csv')):
 if row['Signal']!='NC' and nets.get((row['Ref'],row['Pin']))!=row['Signal']:print(row['Ref'],nets.get((row['Ref'],row['Pin'])))
for i in (1,2,3,5,8,9):print(i,[v for (s,p),v in sorted(nets.items(),key=lambda z:int(z[0][1])) if s=='U'+str(i)])
d=f.open('reports/Schematic.pdf')
for p in d:p.get_pixmap(matrix=f.Matrix(.48,.48)).save('p%d.png'%p.number)
