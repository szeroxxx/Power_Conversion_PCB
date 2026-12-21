from pathlib import Path
import re,csv,collections,math,xml.etree.ElementTree as et,pymupdf as fitz
def read(n):
 with open('sourcing/'+n+'.csv',encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def write(n,rows):
 with open('sourcing/'+n+'.csv','w',newline='',encoding='utf-8-sig') as f:
  w=csv.DictWriter(f,rows[0].keys());w.writeheader();w.writerows(rows)
infos="""LM4040|TI 6.8|2.5 V A grade, budget 80 uA to 15 mA|U8 low knee error at one fault corner. Verify turn-on at U24/26/28/30
LM5069|TI 7-9|9 to 80 V, auto retry, 48.5 to 61.5 mV|SOA, clamp, retry and timer bias
LM5175|TI 7-9|3.5 to 42 V, 200 kHz target, 0.8 V FB|Transition, gate current, pulse saturation and compensation
LM74700|TI device|65 V positive max, pump referenced to ANODE|Verify reverse event and pump headroom
LM76005|TI device|60 V class, 5 A, 400 kHz internal|Effective C, BOOT and SW transients, junction temperature
TLV1805|TI 6-7|3.3 to 40 V, offset up to 6.5 mV, 14 mV typ hysteresis|Actual gate delay, cold start and dissipation
TLV803|TI 6-7|3.08 V falling ±2%, 130 to 270 ms release|50 us falling delay at stated test condition only
TMUX1511|TI 4-5|1.5 to 5.5 V, 3.6 V powered-off signal limit|MCU voltage ramp and pin charge
TPS25947|TI 6-8|2.7 to 23 V, 28 V abs, 5.5 A, 45 mOhm at 3 A|OUT versus IN, ILM endpoints, retry thermal and PCB pads
BSC016|Infineon tables 3-6|60 V, 1.6 mOhm at 10 V, 95 nC max at 10 V|Q1 contact cooling and Q11-14 dynamic loss
BSC028|Infineon tables 3-6|60 V, 2.8 mOhm at 10 V, 49 nC max at 10 V|Actual drive below 10 V, body diode recovery, ringing
CSD19536|TI Fig 4-10|100 V, 2.4 mOhm at 10 V, Rjc 0.4 K/W|Approve substitution. Validate hot SOA, retry, heat spreading
B160-|Diodes B120-B160|60 V 1 A SMA|Bootstrap pulse, reverse recovery, suffix and marking
B560C|Diodes B520C-B560C|60 V 5 A SMC|Inductive current decay and junction heating
BAS70|Nexperia BAS70H|70 V 70 mA SOD123F. 410 mV at 1 mA pulsed 25 C|Verify VF and leakage at cold and hot
BZT52|Diodes part data|12 V nominal at 5 mA SOD123|Verify slope, low bias, temperature, short overload
SMCJ28|Littelfuse SMCJ|28 V stand-off, 45.4 V at 33.1 A|Source waveform and repetitive energy
XAL1010-103|Coilcraft electrical table|10 uH ±20%, DCR max 14.8 mOhm, Isat 17.5 A|Current at 20 K rise 11.5 A. Check AC loss
XAL1010-153|Coilcraft electrical table|15 uH ±20%, DCR max 18.6 mOhm, Isat 15.5 A|Current at 20 K rise 9.9 A. Check AC loss
XAL1010-682|Coilcraft electrical table|6.8 uH ±20%, DCR max 8.9 mOhm, Isat 21.8 A|Current at 20 K rise 14 A. Check AC loss and Jetson pulse limit
XAL1510|Coilcraft electrical table|4.7 uH ±20%, DCR max 3.8 mOhm, Isat 39 A|Current at 20 K rise 21 A. Fault peak can exceed Isat
AQY221|Panasonic product table|40 V 1 Form A, check LED at 3 mA operate maximum|Hot off leakage, SOP lands and dropout
PA2512|Yageo individual PDF|7 mOhm ±1%, 3 W at 70 C, 75 ppm/K|Pair current sharing and Kelvin routing
PATT|Vishay 60124 family|0603 150 mW 75 V B 0.1%, E 25 ppm/K|Check termination, packaging suffix and installed TCR
WFMA|Vishay 30387|13 mOhm 1%, 4 W at 70 C|Pulse and pad heat
WSL3637|Vishay 30099 pp 1-2|2.30 mOhm 1%, 3 W at 70 C, Kelvin|Verify orientation and pulse test. Sense pins 3 and 4
WSLP|Vishay 30122 family|2512 3 W 1%|Pulse and solder temperature
35SVPF|Panasonic SVPF table|82 uF 35 V ±20%, 20 mOhm, 4 A at specified HF condition|Validate ripple spectrum, assembly and case clearance
C1206|KEMET individual PDF|100 nF 100 V ±5% X7R 1206|Check DC bias and ripple
EEU-FR|Panasonic product table|470 uF 50 V ±20%, 22 mOhm at 100 kHz|Ripple distribution and installed lifetime
B2B-XH|JST XH series|3 A at AWG22, 2.50 mm|Check latch, polarity and wire
B3B-XH|JST XH series|3 A at AWG22, 2.50 mm|J2 reference must follow MCU VDD
B2P-VH|JST VH series|10 A at AWG16, 3.96 mm|1.6 mm board, check tab orientation and keep away from ADC
PJ-102|Same Sky pp 1-2|5 A, 2.5 mm centre, 1 tip 2 sleeve 3 NC in circuit|Check mating plug retention, cable and board orientation
XT30|AMASS drawing V1.2|15 A, 0.8 mOhm, 5 mm main centres|1.7 mm drawing vs 1.9 mm library holes. Polarity pending
XT90|Family only|30 A, 0.4 mOhm, 10.9 mm centres|XT90PW30-M.G.* drawing differs from locked suffix. Verify face
0ATO|Littelfuse ATO catalog|25 A 32 V DC|Exact curve, interrupt rating, local ambient and holder
178.|Littelfuse FLR|30 A 32 V DC 4-pin terminal family|Mounting thickness and contact heat
HSC200|TE product 3-1630019-6|4.7 ohm ±5%, 200 W with specified mounting|External. Approve heat sink, lead inductance and pulse energy
SVH-|JST VH series|AWG20 to 16, use AWG16 for headline rating|Crimp tooling, strand area and insulation diameter
SXH-|JST XH series|AWG28 to 22, use AWG22 for headline rating|Crimp tooling and wire temperature
VHR-|JST VH series|2 circuit 3.96 mm|Verify lock and heat
XHP-|JST XH series|2.50 mm housing|Verify key, harness and mating side"""
def info(p):
 if p.startswith('RT0603'):
  t=Path('evidence/'+p+'.txt').read_text(encoding='utf8').replace('\u200b','')
  assert t.startswith(p) and all(v in t for v in ['0.1 W','75 V','0.1%'])
  return ['Yageo individual PDF',t.split(', ')[4]+' ±0.1% 0.1 W at 70 C, 75 V ceiling','Apply sqrt(P R) and temperature derating. Check pulses']
 if p.startswith('GRM'):
  v={'1H':50,'1C':16,'1E':25,'2A':100}[p[8:10]]
  val=int(p[10:12])*10**int(p[12])
  return ['Murata data via archive',str(val)+' pF '+str(v)+' V '+{'5C':'C0G 5%','R7':'X7R 10%','C7':'X7S 10%'}[p[6:8]],'Effective capacitance at voltage, frequency, temperature and age']
 for l in infos.splitlines():
  a,*r=l.split('|')
  if p.startswith(a):return r
 assert p in ('Copper test pad','Net tie','PCB copper') or 'tie' in p.lower(),p
 return ['Copper','No purchase','Physical review deferred']
cols=['DataBasis','CheckedRating','StillRequired']
for n in ['Purchase','BOM']:
 rows=read(n)
 for r in rows:
  if r['Mount']=='PCB feature':data=['Copper','No purchase','Layout review']
  else:data=info(r['MPN'])
  r.update(zip(cols,data))
  r['Release']='HOLD'
  if r['MPN'].startswith('BSC028'):r['Verification']='Q7-Q10 new selection needs approval'
  if r['MPN']=='BSC016N06NS':r['Verification']='Q1 retained, Q11-Q14 new brake circuit for review'
  if r['MPN']=='HSC2004R7J':r['Ref']='External J16-J19'
 write(n,rows)
 if n=='Purchase':write('DatasheetAudit',[{k:r[k] for k in ['OrderCode','Ref','Qty','Value','DataBasis','CheckedRating','StillRequired','Datasheet','Release']} for r in rows])

