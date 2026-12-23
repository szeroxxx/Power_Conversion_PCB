import xml.etree.ElementTree as E,collections,re,math,json,csv
from pathlib import Path
from collections import Counter,defaultdict
def rd(n):return list(csv.DictReader(open(n+'.csv',encoding='utf-8-sig')))
def out(n,a):
 with open(n+'.csv','w',encoding='utf-8-sig',newline='')as f:
  w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in a for k in r)));w.writeheader();w.writerows(a)
def net(d):
 t=E.parse(d+'/Nets.xml')
 C={c.get('ref'):c for c in t.findall('.//components/comp')};V={r:c.findtext('value')for r,c in C.items()};P=defaultdict(dict);N=defaultdict(dict)
 for n in t.findall('.//nets/net'):
  for a in n.findall('node'):
   r=a.get('ref');i=a.get('pin');P[r][i]=n.get('name');N[r][i]=a.get('pinfunction')or '-'
 return C,V,P,N
def show(d,refs):
 C,V,P,N=net(d)
 for r in refs.split():
  print(r,V[r],*[(i+(N[r][i]if r[0]=='U'else '')+'='+('NC' if n.startswith('unconnected') else n.split('/')[-1]))for i,n in sorted(P[r].items(),key=lambda z:int(z[0]) if z[0].isdigit()else 0)])

