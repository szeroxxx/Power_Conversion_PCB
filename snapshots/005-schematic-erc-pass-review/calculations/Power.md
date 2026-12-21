# Power and thermal review | Engineering draft
The owner targets in ../docs/Locked.txt govern. All values below are for design review. No measurements, validated control-loop model or board thermal solution yet. TI source PDFs are in ../docs/reference. The rail targets describe converter outputs. Connector voltages include additional drop.

## Simultaneous loading
Rail | A | W | assumed conversion efficiency | converter heat W
---|---:|---:|---:|---:
Jetson |3|57|93%|4.29
Motors |12|216|94%|13.79
STM32 |1|9|90%|1.00
Logic |3|15|89%|1.85
LED |5|25|90%|2.78
Total ||322||23.71

Efficiency figures are planning sensitivities, inclusive of power-stage magnetics and shunts. Add branch switch heat at 45 milliohms times sum I² = 3.26 W, referred back through 89% for a conservative allowance. Bus demand 349.38 W. Solve I(V - IR) = P with R = 2 x 1.6 + 2.273 = 5.473 milliohms at reference conditions. Fuse, contacts, wiring, quiescent load and hot resistance increase actual input. This is a target-power screen, not guaranteed at the terminals.

Pack V | ideal A | estimated A | input W | loss W | margin to nominal 22 A
---|---:|---:|---:|---:|---:
18.0|17.89|19.53|351.46|29.46|2.47 A
22.2|14.50|15.80|350.74|28.74|6.20 A
25.2|12.78|13.91|350.43|28.43|8.09 A

At 18 V the end-to-end efficiency floor at 22 A is 81.31%. Four nominal motor trips permit 14 A vs 12 A rated. A 2 A increase adds 36 W before losses. No startup, regeneration or stall allowance is established. Do not rely on the BMS for branch isolation. Jetson priority needs validated load shedding or hold-up. A shared upstream trip drops all outputs.

## Input | LM74700-Q1 sections 5 and 10, TPS2491 sections 6 and 8
Q1 source at FUSED, drain at REV, controller ANODE and EN at source, CATHODE at drain. Charge pump across VCAP to ANODE, 100 nF nominal minimum, confirm effective capacitance at 13 V and use larger value if derated. 10 x 6.5 nF maximum Ciss = 65 nF. Q2 drain SENSE, source BUS. Each input FET at 22 A dissipates 0.774 W at 1.6 milliohms, excluding heat-induced resistance rise.

2.5 || 25 milliohms = 2.273 milliohms. Sense drop 50 mV at 22 A, 1.10 W total split 1.0 and 0.1 W. Kelvin connections required. 45–55 mV and ±1% give 19.60–24.44 A. To enforce a hard 22 A maximum requires at least 2.525 milliohms nominal, which can trip at 17.64 A. No fixed shunt can guarantee both objectives at estimated low-line demand. 25 A fuse at 22 A is 88% loaded. Check ambient derating, fuse time-current and interrupt rating versus actual pack fault and harness I²t. A 30 A BMS reference does not establish these. Holder library specifies up to 1.5 mm board thickness. Resolve before stackup.

TPS2491 UVLO 115k/10k x 1.35 V with unity term = 16.88 V rising, 15.63 V falling. This is transient headroom, not pack cutoff. PROG = 4 x 10/92.5 = 0.432 V, nominal PLIM = 10 x ILIM x VPROG = 95.1 W. TIMER 100 nF x 4 V / 25 µA = 16 ms, 11.47–27.33 ms by IC limits before capacitor tolerance. Input capacitors after Q2 total 940 + 20 + 30 + 60 + 90 + 0.3 = 1140.3 µF nominal. At 25.2 V energy 0.362 J, initial current 3.77 A. Constant-power then constant-current ideal ramp to 25.2 V takes C(V² - Vx²)/(2P) + C Vx/I = 3.92 ms with Vx = P/I. Assumes converters off. EN dividers do not enforce PG sequencing. Shorted BUS can demand 95 W for 27.33 ms (~2.60 J) and repeat on retry. Hot-case linear SOA at 25.2 V and at intermediate VDS, power tolerance, retry and active startup are UNPROVEN. Do not energize.

SMCJ30A stand-off 30 V, breakdown 33.3–36.8 V, clamp 48.4 V at 31 A. A conducting hot-swap switch can pass a surge beyond both 35 V bulk and 42 V LM5175 operating limits. Fuse cannot guarantee surge removal. Assess TI LM5069MM-2/NOPB in place of TPS2491 for independent OVLO disconnect with new shunt, timing and SOA analysis. Verify propagation overshoot, input damping and reverse transients before approval. Replacement not installed.

## Conversion
LM5175 sections 7–9, equations 24–27. RT 133k sets 200 kHz (180–220). MODE 93.1k CCM hiccup. UVLO 127k/10k gives about 16.66 V rising including 1.5 µA sink. SS 100 nF x 0.8 V / 5 µA = 16 ms. Dual external Schottky bootstraps, 470 nF each. Validate gate charge and VCC droop in transition. FB = 0.788–0.812 V. LM76005 sections 6–8, RT open 400 kHz (350–450), SS open 6.3 ms typical, EN 130k/10k sets 16.86 V nominal. PWM FB 0.987–1.017 V. All lower FB resistors 10k. Bounds include ±0.1% resistors, exclude ripple, bias and wiring.

Rail | upper kΩ | regulated V range | L µH | ripple A pp at 25.2 V | peak A | peak A at min frequency and -20% L | Isat A | nominal input/output µF main ceramics
---|---|---|---|---|---|---|---|---
19|226+1.5|18.68–19.32|6.8|3.44|4.72|5.39|21.8|30/50
18|215|17.70–18.30|4.7|5.47|14.74|15.80|39|60/100
9|80.6|8.93–9.23|15|0.96|1.48|1.69|15.5|30/50
5 logic|40.2|4.95–5.11|10|1.00|3.50|3.72|17.5|30/80
5 LED|40.2|4.95–5.11|6.8|1.47|5.74|6.05|21.8|30/100

Buck ripple = Vo(1-Vo/Vi)/(Lf), peak = load + ripple/2. At 18 V Jetson pure boost screen gives 3.41 A average plus 0.35 A half ripple. Transition modulation near unity needs simulation on both bridges. LED corner touches LM76005 minimum 6 A short-circuit threshold. Check low-side valley limit too. Candidate XAL1010-103MED reduces worst ripple to 1.43 A pp but raises valley current. No substitution. Evaluate high and low line and DC bias before changing.

LM5175 pulse shunts 10/3 milliohms. Buck valley minima 53.2 mV/R = 5.32/17.73 A. Boost raw peak minima 119 mV/R = 11.9/39.67 A before slope. Upper raw bounds 221 mV/R = 22.1/73.7 A exceed saturation screens. Average output shunts 13 and 7||7 milliohms yield nominal 3.85/14.29 A and 43–57 mV range 3.31–4.38/12.29–16.29 A before shunt tolerance. Dissipation 0.117/0.504 W at rated output. No guaranteed 12 A motor hard cap. Eq 25 C = 2 µS L/(5 Rs) gives 272/627 pF. Trial 220/470 pF increases ramp. COMP 10k series 10 nF with 100 pF parallel gives zero 1.59 kHz, pole ~161 kHz. Trial only. Verify crossover, phase/gain margin, COMP range, startup and load steps with effective capacitance before freeze.

Infineon 60 V SuperSO8 devices. Two conducting switches estimate 2R(I²+ΔI²/12) = 0.056/0.469 W. One hard switching leg overlap 0.5 Vi I (tr+tf) f at 46/18 ns yields 0.348/0.544 W. At illustrative 50 K/W for one hot device taking half conduction and all overlap, rise 19/39 K. Datasheet timing at different gate drive and test current does not bound actual switching. Include Coss, reverse recovery, both switching legs, gate charge, thermal coupling and Rds at actual gate voltage before signoff. LM76005 29.6 K/W applied to whole stage loss gives illustrative rises 30/55/82 K. LED case permits only ~43°C ambient to 125°C in that model. PCB dependent.

Capacitors at 25.2 V use 72% of 35 V and 50.4% of 50 V rating. Voltage rating is not effective capacitance. Verify Murata bias curves, ripple and temperature. Buck input RMS I sqrt(D(1-D)) bounded by half load, respectively 1.5/6/0.5/1.5/2.5 A. Output triangle RMS ΔI/√12 gives 0.99/1.58/0.28/0.29/0.42 A nominal. Establish current sharing, ESR heat and bulk ripple under simultaneous switching. Motor SMBJ20A is a provisional pulse device, no sustained braking sink. Reverse-blocking switches may trap regenerative energy.

## TPS259470L sections 5–7
ILM = 3334/R. OVLO = 1.20(1+Rtop/10k). All branches 3.3 nF dVdt ~0.606 V/ms and 2.2 nF ITIMER ~1.85 ms (1.13–3.19 ms excluding cap tolerance). FLT open drain to individual test pad requires external pull-up within rating. AUXOFF intentionally open. This variant lacks PG. 45 milliohms screening and 41.7–74.5 K/W board cases below.

Load | ILM Ω | nominal trip A | upper OV kΩ | OV V | ramp ms | heat W each | rise K
---|---:|---:|---:|---:|---:|---:|---:
Jetson|1050|3.175|158|20.16|31.4|0.405|17–30
Motor|953|3.498|150|19.20|29.7|0.405|17–30
STM32|2800|1.191|71.5|9.78|14.9|0.045|2–3
Logic|6650|0.501|36.5|5.58|8.25|0.0113|0.47–0.84
LED|665|5.014|36.5|5.58|8.25|1.125|47–84

At 6.65k TI specifies 0.425–0.575 A. Nominal trip is not a guaranteed load. LED drop up to 0.225 V by screening, giving 4.72 V before cable at low FB. Validate LED limits and thermal response. OVLO rising 1.183–1.223 V, falling 1.09 typical. A converter short can present 25.2 V above 23 V recommended eFuse input. Test fault clearing, off-state reverse differential and cross-rail survival. No approval for live faults.

## ADC
Sense REV after reverse FET and before current shunt. Vadc = REV/11 = 1.636, 2.018, 2.291 V. At ±1% maximum 2.333 V. Divider current 229 µA, top power 5.25 mW. 9.091k Thevenin, 10.091k DC including series resistor. 100 nF at divider gives 0.909 ms and 175 Hz. Check acquisition against actual ADC sampling capacitance. BAT54S pin 1 GND, 2 reference, 3 signal. REF grounded can inject about (2.291-0.3)/10.091k = 197 µA. Floating REF can charge and back-power the MCU. A shorted upper resistor can force ~21.6 mA through 1k and dissipate ~0.47 W there. Clamp alone cannot guarantee pin safety. Require independent fault impedance, reference supervision and powered-off isolation before connection.

