# Revision 2D | Review calculations and operating limits

The 317 W figure is the sum of the requested external loads. It is a design target. All thresholds in this file are design calculations. Temperatures and efficiency depend on the future assembly. See [the component audit](../sourcing/DatasheetAudit.csv) for source links, [the schematic](../reports/Schematic.pdf) and [the open items](../reports/Review.md). Proposed departures from the locked hardware require approval.

## Power and thermal envelope

Rail | V | A | W | assumed efficiency | converter loss W | high-line winding loss W at max 25 °C DCR
---|---:|---:|---:|---:|---:|---:
Jetson |19|3|57|93%|4.29|0.089
Motor power |18|12|216|94%|13.79|0.556
STM32 |9|1|9|90%|1.00|0.020
Driver logic and ultrasonic |5|3|15|89%|1.85|0.134
NeoPixel |5|4|20|90%|2.22|0.144
Total |||317||23.15|0.943

Use winding loss as a check inside the efficiency allowance. The 45 mΩ switch screen adds 63.5 A² × 0.045 / 0.89 = 3.21 W upstream. Four brake networks draw about 6.2 mA each near 18 V (6 mA bias plus 0.23 mA sensing). Add 0.65 W planning reserve for these and control overhead. Required bus power is approximately 344.01 W. Switch drops reduce delivered voltage. The 12 A motor budget leaves about 2.994 A per load with board bias included. To deliver a full 3 A each, validate at least 12.025 A continuously plus ripple and leakage. The logic budget has zero assigned spare capacity. Its regulator silicon has a higher 5 A rating.

Solve I = 2P / (V + sqrt(V² − 4RP)). Cold R = 6.30 mΩ for Q1, Q2 and R1. Hot scenario uses 1.7 times both channel resistances plus a 2.32 mΩ shunt and 7.7 mΩ other series resistance. These are sensitivity tests, not measured harness values.

Pack V | I at 6.30 mΩ | I at 16.82 mΩ | total losses at 16.82 mΩ | margin to 20.878 A | I at 26.82 mΩ
---|---:|---:|---:|---:|---:
18.0 |19.24|19.47|33.38 W|1.41 A|19.69
22.2 |15.57|15.68|31.15 W|5.20 A|15.80
25.2 |13.70|13.78|30.20 W|7.10 A|13.86

At 18 V the complete system needs at least 84.36% efficiency to stay under the minimum slow limit. At 16.82 mΩ and that limit, only 368.5 W is available at the bus. Four simultaneous 3.6 A motor loads alone use 259 W output. With the other 101 W and conversion losses, this exceeds the low-line budget. Stagger starts or provide verified external current control. There is no guaranteed Jetson hold-up on a common-bus fault.

At an illustrative local 50 °C, a 125 °C junction design ceiling permits the following effective thermal resistances. These figures are cooling requirements for review. They do not set the actual ambient.

Device | loss screen | maximum K/W | interpretation
---|---:|---:|---
Q1 at 19.47 A |1.03 W|72.8|Hot channel factor 1.7, verify pump drive
Q2 at 19.47 A |1.55 W|48.4|TI 62 K/W example would yield about 146 °C. Provide a lower resistance heat path or reduce load
Q2 at 23.91 / 27.01 A |2.33 / 2.98 W|32.2 / 25.2|Limit conditions. Do not allow indefinite overload
U5 / U6 / U7 |1.00 / 1.85 / 2.22 W|75 / 40.5 / 33.8|Assigning all stage loss to each IC gives 80 / 105 / 116 °C with TI 29.6 K/W. U7 has little coupling margin
LED eFuse |0.72 W|104|41.7 to 74.5 K/W reference boards imply 80 to 104 °C. 45 mΩ specified at 3 A, extrapolated to 4 A
Motor or Jetson eFuse |0.405 W|185|67 to 80 °C using those same reference boards

For the 16.82 mΩ low-line case, removing 33.4 W with a 15 K rise from room to local air requires enclosure-to-room thermal resistance below 0.45 K/W if all losses are internal. Place the four brake loads outside that thermal volume. Adjacent sources can raise local ambient far above room temperature. A board temperature prediction requires copper geometry, interface resistance, airflow and measured loss. The reference θJA values do not specify those conditions.

## 01 and 11 | Input and start sequence

J1 pin 2 through F1 to Q1 source. U1 ANODE and EN on fused side, CATHODE on Q1 drain at BAT_REV. Verify C1 effective capacitance above 100 nF at pump bias. Gate drive about 12–13 V above source, verify less than 15 V controller differential including ringing. U2 pin 2 senses R1 pad 3, pin 1 senses pad 4. Q2 changes to [CSD19536KTT](https://www.ti.com/lit/ds/symlink/csd19536ktt.pdf), 100 V D2PAK, pin 1 gate, 2 drain including tab, 3 source. U2 gate drive 11.4 to 12.6 V above OUT in regulation. Q1 remains BSC016N06NS.

LM5069MM-2/NOPB per TI sections 7, 8 and 9. WSL36372L300FEA 2.30 mΩ ±1%, 3 W at 70°C. 55 mV/R = 23.913 A. 48.5 mV/2.323 mΩ = 20.878 A, 61.5 mV/2.277 mΩ = 27.009 A. These are limiting thresholds. Fast circuit breaker 80–130 mV corresponds to 34.4–57.1 A before propagation effects. Element ±75 ppm/K over 100 K can add ±0.75%. At 19.19/23.91/27.01 A, shunt 0.85/1.32/1.68 W. Illustrative 33 K/W gives 28/44/55 K rise. Actual board thermal resistance unverified. At 27 A for 27 ms demand is ~45 mJ, below continuous rating at 70°C. No separate pulse overload rating credited. Verify manufacturer pulse curve for circuit breaker overshoot and repeated retries.

UVLO independent 53.6k / 10k, 15.90 V falling plus 1.126 V nominal hysteresis for 17.03 V rising. This allows input sag and does not replace pack cutoff. Tolerance corner 2.55 x (1+53.6x1.001/9.99)+30µ x 53654 = 17.86 V. OVLO 19.6k / 2k. 2.50 x 10.8 = 27.00 V rising, 2.4–2.6 V thresholds and ±0.1% give 25.873–28.131 V. Allow another ~20 mV for 1 µA bias. Hysteresis 12–30 µA x 19.6k = 0.235–0.589 V, nominal 0.412 V, restart 26.59 V typical. OVLO disconnect is delayed (~11 µs typical control delay plus gate discharge), not a precision voltage clamp.

Allow 2.323 mΩ × 1.0075 for an additional illustrative 100 K shunt excursion. Minimum becomes 20.72 A. Maximum at the opposite resistance corner is 27.21 A. R1 losses with 2.323 mΩ at 19.47 / 23.91 / 27.01 A are 0.88 / 1.33 / 1.70 W. A 57.1 A pulse lasting 100 µs deposits 0.76 mJ in R1. Actual pulse duration, current and repeat rate must be bounded. The Vishay 30099 land dimensions for the 2.30 mΩ range give 2.95 mm pad width, 4.52 mm inner gap, 1.68 mm sense length, 0.61 mm split and 9.91 mm total. The local part uses those dimensions.

F1 is 0ATO025.V, 25 A 32 V. The 178.6165.0001 FLR holder is rated 30 A / 32 V. About 78% utilization at 19.47 A is conditional on temperature. The [related ATOF table](https://origin-savvis.littelfuse.com/~/media/automotive/datasheets/fuses/passenger-car-and-commercial-vehicle/blade-fuses/littelfuse_atof_datasheet.pdf#page=2) lists 23 A at 20 °C and 19 A at 65 °C for 25 A. This is a warning for the locked ATO variant, not a substitute qualification curve. Do not increase F1 to 30 A without re-coordinating the pack, wiring, connector and holder. A 27 A overload is only 108% of nameplate. The BMS reference alone cannot establish interruption or protection. Every 1 mΩ contact costs 0.38 W at 19.47 A. Obtain exact fuse curves and pack prospective short current before energizing.

U2 RPWR = 24.9 kΩ. TI equation 9 gives P ≈ (24900/130000 + 0.00118 Vds)/0.0023 = 96.2 W at 25.2 V. TIMER 330 nF × 4 / 85 µA = 15.53 ms, 9.31–29.61 ms with IC limits and ±10% C before bias. Total input C approximately 1140.3 µF, screen at 1368.4 µF. At 25.2 V this stores 0.435 J. With P = 83.3 W and Vx = P/I, unloaded rise C(V² − Vx²)/(2P) + C Vx/I ≈ 5.32 ms. A sensitivity run at 0.76 times power takes about 6.96 ms. That factor comes from the 19/25 mV data point at a different resistor and VDS. It is not a guaranteed tolerance here. Gate charge, capacitor bias, pre-bias and converter turn-on must be measured. At 96.2 W a short deposits 1.49 J nominal, 2.85 J on the long timer, or 3.53 J at 1.24 times nominal power. Automatic retry repeats that stress.

Q2 figure 4-10 single-pulse screen at 25 °C case uses the lower DC curve, roughly 7–8 A at 25 V and 4 A at 45 V. Required current at 25.2 V is 3.82 A nominal, 4.74 A in the 1.24 sensitivity case. A rough linear factor (175−85)/150 = 0.60 reduces the DC readout to 4.2–4.8 A at 85 °C case. There is no demonstrated hot margin at that corner. The 10 ms trace cannot be used as a 30 ms guarantee. At 4 V and 27 A the device sees 108 W. The 45.4 V surge on a charged 25.2 V bus can initially impose 20.2 V × 24 A × 11 µs = 5.33 mJ before gate discharge under an assumed current cap. Actual current may exceed that. TI lists 0.4 K/W maximum junction to case. The 119 W pulse would add at most about 48 K for a fixed case in a lumped model. Localized linear-mode heating and case temperature accumulation still require hot SOA testing. Do not use avalanche energy as linear-mode permission.

U2 PGD releases at SENSE minus OUT of 0.67–1.85 V on a falling differential. D6–D10 hold enables low before release. Worst normal static sink estimate at 25.2 V is 25.2/100k + 5 × 25.2/127k + 6 µA = 1.25 mA versus the 2 mA VOL test. At 25 °C the diode screen gives 0.15 + 0.41 = 0.56 V, and an extra ≤0.30 V at R124. Both are below the operating thresholds. Check hot reverse leakage, cold VF, a retained charge restart and the brief overload during shutdown. This interlock does not prove the pass MOSFET has fully enhanced.

R8/R18 use 127k / 10k. The standby source current comes out of EN. Estimated LM5175 turn-on = 1.23 × 13.7 − 1.5 µA × 127k = 16.66 V. At 1.29 V, 1 µA and ±0.1%, about 17.58 V. R28/R32/R36 now use 127k / 10k, nominal LM76005 turn-on 16.49 V, high corner about 17.18 V with 200 nA. At low line and 16.82 mΩ the bus is about 17.67 V. Verify marginal startup at high resistor drift. C151 nominal motor time constant 9.27 ms. With EN initially 0.6 V and final 1.33 / 1.85 V, time to 1.23 V is about 18.6 / 6.5 ms. Delay varies with bias, diode conduction, bus ramp and threshold. Other rails can start together.


## Surge exposure
[SMCJ28A](https://www.littelfuse.com/assetdocs/littelfuse_tvs_diode_smcj_datasheet.pdf) stand-off 28 V, breakdown 31.1–34.4 V, rated clamp 45.4 V at 33.1 A for rated waveform. This is not an arbitrary surge ceiling. TVS on REV also conducts via Q1. Check polarity reversal with inductance, source impedance, fuse let-through, surge energy and layout overshoot.

Exposed node | absolute or component limit | 45.4 V screen
---|---|---
LM74700 ANODE/EN |65 V positive|19.6 V margin. CATHODE minus ANODE must stay within −5 to 75 V
LM5069 VIN/SENSE/OUT/PGD |100 V|54.6 V margin. Sense differential ±0.3 V. OVLO sees ~4.24 V vs 7 V
Q1 and bridge FETs |60 V Vds|14.6 V static margin before ringing
BUS ceramics |100 V|54.6 V margin
EEU-FR1H471 |50 V|4.6 V margin, no repetitive surge credit
LM5175 VIN/VISNS and SW |60 V|14.6 V absolute margin, 42 V operating range exceeded. BOOT ~52.8 vs 68 V. BIAS driven by output, 40 V absolute
LM76005 PVIN |65 V|19.6 V margin. SW limited to VIN+0.3 steady, BOOT minus SW 5.5 V. BIAS output-fed ≤30 V
Regulated nodes |TPS25947 IN 28 V absolute, 23 V operating|No direct bus path in normal conversion. A failed high-side switch passing 45.4 V violates both, plus LM5175 BIAS or LM76005 BIAS and low voltage loads. No proof of fault containment
ADC |two 49.9k top parts |~21.45 V each with clamp operating, 9.2 mW each

GRM32EC72A106KE05L 10µF/100V and C1206C104J1RACTM 100nF/100V at BUS and REV. Treat 40–100% effective C as sensitivity only, pending actual Murata bias, AC level, ageing and temperature curves. 18 input converter ceramics at 40% retain 72 µF. Total BUS after bulk −20% and 40% ceramic ≈832 µF. Voltage rating alone does not establish ripple capacity.

## 02–05 | Conversion
LM5175 133k RT = 200 kHz (180–220), CCM hiccup via 93.1k. UVLO 127k/10k ≈16.66 V with 1.5 µA source. SS 100 nF x 0.8 V / 5.65 µA ≈ 14.2 ms. LM76005 RT open 400 kHz (350–450), SS open 6.3 ms nominal, EN 127k/10k 16.49 V typical. No external RT or SS required. FB lower 10k, ±0.1% both arms. LM5175 0.788–0.812 V, LM76005 PWM 0.987–1.017 V.

Output | upper kΩ | V range | L µH | ripple pp / peak A at 18, 22.2, 25.2 V | high-line RMS A | Isat A | main Cin/Cout µF
---|---|---|---|---|---|---|---
19 |227.5|18.68–19.32|6.8|0.70/3.76, 2.01/4.01, 3.44/4.72|3.16|21.8|30/50
18 |215|17.70–18.30|4.7|transition, 3.62/13.81, 5.47/14.74|12.10|39|60/100
9 |80.6|8.93–9.23|15|0.75/1.38, 0.89/1.45, 0.96/1.48|1.04|15.5|30/50
5 logic |40.2|4.95–5.11|10|0.90/3.45, 0.97/3.48, 1.00/3.50|3.01|17.5|30/80
5 LED |40.2|4.95–5.11|6.8|1.33/4.66, 1.42/4.71, 1.47/4.74|4.02|21.8|30/100

Buck ΔI=Vo(1-Vo/Vi)/(Lf). Boost ΔI=Vi(1-Vi/Vo)/(Lf). Peak = average + ΔI/2, RMS = sqrt(I²+ΔI²/12). At unity motor ratio ideal single-mode ripple tends to zero, which is not physical for four-switch transition. Average low-line input 12.77 A. Assuming a 20% boost interval as sensitivity gives 3.83 A pp and ~14.69 A peak. Jetson low-line pure boost also needs transition verification. Minimum f and −20% L high-line peak estimates 5.39, 15.80, 1.69, 3.72, 5.05 A. LED below 6 A minimum HS threshold. Verify valley protection, switching loss, tolerance and saturation across current and temperature.

Pulse shunts WSLP2512R0100FEA and WSLP25123L000FEA. Continuous I²R upper screen at 5.39/15.8 A = 0.29/0.75 W, check pulse curves. Minimum buck valley 53.2 mV/R = 5.32/17.73 A at nominal shunt, 25 °C thresholds. Boost raw min 119 mV/R = 11.9/39.67 A, maximum 221 mV/R = 22.1/73.7 A before slope. Fault saturation possible. Average shunts 13 mΩ and 7||7 mΩ yield 3.85/14.29 A, 43–57 mV range 3.31–4.38 and 12.29–16.29 A before shunt tolerance, losses 0.117/0.504 W. These limits do not enforce the continuous output ratings.

TI eq 25 slope C = 2 µS L/(5 Rs) = 272/627 pF. 220/470 pF trial increases ramp. Compensation 2.21k/1.30k with 100nF series and 1nF parallel. Simplified buck-only loop H=0.00127 Zcomp (0.8/Vo)/(5 Rs)/(Io/Vo+sCo) exp(−s/2fs), Zcomp = (R+1/sCs) || 1/sCp. Nominal Co 51/101 µF predicts ~7.3/7.7 kHz and ~76/78° phase margin. At 40% effective C ~17.7/18.7 kHz and ~62/69°. This assumes ideal current loop, excludes sampled slope, boost RHP zero, average limiter, ESR and transition. Verify by full averaged/switching model and loop injection. No sign-off.


### Gate drive and switching losses

Q7–Q10 change from BSC016N06NS to the same BSC028N06NS as Q3–Q6. At 220 kHz a conservative four gates per cycle × 95 nC would draw 83.6 mA. Replacing them with 49 nC parts gives 43.1 mA per controller. At nominal 200 kHz and 37 nC this estimate is 29.6 mA. The charge test uses 10 V and 50 A. Actual operation depends on the modulation region and drive. The LM5175 65 mA figure is a typical shorted VCC test, not an allowed operating current. At 7.35 V, 43.1 mA implies 317 mW gate power. Feeding from 18 / 19 V adds 459 / 502 mW regulator loss. Treating all of that energy as IC heat plus 4 mA × 25.2 V gives about 29 / 30 K rise on the 33.1 K/W HTSSOP reference board. During startup with 25.2 V input the same screen is 39 K. Verify VCC, bias handover, temperature and bootstrap voltage at unity duty. With 470 nF and 49 nC, ideal bootstrap droop is 0.104 V or 0.261 V at 40% retained C. B160-13-F sees about 11 mA average recharge per active gate before leakage. Measure peak current and reverse ringing.

Using 2.8 mΩ at 10 V gives two-channel conduction loss about 0.056 / 0.82 W. A 2x resistance sensitivity for heat and reduced gate voltage gives 0.112 / 1.64 W. Using 46 ns overlap per hard leg, 0.5 × 25.2 × I × 200 kHz × 46 ns yields 0.35 / 1.39 W. A hottest-device example with half the hot conduction plus all overlap gives 0.41 / 2.21 W and a required motor device path below 34 K/W at 50 °C for 125 °C. At 50 K/W the motor example would exceed that target. Validate across actual gate edges, Coss, diode recovery, board coupling and cooling. RDS at 10 V is not guaranteed at the lower bootstrap drive.

Buck Cin RMS ≤I/2 = 1.5,6,0.5,1.5,2 A. Cout high-line RMS ΔI/√12 = 0.99,1.58,0.28,0.29,0.43 A, excluding boost and load steps. 50 V output MLCC main banks at 40% retain 20/40/20/32/40 µF. Verify effective capacitance, current sharing and ESR heating. Pulse limits, hiccup and eFuse retry may interact. 

A 45.4 V bus transient remains outside LM5175 recommended operation. A converter high-side short can pass battery voltage into low-voltage bias pins or exceed TPS25947 limits. In particular the former 5 V branch 20k / 10k EN divider reached 8.4 V at 25.2 V versus a 6.5 V pin maximum. R58, R76, R82, R88, R106, R112 and R118 now use 29.4k. At ±0.1% this gives 6.41 V worst before leakage at 25.2 V, and high turn-on near 4.83 V including a 0.1 µA sensitivity. At 28.13 V the same divider reaches 7.15 V, still unsafe. The operating gap to minimum converter voltage is only about 120 mV. Do not credit an eFuse alone as a rated input surge stop. Independent pre-regulator or branch disconnection and fault injection review are still required for a certified single-fault design.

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


**Additional ILM corner check.** The table uses the headline accuracy estimate. TI 6.5 has 3.960 A minimum for 750 Ω and 1.800 A for 1.65k. Scaling 2970 A·Ω as a sensitivity bound with +0.1% resistance gives 3.203 A at 926.4 Ω, 1.157 A at 2564 Ω and 4.004 A at 741.09 Ω. With an added +0.25% resistance over 100 K the LED estimate drops to 3.994 A. These extrapolations are not guaranteed bin limits. Keep the requested 4.5 A nominal and 4 A load target on hold pending hot tests or explicit threshold change. Logic minimum near 0.552 A is an extrapolation as well.

## 12–13 | Braking envelope

One local, self-powered shunt per motor downstream of each TPS259470A. J16–J19 each require a separate [TE HSC2004R7J](https://www.te.com/en/product-3-1630019-6.html) between pin 1 and pin 2. Neither lead is a ground connection. Mount on a qualified external heat sink. Use a short paired harness, away from ADC wiring. The B560C diode returns lead current to the local rail when the MOSFET turns off. An open resistor or missing harness removes the energy sink. A shorted MOSFET leaves roughly 69 W continuous at 18 V until protection intervenes.

At 18 V the pair of 2k feeds passes about 6 mA to the 12 V clamp. Allocate about 0.95 mA to the 2.5 V reference and up to 0.4 mA comparator quiescent draw, leaving approximately 4.65 mA before gate switching. At 21 V each feed dissipates 40.5 mW and the zener below about 108 mW at nominal Vz. Confirm bias across actual zener tolerance and gate charge. Nominal 95 nC / 2.2 µF gives a 43 mV supply step. Start from a cold, uncharged branch can defeat the comparator until its bias comes up. No protection credit for that condition.

Ideal switching threshold = Vref × (1 + 68.1/10 + 68.1/1000) − Vdrive × 68.1/1000. Rise 19.695 V and fall 18.878 V. Screening ±0.1% resistors, ±20 mV reference, ±6.5 mV offset and ±14 mV hysteresis allowance gives rise 19.34–20.05 V and fall 18.46–19.30 V with low 0–0.1 V and high 11–13 V drive. The comparator hysteresis is typical. Release can approach the 18.30 V converter high corner. Check chatter and threshold drift.

At an illustrative 3 A returned current, 18.46 / 4.935 = 3.74 A sink at the low corner before wire and FET losses. At 21 V / 4.465 Ω the load draws 4.70 A and dissipates 98.8 W. A 3 A return at 20 V represents 60 W average per channel or 240 W combined. Four coincident on pulses could exceed 390 W instantaneous. A 200 W chassis rating requires the specified mounting and derating. Use Rthermal ≤ (permitted case temperature − ambient)/actual average power for each resistor including interface and shared sink. At 4.70 A the 1.7x hot channel gives 60 mW on loss. For an illustrative 5 kHz, 2 µs overlap, 21 V and 4.7 A add 0.49 W switching loss. A 390 Ω gate resistor limits initial 12 V drive to 31 mA before driver impedance. A 5 V plateau gives roughly 18 mA. Even a 95 nC charge lump at that current takes about 5.3 µs. If actual total overlap is 10 µs at 5 kHz, the loss rises to 2.47 W and the thermal path must be below about 30 K/W at 50 °C. Verify TLV1805 pulse drive, rise time and dissipation under the real MOSFET load.

Two 35SVPF82M parts provide 164 µF nominal, 131.2 µF at −20% ignoring ceramics. Each has a 20 mΩ HF ESR limit and 4 A stated HF ripple rating. With roughly 4.7 A switched, ideal peak-to-peak ripple current yields at most 2.35 A RMS total at 50% duty, 1.18 A per part with equal sharing. Check lower frequency correction. Added 164 µF × 0.606 V/ms = 99 mA per branch nominal during startup. The full 175 µF at +20% draws 127 mA at nominal slew. At full 3 A external load and 6 mA bias only about 70 mA remains to the lower 3.203 A trip estimate. Do not start under full torque.

TI limits OUT to min(28 V, IN + 21 V) at cold. With IN at zero, 20.05 V highest illustrative threshold, 30 mV ESR step and 3 A charging 131.2 µF, only about 40 µs remains to reach 21 V. At 5 µs the estimate is 20.19 V before ringing. Current onset through the external resistor also depends on inductance. At 20 V, 4.935 Ω and 3 A the time is about 0.274 µs per µH. Delay, hot comparator, wiring, negative IN excursions and eFuse reverse transient must all fit the available budget. From 18 to 21 V the minimum polymer bank stores just 7.68 mJ additional energy. The actual returned energy, speed, stall current and duration are unmeasured. The example cannot certify motor operation.

## ADC protection | 05 and 11
REV through 2 x RT0603BRD0749K9L, lower RT0603BRD0710KL, GRM188R71H104KA93D 100 nF. LM4040A25IDBZR shunts to GND. RT0603BRD074K7L 4.7k limits current to U23 channel 1 then Panasonic AQY221N2S normally open contact. RT0603BRD071ML 1M pulls output down. 390 Ω LED drive from REF3V3, about 4.61–5.26 mA at 3.3 V and 1.50–1.25 V forward drop, above 3 mA operate max. REF must be the switched MCU supply and capable of this load. No signal clamp to MCU VDD.

Case | calculated static result
---|---
Normal, contact closed | Divider gain with 1.0047M load and 4.7k series gives ~2.264 V at 25.2 V, ≤2.270 V allowing ±0.1% before ADC leakage. ~227 µA from pack. Thevenin ~13.6k at pin, 9.01k at filter, fc ~177 Hz. Every 100 nA shunt leakage changes output ~0.90 mV. TI does not guarantee off-knee accuracy here. Verify calibration and ADC acquisition.
REF absent, contact open | Specified 10 nA max off leakage x 1.001M ≤10.01 mV steady, with no intentional current path to REF. Check hot leakage, contamination and MCU pin leakage.
One upper short | At 25.2 V clamp current ≈(25.2−2.5)/49.9k−250µ−2.5µ = 202 µA. At 18 V ~58 µA, below 80 µA full-temperature minimum. Upper bound near 2.520 V by monotonic shunt response, accuracy not guaranteed at low current.
Lower open | At 25.2 V clamp ~225 µA, at 18 V ~153 µA. TI section 6.8 ±19 mV +1 mV gives ~2.520 V clamp ceiling, ~2.509 V at loaded ADC. Series path limits short-to-ground current to ≤0.537 mA using clamp voltage.


U22 TLV803EA30DBZR monitors J2 pin 3. Falling threshold 3.018–3.142 V, release after 130–270 ms above hysteresis. This rail must be the actual switched MCU supply and support the LED plus supervisor and switch. U23 disconnects ADC_IN from ADC_SW ahead of the independent K1 contact. U23 permits up to 3.6 V on a signal at zero supply. Its 2 µA powered-off limit cannot alone justify a 1 MΩ pulldown. Keep K1. Check hot leakage and PCB contamination. The normal 50 nA switch leakage screen contributes about 0.69 mV through the source impedance.

The supervisor specifies 50 µs maximum falling delay at 10% overdrive and stated loading. To keep VDD above a conservative 2.52 V until disconnect, a constant fall from 3.018 V would need to be slower than about 9.96 V/ms even ignoring additional delay. BAT_ADC then decays through R45. At illustrative 100 pF, τ ≈ 100 µs and discharge from 2.52 to 0.3 V takes 213 µs. A fast unplug could inject through the MCU before that. Check actual MCU pin limits, acquisition time, supply collapse, connector sequencing, K1 release and VDD tracking with a scope. This is an improvement in sequencing, not a transient safety guarantee.
