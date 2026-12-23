from place import *
from utilh import *
from shapely.geometry import box,Point
import math
P,V,T=json.load(open('auditboard.json'))
S=json.load(open('sides.json'))
z=Path('Power_Conversion_PCB.kicad_pcb').read_text(encoding='utf8')
A=rd('reports/ModelBounds')
B={x['Ref']:box(*(float(x[k]) for k in ['Xmin','Ymin','Xmax','Ymax'])) for x in A}
print(collections.Counter(S.values()),collections.Counter(S[r]for r in B))
assert set(back)=={r for r in B if S[r]=='BOTTOM'}
def side(r):return S.get(r,'Off board' if r=='Harness' else 'TOP')
for f in ['BOM','Purchase']:
 a=rd('../sourcing/'+f)
 for row in a:
  r=row['Ref'];row['Side']=' + '.join(sorted(set(map(side,r.split(', ')))));row['Revision']='2H layout / 2G circuit'
  if r in P:assert P[r][-1]==row['MPN']
 out('sourcing/'+f,a)
fp=[];pg=[];alln=set()
for r,(foot,val,mp) in m.items():
 a,b,ps,model,ct,dnp,pn=P[r]
 assert foot==a and val==b
 assert {(i,j)for i,j,*_ in ps if i}==set(mp.items()),r
 fp.append(dict(Ref=r,Side=S[r],MPN=pn,Footprint=a,Value=b,Pins=len(mp),PadShapes=sum(bool(i[0])for i in ps),Parity='Matched',CourtyardObjects=ct,Model=' | '.join(model)))
 for i,n,x,y,dx,dy,w,h in ps:
  if not i:continue
  alln.add(n);pg.append(dict(Ref=r,Pin=i,Net=n,Side=S[r],X=x,Y=y,DrillX=dx,DrillY=dy,PadW_local=w,PadH_local=h))
out('reports/FootprintVerification',fp);out('reports/PadGeometry',pg)
mount=[Point(x,y).buffer(3.5) for x,y in [(6,24),(234,6),(6,174),(234,174)]]
print('mount',min((b.distance(p),r)for r,b in B.items()for p in mount))
print('back clearance',min((b.distance(B[s]),s,r)for r,b in B.items() if r in back for s in B if s not in back and (s[0] in 'QUJLF' or s in ['C4','C5','R1'])))
print('pth',min((b.distance(Point(p['X'],p['Y']))-max(p['PadW_local'],p['PadH_local'])/2,r,p['Ref'])for r,b in B.items()if r in back for p in pg if p['DrillX']))
a=rd('../sourcing/Connectors')
for row in a:
 r=row['Ref'];b=B[r];q=next(p for p in pg if p['Ref']==r and p['Pin']==row['Pin'])
 assert S[r]=='TOP' and q['Net']==row['Signal'],(r,q,row)
 dist,near=min((b.distance(g),n)for n,g in B.items()if n!=r and n not in back)
 x,y,w,h=b.bounds
 row.update(Side='TOP',PinX_mm=q['X'],PinY_mm=q['Y'],EdgeGap_mm=round(min(x,y,240-w,180-h),2),BodyGap_mm=round(dist,2),Nearest=near,HardwareGap_mm=round(min(b.distance(p)for p in mount),2),VerticalAccess='Clear' if dist>0 and not any(b.intersects(B[i])for i in back) else 'Check',PinMatch='Yes')
print('connectors',len(a),min((float(i['BodyGap_mm']),i['Ref'])for i in a),set(i['VerticalAccess']for i in a))
out('sourcing/Connectors',a);out('reports/ConnectorChecks',a)
ignored=[n for n in alln if n.startswith('unconnected-')]
out('reports/IntentionalNC',[r for r in pg if r['Net'] in ignored])
stats=[]
for layer in ['F.Cu','In1.Cu','In2.Cu','B.Cu']:
 tr=[math.hypot(u-x,v-y) for n,l,x,y,u,v,w in T if l==layer]
 zones=[re.search(r'\(layer "([^"]+)',i)[1]for i in z.split('\n\t(zone\n')[1:]if '(filled_polygon' in i]
 area=sum(float(i['Fill_mm2']) for i in rd('reports/ZoneArea') if i['Layer']==layer)
 stats.append(dict(Layer=layer,Tracks=len(tr),Length_mm=round(sum(tr),1),ThroughVias=len(V),FilledZones=zones.count(layer),Pour_mm2=round(area,1),PourPct=round(area/432,2)))
out('reports/Layers',stats)
lines=[str(i)for i in stats]+[f'{len(fp)} schematic references matched. {sum(i["Pins"]for i in fp)} unique pins and {len(pg)} electrical pad shapes. {len(alln)-len(ignored)} functional nets and {len(ignored)} deliberate NC.']
for f in ['drc','strict-drc']:
 d=json.load(open('reports/'+f+'.json'))
 print(f,d.get('ignored_checks'))
 assert not any(d[k]for k in ('violations','unconnected_items','schematic_parity'))
 lines.append(f+' 0 DRC / 0 opens / 0 parity issues')
print(*lines,sep='\n')
Path('reports/Connectivity.txt').write_text('\n'.join(lines)+'\n')
th=rd('../calculations/Thermal')
for i in th:
 if i['Assumed_K_W']:
  t=float(i['Loss_W'])*float(i['Assumed_K_W'])
  i.update(Estimate_C=round(50+t,2),RthetaPlus10pct_C=round(50+1.1*t,2),Side='TOP',Condition='2H screen, local ambient with spacing maintained')
out('calculations/Thermal',th)
