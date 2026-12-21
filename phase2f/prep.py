from pathlib import Path
import re,shutil,csv
orig=Path('../phase2e')
snap=Path('../snapshots/015-20261221-233203-before-2F')
def read(p):return p.read_text(encoding='utf-8-sig')
def save(n,s):Path(n).write_text(s,encoding='utf8')
name='TI_CSD19536KTT_KTT0002A'
fp=f'(footprint "{name}" (version 20240108)(generator "pcbnew")(layer "F.Cu")(descr "TI CSD19536KTT KTT0002A 4222117/D. Exposed metal 4 is logical drain 2. 4.7 mm max")(attr smd)(property "Reference" "REF**"(at 0 -6.9 0)(layer "F.SilkS")(effects(font(size 1 1)(thickness 0.15))))(property "Value" "CSD19536KTT"(at 0 6.9 0)(layer "F.Fab")(effects(font(size 1 1)(thickness 0.15))))'
for layer,x,y,w,h in [('F.CrtYd',-9.35,-5.75,9.85,5.75),('F.Fab',0,-5.08,9.15,5.08)]:
 fp+=f'(fp_rect(start {x} {y})(end {w} {h})(stroke(width 0.05)(type default))(fill none)(layer "{layer}"))'
fp+='(fp_circle(center -7 -3.94)(end -6.76 -3.94)(stroke(width 0.12)(type default))(fill solid)(layer "F.SilkS"))'
for y in [-5.37,5.37]:fp+=f'(fp_line(start 0 {y})(end 9.2 {y})(stroke(width 0.15)(type default))(layer "F.SilkS"))'
for n,y in [(1,-2.54),(3,2.54)]:
 fp+=f'(pad "{n}" smd roundrect(at -6.9 {y})(size 3.82 1.05)(layers "F.Cu" "F.Mask" "F.Paste")(roundrect_rratio 0.047619))'
fp+='(pad "2" smd roundrect(at 3.4 0)(size 7.48 8.55)(layers "F.Cu" "F.Mask")(roundrect_rratio 0.00668449))'
for i in range(6):
 for j in range(7):
  fp+=f'(pad "" smd roundrect(at {3.4+1.17*(i-2.5):.3f} {1.15*(j-3):.3f})(size 0.97 0.95)(layers "F.Paste")(roundrect_rratio 0.052632))'
save('Review.pretty/'+name+'.kicad_mod',fp+')')
s=read(orig/'generate.py').replace('snapshots/013-20261221-231717-before-2E','snapshots/015-20261221-233203-before-2F').replace('REV  2E','REV  2F').replace('(rev "2E")','(rev "2F")')
s=s.replace("+('(dnp yes)' if r=='Q2' else '')","")
line=next(l for l in read(Path('../phase2d/design.py')).splitlines() if "sym('Q','CSD19536KTT'" in l)
s=re.sub(r'(?m)^wire\(\(171,34\).*$',line.replace('Package_TO_SOT_SMD:TO-263-3_TabPin2','Review:'+name),s)
s=s.replace('Q2    DNP   /   LINEAR SOA FAILED','Q2   KTT    G 1    D 2 + TAB    S 3').replace('Q2 excluded from assembly. The 25.2 V fault exceeds its safe operating area. J1 mating polarity requires proof.','Q2   CSD19536KTT    /    Verify case temperature during faults and retries. Prove J1 mating polarity before board import.').replace('Q2 FAILS LINEAR SOA','HOT SOA + FIT ON HOLD').replace('TDSON      S  1–3','TDSON      S  1–3')
assert 'DNP' not in s and "sym('Q','CSD19536KTT'" in s
save('generate.py',s)
idx=read(orig/'index.py').replace('2E','2F').replace('Q2 fails SOA. Do not build.', 'Hot SOA open. Do not build.')
save('index.py',idx)
ck=read(orig/'checks.py').replace('snapshots/013-20261221-231717-before-2E','snapshots/015-20261221-233203-before-2F').replace('enumerate([3,3,3,1,2],1)','enumerate([4,5,1],1)').replace(" and k!=('J3','3')",'')
ck=ck.replace('FAIL - DNP. Linear SOA insufficient','HOLD - hot SOA, retry heat and tab cooling').replace("expect('Q2','VBUS_PROT','VBUS_PROT','VBUS_PROT','HS_GATE','PASS_D')","expect('Q2','HS_GATE','PASS_D','VBUS_PROT')").replace("['DNP']=='YES' and B['Q2']['Qty']=='0'","['DNP']=='NO' and B['Q2']['Qty']=='1'").replace("['Rev']=='2E'","['Rev']=='2F'")
ck=ck.replace("  usage,stress,proof=", """  if i==2:l['PolarityReview']='1 G, 2 D including tab, 3 S. Network checked against TI'
  usage,stress,proof=""").replace("('Pass element DNP','25.2 V, 3.59 A, 15.53 ms vs about 0.7 A for 10 ms','Exceeds SOA at 25 C case. Replace and qualify')","('Hot swap','25.2 V, 3.59 A nominal, up to 29.61 ms timer screen','See HotSOA.md. Qualify maximum pre-fault case, controller limits and retries')").replace("SOA='FAIL' if i==2","SOA='HOLD' if i==2")
ck+="""
assert next(c for c in C if c.get('ref')=='Q2').findtext('value')=='CSD19536KTT'
assert N['Q2','1']==N['U2','10'] and N['Q2','2']==N['R1','2'] and N['Q2','3']==N['U2','9']
assert all('dnp yes' not in Path(q['File']).read_text() for q in sheets)
"""
save('checks.py',ck)

