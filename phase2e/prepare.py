from pathlib import Path
import re,shutil
old=Path('../snapshots/013-20261221-231717-before-2E')
s=Path('../phase2d/design.py').read_text(encoding='utf-8-sig').splitlines()
shutil.copy2('../phase2d/ds.json','ds.json')
s[3]+="""
base=Path('../snapshots/013-20261221-231717-before-2E')
ids={}
for file in base.glob('*.kicad_sch'):
 raw=file.read_text(encoding='utf8')
 ids[file.stem]=re.search(r'\\(uuid ([a-f0-9-]+)\\)',raw)[1]
 for r,uid in re.findall(r'\\(symbol\\(lib_id "Review:([^"]+)"\\).*?\\(uuid ([a-f0-9-]+)\\)',raw):ids[r]=uid
"""
s[19]=s[19].replace('sid=u()','sid=ids[n]')
s[42]=s[42].replace('uid=u()','uid=ids.get(r,u())')
s[61]=s[61].replace("+f'(uuid {uid})'", "+('(dnp yes)' if r=='Q2' else '')+f'(uuid {uid})'")
s[107]="""
 if a=='STM32':kind='H'
 if a=='NEOPIXEL':kind='N'
 p,mk,fp,mate={
 'X':('B2B-XH-A','JST','Connector_JST:JST_XH_B2B-XH-A_1x02_P2.50mm_Vertical','XHP-2'),
 'A':('B3B-XH-A','JST','Connector_JST:JST_XH_B3B-XH-A_1x03_P2.50mm_Vertical','XHP-3'),
 'H':('B2B-PH-K-S','JST','Connector_JST:JST_PH_B2B-PH-K_1x02_P2.00mm_Vertical','PHR-2'),
 'P':('39281023','Molex','Connector_Molex:Molex_Mini-Fit_Jr_5566-02A_2x01_P4.20mm_Vertical','39012020'),
 'N':('430450212','Molex','Connector_Molex:Molex_Micro-Fit_3.0_43045-0212_2x01_P3.00mm_Vertical','430250200'),
 'T':('XT30UPB-M.G.Y','Amass','Connector_AMASS:AMASS_XT30UPB-M_1x02_P5.0mm_Vertical','XT30U-F'),
 'B':('XT90PB-M.G.Y','Amass','Review:XT90PB_M_REVIEW','XT90-F')}[kind]
 ds={'B':'https://www.china-amass.net/uploads/25.XT90PB-M-SPEC-2025V0.pdf','T':'https://www.china-amass.net/xt30upb-m-product/','H':'https://www.jst-mfg.com/product/pdf/eng/ePH.pdf','X':'https://media.digikey.com/PDF/Data%20Sheets/JST%20PDFs/XH%20Series.pdf','A':'https://media.digikey.com/PDF/Data%20Sheets/JST%20PDFs/XH%20Series.pdf'}.get(kind,'https://www.molex.com/en-us/products/part-detail/'+p)
"""
s[108]=" ns=[a,g]+(['REF3V3'] if kind=='A' else [])"
s[109]=" if kind in 'TBN':ns.reverse()"
s[110]=s[110].split('(mk,p,fp,')[0].replace("'TIP+'","'19V+'")+'(mk,p,fp,ds),0,-15)'
s[113]=''
for i in range(117,121):s[i]=''
s[224]=" if num==1:rows.append(('F1 base','MAXI','3581'))"
s[237]=" if num==1:note(332,259,'Q2    DNP   /   LINEAR SOA FAILED',1.75,teal,True)"
s[260]=" 1:('BATTERY ENTRY    /    DO NOT POWER','18.0–25.2 V DC   /   20 A continuous target   /   F1 MAXI 25 A   /   OVLO 27.0 V nominal','Q2 excluded from assembly. The 25.2 V fault exceeds its safe operating area. J1 mating polarity requires proof.'),"
s[287]=" note(16,245,'HOLD    /    Q2 FAILS LINEAR SOA     •     DO NOT BUILD OR ENERGIZE',2.44,blue,True)"
s[296]=s[296].replace('24 A nominal','20 A continuous')
s[297]=s[297].replace('25.2\',24','25.2\',20')
s[298]=s[298].split("part('F'")[0]+"""part('F',52,77,'25 A MAXI',('Littelfuse','0299025.ZXNV','Review:Keystone_3581_MAXI_REVIEW','https://m.littelfuse.com/~/media/automotive/datasheets/fuses/automotive-fuses/littelfuse_maxi_32v_blade_fuses.pdf'),False)"""
s[306]=s[306].split("('Vishay',")[0]+"""('Bourns','CSI2H-2512K-2L30F','Review:CSI2H_2512K_Kelvin','https://www.bourns.com/docs/product-datasheets/csi2h-2512.pdf'),0,-11)"""
s[307]="wire((171,34),(249,34),(249,50));fet(249,60);"+s[307].split(';',2)[2]
s[314]=s[314].replace('24.9k','23.2k')
s[323]+="""
note(152,199,'R6   23.2k    /    90.52 W at 25.2 V across Q2    /    3.59 A',1.91,blue,True)
note(152,209,'R1   Kelvin pads 3 and 4 sense at the inner edges of lands 1 and 2.',1.75)
note(20,100,'J1   /   PIN ORDER ON HOLD',1.60,teal,True)
"""
s[491]=s[491].replace("XHP-2',7","XHP-2',6").replace("P0.6',17","P0.6',15")
s[492]="""bom.append(['F1 holder',1,'MAXI vertical','Keystone Electronics','3581','Review:Keystone_3581_MAXI_REVIEW','https://ken.keyeuro.eu/pdf/3581.pdf','01','Hold','Review'])
for q,p in [(1,'39012020'),(1,'430250200'),(2,'39000038'),(2,'430300007')]:
 bom.append(['Harness',q,'Housing' if q==1 else 'Crimp','Molex',p,'Cable','https://www.molex.com/en-us/products/part-detail/'+p,'Harness','Hold','Review'])
for q,p in [(1,'PHR-2'),(2,'SPH-002T-P0.5S')]:
 bom.append(['Harness',q,'Housing' if q==1 else 'Crimp','JST',p,'Cable','https://www.jst-mfg.com/product/pdf/eng/ePH.pdf','Harness','Hold','Review'])
"""
code='\n'.join(s).replace('2.30m  3W','2.30m  5W').replace('REV  2D','REV  2E').replace('(rev "2D")','(rev "2E")').replace('F1 25 A','F1 25 A MAXI').replace(' /      DESIGN REVIEW ONLY',' /      HOLD   •   DO NOT BUILD')
Path('generate.py').write_text(code,encoding='utf8')
exec(compile(code,'generate.py','exec'))

