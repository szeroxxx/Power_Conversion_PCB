from pathlib import Path
import re
s=Path('../phase2f/generate.py').read_text(encoding='utf-8-sig').replace('snapshots/015-20261221-233203-before-2F','snapshots/017-20261222-182110-before-2G').replace('2026-12-21','2026-12-22').replace('REV  2F','REV  2G').replace('(rev "2F")','(rev "2G")')
def change(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
change("'XT30UPB-M.G.Y','Amass','Connector_AMASS:AMASS_XT30UPB-M_1x02_P5.0mm_Vertical','XT30U-F'","'B3P-VH','JST','Connector_JST:JST_VH_B3P-VH_1x03_P3.96mm_Vertical','VHR-3N'")
change("'XT90PB-M.G.Y','Amass','Review:XT90PB_M_REVIEW','XT90-F'","'768290006','Molex','Connector_Molex:Molex_Mega-Fit_76829-0006_2x03_P5.70mm_Vertical','768240006'")
change("https://www.china-amass.net/uploads/25.XT90PB-M-SPEC-2025V0.pdf","https://www.molex.com/en-us/products/part-detail/768290006")
change('https://www.china-amass.net/xt30upb-m-product/','https://www.jst-mfg.com/product/pdf/eng/eVH.pdf')
change(" if kind in 'TBN':ns.reverse()", """ if kind=='N':ns.reverse()
 if kind in 'BT':
  ns=[g,g,g,a,a,a] if kind=='B' else [g,g,a]
  yy=[6,9,12,0,-3,-6] if kind=='B' else [6,9,0]
  r=sym('J',a,x+12,y+3,[('RET' if t==g else '+','passive',-12,yy[j]-3,0) for j,t in enumerate(ns)],rect(8,11),(mk,p,fp,ds),0,-15)
  for j,t in enumerate(ns):sch.append([r,p,a,j+1,t,'0' if t==g else v,i,mate,'Per harness definition'])
  wire((x,y+6),(x,y+max(yy)));label(x,y+6,g)
  if kind=='B':wire((x,y),(x,y-6))
  text(x+12,y+18,str(v)+' V   '+str(i)+' A',1.65)
  return""")
change('PIN ORDER ON HOLD','1-3 RET   4-6 BAT+')
change('LM5069MM-2/NOPB','LM5069MM-1/NOPB')
change('20 A continuous    •    Auto-restart','20 A continuous    •    Latched fault   /   cycle battery to reset')
change('Trial compensation','CCM model in Loop.csv')
change("'23.2k'","'13.7k'")
change('23.2k    /    90.52 W at 25.2 V across Q2    /    3.59 A','13.7k    /    58.75 W at 25.2 V across Q2    /    2.33 A')
change("C(199,148,'330n')","C(199,148,'1uT')")
change("caps.update({'1n':","caps.update({'1uT':('GRM31CR71H105KA61L','1206_3216Metric'),'1n':")
change("{'10uHV':'10u 100V'","{'1uT':'1u 50V','10uHV':'10u 100V'")
change("'732','9.09'","'698','9.09'")
change("'4.50' if amps","'4.71' if amps")
change('HSC2004R7J','HSC2003R3J')
change('4.7 ohm','3.3 ohm')
change('4.7R 5%','3.3R 5%')
change('https://www.te.com/en/product-3-1630019-6.html','https://www.mouser.in/c/?q=HSC2003R3J')
change("R(249,167,'1M')","R(249,167,'47k')")
change('HOT SOA + FIT ON HOLD','ENGINEERING SAMPLE   /   2G')
change('Verify case temperature during faults and retries. Prove J1 mating polarity before board import.','Fit 573300D00010G to drain lands. Faults latch off. Remove power and clear fault before reset.')
change(' if k==\'K\':art+=relay()',""" if k=='K':art+=relay()
 if k=='Z':r='U'+str(31+count[k]);uid=ids.get(r,u());dx=10;dy=-3;art=line((-2,-2),(2,-2))+line((-2,2),(2,2),(0,-2),(-2,2))+line((-2.7,-1.25),(-2,-2),(2,-2),(2.7,-2.75))""")
change("  chip(154,y+13", """  if v in (5,9):
   for xx,dy in [(77,26),(111,17)]:
    yy=y+dy+6
    sym('Z','2.5V',xx,yy,[('K','passive',0,-6,270),('A','passive',0,6,90),('NC','no_connect',6,0,180)],'',('TI','LM4040A25IDBZR','Package_TO_SOT_SMD:SOT-23','https://www.ti.com/lit/ds/symlink/lm4040.pdf'),0,-6)
    nc(xx+6,yy);label(xx,yy+6,g)
  chip(154,y+13""")
change("('NC','no_connect',6,0,180)","('NC','passive',6,0,180)")
change(" if part=='LM4040A25IDBZR':"," if part=='LM4040A25IDBZR' and k!='Z':")
change("if k not in ['U','J','K']","if k not in ['U','J','K']")
change("if k=='Z':r=","if k=='Z':r=")
change("if k=='F':art=", "if k=='F':art=")
change("part('D',122,48,", "count['TP']=50;tp(135,34,'REV');count['TP']=1\npart('D',122,48,")
change("NetTie:NetTie-2_SMD_Pad2.0mm","Review:Star_8mm")
Path('Review.pretty/Star_8mm.kicad_mod').write_text('(footprint "Star_8mm"(version 20240108)(generator "pcbnew")(layer "F.Cu")(attr smd exclude_from_pos_files exclude_from_bom)(net_tie_pad_groups "1,2")(property "Reference" "REF**"(at 0 -5 0)(layer "F.SilkS")(effects(font(size 1 1)(thickness 0.15))))(property "Value" "STAR"(at 0 5 0)(layer "F.Fab")(effects(font(size 1 1)(thickness 0.15))))(fp_rect(start -4.25 -4.25)(end 4.25 4.25)(stroke(width 0.05)(type default))(fill none)(layer "F.CrtYd"))(pad "1" smd rect(at -2 0)(size 4 8)(layers "F.Cu"))(pad "2" smd rect(at 2 0)(size 4 8)(layers "F.Cu"))(fp_line(start -1 0)(end 1 0)(stroke(width 7.9)(type default))(layer "F.Cu")))')
Path('gen.py').write_text(s,encoding='utf8')
# co-mounted solderable heat sink. Both feet are live.
p=Path('Review.pretty/TI_CSD19536KTT_KTT0002A.kicad_mod')
v=(Path('../snapshots/017-20261222-182110-before-2G')/p).read_text().rstrip()[:-1]
v=v.replace('-9.35 -5.75','-14 -13.65').replace('9.85 5.75','14 13.65')
for y in [-6.92,6.92]:v+=f'(pad "2" smd rect(at 0 {y})(size 13.7 1.85)(layers "F.Cu" "F.Mask" "F.Paste"))'
p.write_text(v+')')
idx=Path('../phase2f/index.py').read_text(encoding='utf-8-sig').replace('2F','2G').replace('Hot SOA open. Do not build. Confirm AMASS mating polarity.', 'Review only. Verify harness continuity and cooling.').replace('/  05','/  05')
Path('index.py').write_text(idx,encoding='utf8')

