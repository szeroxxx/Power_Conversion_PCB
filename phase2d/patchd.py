from pathlib import Path
s=Path('original.py').read_text(encoding='utf8').splitlines()
def swap(i,a,b):
 assert a in s[i],(i,a)
 s[i]=s[i].replace(a,b)
swap(37,'"2C"','"2D"')
for i in [250,258]:
 if '2C' in s[i]:swap(i,'2C','2D')
swap(75,'8 if vert','14 if vert and k=="D" and num>=11 else 8 if vert')
swap(73,"v=='470u+'","v.startswith('+')") if "v=='470u+'" in s[73] else None
s[225]+="\n if num==1:note(332,259,'Q2 exception     G 1   D 2 + tab   S 3',1.75,teal,True)"
swap(224,'MOSFET','TDSON ')
swap(230,"(223,123,'HS_GOOD'),","")
s[230]+="\n  label(244,123,'HS_GOOD',0)"
swap(235,"(49,76,'RUN'),","")
s[235]+="\n  label(48,76,t+'RUN',0)"
swap(188,"net(x-55,y,t+'_EN')","label(x-60,y,t+'_EN')")
swap(374,"'130k'","'127k'")
swap(240,"The motor power feeds terminate at the driver modules. Supply driver logic separately from LOGIC_5V.","Driver power and logic are separate. See sheets 12 and 13 for local energy sinks on the protected outputs.")
s[241]="  note(21,213,'Install and cool all four brake resistors. Verify peak current, duration and returned energy before motor operation.',2.05)"
s[242]+="""
 11:('STARTUP AND ADC','Bus-good releases the five EN dividers. Motor delay depends on actual ceramic capacitance.','Scope MCU VDD and BAT_ADC on abrupt removal, brownout, reset and hot connection. No powered-off injection allowed.'),
 12:('BRAKE ENERGY   /   1 + 2','One external HSC2004R7J per channel. Both pins are live. Do not ground pin 2.','Current and duty limits depend on the measured motor profile, cable inductance and installed heat sink.'),
 13:('BRAKE ENERGY   /   3 + 4','One external HSC2004R7J per channel. Both pins are live. Do not ground pin 2.','Current and duty limits depend on the measured motor profile, cable inductance and installed heat sink.'),"""
swap(247,'Check contact turn-off during power loss.','U23 and K1 are in series. See sheet 11.') if 'Check contact' in s[247] else None
s[260]=" note(18,54,'01 — 07     /     CONVERSION AND OUTPUTS',2.7,blue,True)"
s[261]=" note(216,54,'08 — 13     /     OUTPUTS AND PROTECTION',2.7,blue,True)"
s[262]+="\n desc+=['Bus-good interlock   /   3.3 V supervisor and analog switch','J16 and J17   /   external brake loads 1 and 2','J18 and J19   /   external brake loads 3 and 4']"
s[264]='  x=18+198*(i//7);y=62+25*(i%7)'
swap(265,'186,23','186,19')
swap(267,'y+16','y+13')
swap(289,'fet(249,60)',"""sym('Q','CSD19536KTT',249,60,[('G','input',-11,0,0),('D','passive',0,-10,270),('S','passive',0,10,90)],mos(),('TI','CSD19536KTT','Package_TO_SOT_SMD:TO-263-3_TabPin2','https://www.ti.com/lit/ds/symlink/csd19536ktt.pdf'),17,-3)""")
swap(237,"net(170,161,'ADC_ISO');","")
swap(398,"wire((167,161),(190,161))","label(167,161,'ADC_IN',90);label(190,161,'ADC_SW',90)")
swap(348,"fet(x,68,not motor);fet(x,132,not motor)","fet(x,68,True);fet(x,132,True)")
s[125]="\nimport json\ndata=json.loads(Path('ds.json').read_text(encoding='utf-8-sig'))\ndef datasheet(p,d):\n if p.startswith(('RT0603','PA2512')):return 'https://www.yageogroup.com/component-documentation/download/specsheet/'+p\n if p.startswith('PATT'):return 'https://www.vishay.com/docs/60124/patt.pdf'\n if p.startswith('WSLP'):return 'https://www.vishay.com/docs/30122/wslp.pdf'\n if p.startswith('WFMA'):return 'https://www.vishay.com/docs/30387/wfm.pdf'\n if p in ['VHR-2N','B2P-VH','SVH-41T-P1.1']:return 'https://media.digikey.com/pdf/data%20sheets/jst%20pdfs/vh%20series.pdf'\n if p in ['B2B-XH-A','B3B-XH-A','XHP-2','XHP-3','SXH-001T-P0.6']:return 'https://media.digikey.com/PDF/Data%20Sheets/JST%20PDFs/XH%20Series.pdf'\n return data.get(p,d).split('?srsltid')[0]\n"+s[125]
s[44]+=';ds=datasheet(part,ds)'
s[410]="for row in bom:row[6]=datasheet(row[4],row[6])\n"+s[410]
s[406]=Path('protection.py').read_text(encoding='utf-8-sig')+'\ndirectory()'
s[409]+="""
for q,m,p,v,d in [(4,'TE Connectivity','HSC2004R7J','4.7R 5% 200W chassis','https://www.te.com/en/product-3-1630019-6.html'),(4,'JST','VHR-2N','Brake mate','https://www.jst-mfg.com/product/pdf/eng/eVH.pdf'),(8,'JST','SVH-41T-P1.1','Brake crimp','https://www.jst-mfg.com/product/pdf/eng/eVH.pdf')]:
 bom.append(['Harness',q,v,m,p,'Off board',d,'12/13','Review','India source unverified'])"""
out='\n'.join(s).replace("REV  2C","REV  2D")
out=out.replace('PGD is diagnostic only. Verify pass FET SOA before power-up.','PGD holds converter enables low via D6 to D10 on sheet 11.').replace('Nominal trip 19.70 V    /    release 18.88 V','Ideal trip 19.70 V    /    release 18.88 V')
out=out.replace("5:'20k'","5:'29.4k'")
Path('design.py').write_text(out,encoding='utf8')

