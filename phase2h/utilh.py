import csv
from pathlib import Path
def out(f,a):
 with open(f+'.csv','w',encoding='utf-8-sig',newline='') as q:
  w=csv.DictWriter(q,fieldnames=list(dict.fromkeys(k for i in a for k in i)));w.writeheader();w.writerows(a)
def rd(f):return list(csv.DictReader(open(f+'.csv',encoding='utf-8-sig')))
