# Revision 2C | Power and protection review
Engineering estimates for schematic review only. Owner targets in docs/Phase2B.txt supersede Phase 2. Datasheets under docs/reference include the TI families, WSL3637 and Same Sky. No physical tests or final PCB thermal model.

## Simultaneous operation
Rail | V | A | W | assumed efficiency | stage heat W
---|---:|---:|---:|---:|---:
Jetson |19|3|57|93%|4.29
Motor power |18|12|216|94%|13.79
STM32 |9|1|9|90%|1.00
Driver logic and ultrasonic |5|3|15|89%|1.85
NeoPixel |5|4|20|90%|2.22
Total |||317||23.15

Target load power plus conversion losses and 45 mΩ x 63.5 A² / 0.89 for branch losses gives 343.36 W at BUS. Solve I(V - 0.0055 I) = 343.36 using two 1.6 mΩ FETs and 2.30 mΩ shunt. Efficiency is a planning assumption including converter magnetics. Branch voltage drops reduce terminal voltage. Measurements must include fuse, contacts, harness, bias, PCB loss and elevated Rds.

Battery V | estimated A | input W | total loss W | headroom to 20.88 A
---|---:|---:|---:|---:
18.0|19.19|345.39|28.39|1.69
22.2|15.53|344.69|27.69|5.35
25.2|13.67|344.39|27.39|7.21

Minimum threshold exceeds modeled steady demand by 8.8% at low line. End-to-end efficiency must exceed 84.35% at 18 V to stay below minimum. No guarantee during motor startup, thermal derating or branch faults. All six logic loads and all four motors at rating consume 100% of their converter ratings.

BUS in these calculations denotes VBUS_PROT. REV denotes BAT_REV. Revision 2C uses WFMA2512R0130FEA and two PA2512FKM7T0R007E for the respective 13 and 3.5 milliohm average shunts. Values are unchanged. Qualify pulse behaviour, TCR, thermal rise, and ceramic bias before approval.

## 01 | Battery path
J1 to 25 A 0ATO025.V to Q1 source. U1 ANODE and EN on fused side, CATHODE on Q1 drain at REV. VCAP uses 1 µF from pump to ANODE, verify effective C above 100 nF at 13 V. Gate drive referenced to source, pump about 12–13 V. Check <15 V controller differential absolute limit with ringing. U2 senses Kelvin leads and drives Q2 drain upstream, source at BUS. Separate voltage leads R1 pads 3 and 4. PGD 100k to BUS for diagnostic only.

LM5069MM-2/NOPB per TI sections 7, 8 and 9. WSL36372L300FEA 2.30 mΩ ±1%, 3 W at 70°C. 55 mV/R = 23.913 A. 48.5 mV/2.323 mΩ = 20.878 A, 61.5 mV/2.277 mΩ = 27.009 A. These are limiting thresholds. Fast circuit breaker 80–130 mV corresponds to 34.4–57.1 A before propagation effects. Element ±75 ppm/K over 100 K can add ±0.75%. At 19.19/23.91/27.01 A, shunt 0.85/1.32/1.68 W. Illustrative 33 K/W gives 28/44/55 K rise. Actual board thermal resistance unverified. At 27 A for 27 ms demand is ~45 mJ, below continuous rating at 70°C. No separate pulse overload rating credited. Verify manufacturer pulse curve for circuit breaker overshoot and repeated retries.

UVLO independent 53.6k / 10k, 15.90 V falling plus 1.126 V nominal hysteresis for 17.03 V rising. This allows input sag and does not replace pack cutoff. Tolerance corner 2.55 x (1+53.6x1.001/9.99)+30µ x 53654 = 17.86 V. OVLO 19.6k / 2k. 2.50 x 10.8 = 27.00 V rising, 2.4–2.6 V thresholds and ±0.1% give 25.873–28.131 V. Allow another ~20 mV for 1 µA bias. Hysteresis 12–30 µA x 19.6k = 0.235–0.589 V, nominal 0.412 V, restart 26.59 V typical. OVLO disconnect is delayed (~11 µs typical control delay plus gate discharge), not a precision voltage clamp.

RPWR 24.9k. TI eq 9 gives P ≈ (24900/130000 + 0.00118 Vds)/0.0023 = 96.2 W at 25.2 V, 83.3 W at low Vds. TIMER 330 nF x 4 V /85 µA = 15.53 ms, IC-only 10.34–26.92 ms, 9.31–29.61 ms at ±10% C excluding DC bias. Insertion delay ~240 ms nominal. Automatic retry can repeat dissipation.
Bulk 940 µF plus 20 + 30 + 60 + 90 + 0.3 µF = 1140.3 µF nominal. At +20% and 25.2 V energy 0.435 J. Unloaded ramp with constant 83.3 W then current limit at 23.91 A takes C(V² - Vx²)/(2P) + C Vx/I ≈ 5.32 ms with Vx=P/I. Initial 3.82 A at 25.2 V. Converter EN can assert before PGD. Reflected output capacitor energy adds roughly 0.03 J at nominal capacitance, plus external loads. Sustained short nominal ~96 W x 15.53 ms = 1.49 J, ~2.85 J at long timing before power tolerance. At 4 V and 24 A check 96 W linear operation as well. OVLO step to 45.4 V from 25.2 V creates initial 20.2 V differential, 24 A x 20.2 V x 11 µs = 5.33 mJ before gate discharge in an illustrative current-limited case. Actual surge current may be much higher. **SOA not established** for hot BSC016N06NS, including transient Zth, active loads, reverse output, turn-off inductance and retry. Do not authorize short tests.

At 1.6 mΩ each Q1/Q2 loses 0.59/0.92/1.17 W for 19.19/24/27 A. At 1.7x hot resistance and illustrative 40 K/W this means 40/63/79 K rise per device. Actual temperatures depend on copper and coupling. 25 A fuse sees 76.8% nominal at low line. At 27 A the overload ratio is only 1.08. No reliable rapid fuse action can be assumed. BMS reference exceeds max slow threshold by 2.99 A only. Retain fuse pending temperature curve, time-current and fault interruption checks. At 27 A even 1 mΩ dissipates 0.73 W per contact. XT90, FLR holder, wire, crimp and 30 A BMS thermal and delay coordination remain open. KiCad holder describes PCB thickness up to 1.5 mm. Resolve mechanical fit before layout.

## Surge exposure
[SMCJ28A](https://www.littelfuse.com/assetdocs/littelfuse_tvs_diode_smcj_datasheet.pdf) stand-off 28 V, breakdown 31.1–34.4 V, rated clamp 45.4 V at 33.1 A for rated waveform. This is not an arbitrary surge ceiling. TVS on REV also conducts via Q1. Check polarity reversal with inductance, source impedance, fuse let-through, surge energy and layout overshoot.

Exposed node | absolute or component limit | 45.4 V screen
---|---|---
LM74700 ANODE/EN |65 V positive|19.6 V margin. CATHODE minus ANODE must stay within −5 to 75 V
LM5069 VIN/SENSE/OUT/PGD |100 V|54.6 V margin. Sense differential ±0.3 V. OVLO sees ~4.24 V vs 7 V
Q1, Q2 and bridge FETs |60 V Vds|14.6 V static margin before ringing
BUS ceramics |100 V|54.6 V margin
EEU-FR1H471 |50 V|4.6 V margin, no repetitive surge credit
LM5175 VIN/VISNS and SW |60 V|14.6 V absolute margin, 42 V operating range exceeded. BOOT ~52.8 vs 68 V. BIAS driven by output, 40 V absolute
LM76005 PVIN |65 V|19.6 V margin. SW limited to VIN+0.3 steady, BOOT minus SW 5.5 V. BIAS output-fed ≤30 V
Regulated nodes |TPS25947 IN 28 V absolute, 23 V operating|No direct bus path in normal conversion. A failed high-side switch passing 45.4 V violates both, plus LM5175 BIAS or LM76005 BIAS and low voltage loads. No proof of fault containment
ADC |two 49.9k top parts |~21.45 V each with clamp operating, 9.2 mW each

GRM32EC72A106KE05L 10µF/100V and C1206C104J1RACTM 100nF/100V at BUS and REV. Treat 40–100% effective C as sensitivity only, pending actual Murata bias, AC level, ageing and temperature curves. 18 input converter ceramics at 40% retain 72 µF. Total BUS after bulk −20% and 40% ceramic ≈832 µF. Voltage rating alone does not establish ripple capacity.

## 02–05 | Conversion
LM5175 133k RT = 200 kHz (180–220), CCM hiccup via 93.1k. UVLO 127k/10k ≈16.66 V with 1.5 µA sink. SS 100 nF x 0.8 V / 5 µA = 16 ms. LM76005 RT open 400 kHz (350–450), SS open 6.3 ms nominal, EN 130k/10k 16.86 V typical. No external RT or SS required. FB lower 10k, ±0.1% both arms. LM5175 0.788–0.812 V, LM76005 PWM 0.987–1.017 V.

Output | upper kΩ | V range | L µH | ripple pp / peak A at 18, 22.2, 25.2 V | high-line RMS A | Isat A | main Cin/Cout µF
---|---|---|---|---|---|---|---
19 |227.5|18.68–19.32|6.8|0.70/3.76, 2.01/4.01, 3.44/4.72|3.16|21.8|30/50
18 |215|17.70–18.30|4.7|transition, 3.62/13.81, 5.47/14.74|12.10|39|60/100
9 |80.6|8.93–9.23|15|0.75/1.38, 0.89/1.45, 0.96/1.48|1.04|15.5|30/50
5 logic |40.2|4.95–5.11|10|0.90/3.45, 0.97/3.48, 1.00/3.50|3.01|17.5|30/80
5 LED |40.2|4.95–5.11|6.8|1.33/4.66, 1.42/4.71, 1.47/4.74|4.02|21.8|30/100

Buck ΔI=Vo(1-Vo/Vi)/(Lf). Boost ΔI=Vi(1-Vi/Vo)/(Lf). Peak = average + ΔI/2, RMS = sqrt(I²+ΔI²/12). At unity motor ratio ideal single-mode ripple tends to zero, which is not physical for four-switch transition. Average low-line input 12.77 A. Assuming a 20% boost interval as sensitivity gives 3.83 A pp and ~14.69 A peak. Jetson low-line pure boost also needs transition verification. Minimum f and −20% L high-line peak estimates 5.39, 15.80, 1.69, 3.72, 5.05 A. LED below 6 A minimum HS threshold. Verify valley protection, switching loss, tolerance and saturation across current and temperature.

Pulse shunts WSLP2512R0100FEA and WSLP25123L000FEA. Continuous I²R upper screen at 5.39/15.8 A = 0.29/0.75 W, check pulse curves. Minimum buck valley 53.2 mV/R = 5.32/17.73 A. Boost raw min 119 mV/R = 11.9/39.67 A, maximum 221 mV/R = 22.1/73.7 A before slope. Fault saturation possible. Average shunts 13 mΩ and 7||7 mΩ yield 3.85/14.29 A, 43–57 mV range 3.31–4.38 and 12.29–16.29 A before shunt tolerance, losses 0.117/0.504 W. These limits do not enforce the continuous output ratings.

TI eq 25 slope C = 2 µS L/(5 Rs) = 272/627 pF. 220/470 pF trial increases ramp. Compensation 2.21k/1.30k with 100nF series and 1nF parallel. Simplified buck-only loop H=0.00127 Zcomp (0.8/Vo)/(5 Rs)/(Io/Vo+sCo) exp(−s/2fs), Zcomp = (R+1/sCs) || 1/sCp. Nominal Co 51/101 µF predicts ~7.3/7.7 kHz and ~76/78° phase margin. At 40% effective C ~17.7/18.7 kHz and ~62/69°. This assumes ideal current loop, excludes sampled slope, boost RHP zero, average limiter, ESR and transition. Verify by full averaged/switching model and loop injection. No sign-off.

B160-13-F 60 V 1 A external Schottkys, GRM188R71C474KA88D 470nF each. Using 37/71 nC typical 10 V gate charges for illustration gives Q/C droop 0.079/0.151 V before bias derating, 7.4/14.2 mA per gate at 200 kHz. Verify pulse current and gate margin. Four gates switching gives 29.6/56.8 mA, 0.218/0.417 W at 7.35 V. Motor worst 95 nC x 4 x 220k = 83.6 mA exceeds 65 mA VCC short-circuit test point. Check actual gate charge at 7.35 V and VCC dissipation before release.
Bridge conduction 2R(I²+ΔI²/12) ≈0.056/0.469 W. Hard leg overlap 0.5 Vi I (tr+tf) f with 46/18 ns ≈0.348/0.544 W at high line. Illustrative hottest FET 50 K/W x (half conduction + overlap) adds 19/39 K to ambient before coupling, hot Rds, Coss and recovery. LM76005 whole-stage loss x 29.6 K/W gives 30/55/66 K rise as a screen, leaving LED ambient ~59°C to 125°C. Actual substrate and airflow unknown.

Buck Cin RMS ≤I/2 = 1.5,6,0.5,1.5,2 A. Cout high-line RMS ΔI/√12 = 0.99,1.58,0.28,0.29,0.43 A, excluding boost and load steps. 50 V output MLCC main banks at 40% retain 20/40/20/32/40 µF. Verify effective capacitance, current sharing and ESR heating. Pulse limits, hiccup and eFuse retry may interact. Four motor branches permit 14.4 A nominal above 12 A shared rating. Reverse blocking traps energy downstream. 11 µF nominal at 18 V can absorb only 0.88 mJ to 22 V (0.35 mJ at 40%). No motor TVS credited. Input OVLO cannot remove this energy. Require validated braking sink or active clamp before motor use.
## 06–10 | Branch settings
TPS259470ARPWR. ILIM = 3334/R. Combine ±0.1% resistor limits with ±10% device screen above 1 A, ±15% extrapolated from 0.5 A endpoint below 1 A. The latter is an estimate, not a guaranteed 0.65 A bin. Check TI table 6.5, sections 7.3 and 8. The 1.65k example min 1.8 A vs nominal 2.028 A illustrates why these estimates require validation. Yageo RT and Vishay PATT order codes follow in each row.

Outputs | ILM series Ω and MPN | nominal / low / high A | OVLO nominal and low–high V | ramp ms | drop V / loss W | rise K
---|---|---|---|---|---|---
J3 Jetson |909 + 17.4 RT0603BRD07909RL + PATT0603E17R4BGTS|3.599 / 3.236 / 3.963|20.16 (19.82–20.60)|31.4|0.135 / 0.405|17–30
J6 J7 J11 J12 motors |909 + 17.4 RT0603BRD07909RL + PATT0603E17R4BGTS|3.599 / 3.236 / 3.963|19.20 (18.88–19.62)|29.7|0.135 / 0.405|17–30
J4 STM32 |2550 + 14 RT0603BRD072K55L + PATT0603E14R0BGTS|1.300 / 1.169 / 1.432|9.78 (9.62–9.99)|14.9|0.045 / 0.045|2–3
J8 J9 J10 J13 J14 J15 logic and sensor |5110 + 18.2 RT0603BRD075K11L + RT0603BRD0718R2L|0.650 / 0.552 / 0.748|5.58 (5.49–5.70)|8.25|0.0225 / 0.0113|0.47–0.84
J5 NeoPixel |732 + 9.09 RT0603BRD07732RL + RT0603BRD079R09L|4.499 / 4.045 / 4.954|5.58 (5.49–5.70)|8.25|0.180 / 0.720|30–54

OVLO rising 1.183–1.223 V x (1+Rtop/10k), ±0.1% and 0.1 µA leakage. 3.3 nF gives ~0.606 V/ms. FLT and AUXOFF are open-drain outputs to individual test pads only. Use instrument pull-up within 5 V and local ground. EN and OVLO driven by dividers. ITIMER time = C x 1.51 V / 1.8 µA. 2.2 nF gives 1.85 ms, 1.13–3.19 ms before C tolerance. Motor 33 nF gives 27.68 ms, 16.98–47.88 ms before C tolerance. Example only, one 4 A, 10 ms motor start and three 2 A running motors total 10 A, below 12 A. At 90% C fastest timer ~15.3 ms. Fast-trip, current limiting and thermal shutdown can supersede blanking. Overload may enter active limiting followed by thermal shutdown and automatic retry. Do not assume an unconditional disconnect at timer expiry or simultaneous full-load start capability.

45 mΩ and 41.7–74.5 K/W screens. LED at converter minimum may receive 4.77 V before harness. 45 mA trip margin at minimum is narrow. At assumed 2 mΩ contact resistance 4 A dissipates 32 mW per contact. For future 70 µm outer copper, illustrative 2 mm x 50 mm path ~6.2 mΩ at 20°C, 99 mW each way, ~50 mV loop drop. IPC-2221 external empirical I=0.048 ΔT^0.44 A_mil²^0.725 gives about 3 K isolated trace rise. Not a routed result. Check actual XT30, neckdowns, vias and coupling.

## ADC protection | 05
REV through 2 x RT0603BRD0749K9L, lower RT0603BRD0710KL, GRM188R71H104KA93D 100 nF. LM4040A25IDBZR shunts to GND. RT0603BRD074K7L 4.7k limits current to Panasonic AQY221N2S normally open contact. RT0603BRD071ML 1M pulls output down. 390 Ω LED drive from REF3V3, about 4.61–5.26 mA at 3.3 V and 1.50–1.25 V forward drop, above 3 mA operate max. REF must be the switched MCU supply and capable of this load. No signal clamp to MCU VDD.

Case | calculated static result
---|---
Normal, contact closed | Divider gain with 1.0047M load and 4.7k series gives ~2.264 V at 25.2 V, ≤2.270 V allowing ±0.1% before ADC leakage. ~227 µA from pack. Thevenin ~13.6k at pin, 9.01k at filter, fc ~177 Hz. Every 100 nA shunt leakage changes output ~0.90 mV. TI does not guarantee off-knee accuracy here. Verify calibration and ADC acquisition.
REF absent, contact open | Specified 10 nA max off leakage x 1.001M ≤10.01 mV steady, with no intentional current path to REF. Check hot leakage, contamination and MCU pin leakage.
One upper short | At 25.2 V clamp current ≈(25.2−2.5)/49.9k−250µ−2.5µ = 202 µA. At 18 V ~58 µA, below 80 µA full-temperature minimum. Upper bound near 2.520 V by monotonic shunt response, accuracy not guaranteed at low current.
Lower open | At 25.2 V clamp ~225 µA, at 18 V ~153 µA. TI section 6.8 ±19 mV +1 mV gives ~2.520 V clamp ceiling, ~2.509 V at loaded ADC. Series path limits short-to-ground current to ≤0.537 mA using clamp voltage.

Static protection is conditional. K1 is not instantaneous. A falling supply, unplugged ground, independent REF supply or welded contact can cause injection. Before release prove turn-off and discharge versus VDD decay, ADC absolute limits and charge injection, or add supervised early disconnect. DC results do not certify unpowered safety during transitions.

