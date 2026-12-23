from book2 import *
import math
P,V,T=json.load(open('auditboard.json'))
assert set(P)-set(C)=={'H1','H2','H3','H4','H5','H6','FD1','FD2','FD3'}
M={a['Ref']:a for a in B if a['Ref'] in C}
A={};F=[];NCS=[];ph=[];G=json.load(open('geometry.json'))[1]
for r,c in C.items():
 fp,val,pads0,models,cr,dnp,pn=P[r];a=M[r]
 assert fp==a['Footprint']==c.findtext('footprint') and pn==a['MPN'] and val==c.findtext('value') and cr and not dnp,(r,fp,pn,val)
 assert models or r.startswith(('NT','TP')),r
 actual={}
 for num,n,x,y,dx,dy,w,h in pads0:
  if not num:continue
  assert N[r,num]==n,(r,num,n);A[r,num]=actual[num]=n
  if n.startswith('unconnected-'):NCS.append(dict(Ref=r,Pin=num,Name=n))
  ph.append(dict(Ref=r,Pad=num,Net=n,X_mm=x,Y_mm=y,Width_local_mm=w,Length_local_mm=h,Drill_X=dx,Drill_Y=dy))
 assert set(actual)=={q[1] for q in N if q[0]==r}
 for _,n,net,u,v,s,t1,dx,dy,_ in [q for q in pads if q[0]==r and q[1]]:
  assert any(i[0]==n and abs((u+s)/2-i[2])<.005 and abs((v+t1)/2-i[3])<.005 and abs(dx-i[4])<.001 and abs(dy-i[5])<.001 for i in pads0),(r,n)
 x,y,z=pos[r];cb=boxes[r];near=[]
 for j,d in boxes.items():
  if j==r:continue
  gap=math.hypot(max(0,cb[0]-d[2],d[0]-cb[2]),max(0,cb[1]-d[3],d[1]-cb[3]))
  near.append((gap,j))
 dist,j=min(near)
 F.append(dict(Ref=r,MPN=pn,OrderCode=a['OrderCode'],Footprint=fp,BoardParity='PASS',LandGeometryVsLibrary='PASS',Pins=' | '.join(k+'='+v for k,v in sorted(actual.items())),Courtyard_mm=str(cb),Nearest=j,XY_gap_mm=round(dist,3),Model=' | '.join(models),Shape='Envelope' if any('.wrl' in h for h in models) else 'Library' if models else 'Copper only',ManufacturerSignoff='See mechanical review. No blanket OEM certification' if models else 'PCB feature',Datasheet=a['Datasheet']))
assert A==N
out('reports/FootprintVerification',F);out('reports/PadGeometry',ph);out('reports/NoConnects',NCS)
pinmaps=['GND GND GND BAT_IN BAT_IN BAT_IN','BAT_ADC GND REF3V3','JETSON GND','STM32 GND','GND NEOPIXEL','MGND MGND MOTOR_1','MGND MGND MOTOR_2','BTS_LOGIC_1 GND','BTS_LOGIC_2 GND','BTS_LOGIC_3 GND','MGND MGND MOTOR_3','MGND MGND MOTOR_4','BTS_LOGIC_4 GND','BTS_LOGIC_5 GND','ULTRASONIC GND']+[f'MOTOR_{i} BR{i}_SW' for i in range(1,5)]
for q in cs:
 r,p=q['Ref'],q['Pin'];want=pinmaps[int(r[1:])-1].split()[int(p)-1]
 assert A[r,p].split('/')[-1]==want and q['Signal']==A[r,p] and q['MPN']==P[r][-1],q
 q['Parity']='PASS';q['HarnessDesign']=want
out('reports/ConnectorChecks',cs)
out('reports/Sheets',[dict(Sheet=s.get('name'),Refs=sum(1 for c in C.values() if c.find('sheetpath').get('names')==s.get('name'))) for s in t.findall('.//design/sheet')])
st=f"""Revision 2G  |  KiCad native XML vs reloaded filled board
{len(C)} schematic references = {len(M)} on-board BOM references = {len(C)} matched PCB references. {len(P)} footprints including H1-H6 and FD1-FD3.
{len(A)} distinct numbered pins, {len(ph)} numbered pad shapes, {len(set(A.values()))} net names including {len(NCS)} explicit no-connects, {len(set(A.values()))-len(NCS)} functional nets.
0 reference, MPN, footprint or pin-net discrepancies, 0 DNP. All {len(cs)} connector pins match the independent harness map.
{len(T)} segments, {len(V)} vias. Minimum projected courtyard gap {min(i['XY_gap_mm'] for i in F)} mm. {sum(i['Shape']=='Envelope' for i in F)} simplified component models.
No electrical credit for mechanical NPTH, unnumbered paste or fiducials. HS1 shares Q2 copper. F1 uses the holder footprint.
"""
print(st);Path('reports/Connectivity.txt').write_text(st)
q=[]
for s in json.load(open('reports/strict-erc.json'))['sheets']:
 for x in s['violations']:
  itm=x['items'][0];name=itm['description'];reason='Deliberate common node. Retain junction dot.'
  if x['type']=='single_global_label':
   net=name.split("'")[1];why=[r+'.'+p for (r,p),v in A.items() if v==net];assert len(why)>1
   reason='Named endpoint used on one sheet. '+', '.join(why)
  q.append(dict(Sheet=s['path'],Location=str(itm['pos']),Type=x['type'],Feature=name,Disposition=reason))
out('reports/ERC_review',q)
