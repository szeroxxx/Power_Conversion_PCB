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

@@limits@@

Allow 2.323 mΩ × 1.0075 for an additional illustrative 100 K shunt excursion. Minimum becomes 20.72 A. Maximum at the opposite resistance corner is 27.21 A. R1 losses with 2.323 mΩ at 19.47 / 23.91 / 27.01 A are 0.88 / 1.33 / 1.70 W. A 57.1 A pulse lasting 100 µs deposits 0.76 mJ in R1. Actual pulse duration, current and repeat rate must be bounded. The Vishay 30099 land dimensions for the 2.30 mΩ range give 2.95 mm pad width, 4.52 mm inner gap, 1.68 mm sense length, 0.61 mm split and 9.91 mm total. The local part uses those dimensions.

F1 is 0ATO025.V, 25 A 32 V. The 178.6165.0001 FLR holder is rated 30 A / 32 V. About 78% utilization at 19.47 A is conditional on temperature. The [related ATOF table](https://origin-savvis.littelfuse.com/~/media/automotive/datasheets/fuses/passenger-car-and-commercial-vehicle/blade-fuses/littelfuse_atof_datasheet.pdf#page=2) lists 23 A at 20 °C and 19 A at 65 °C for 25 A. This is a warning for the locked ATO variant, not a substitute qualification curve. Do not increase F1 to 30 A without re-coordinating the pack, wiring, connector and holder. A 27 A overload is only 108% of nameplate. The BMS reference alone cannot establish interruption or protection. Every 1 mΩ contact costs 0.38 W at 19.47 A. Obtain exact fuse curves and pack prospective short current before energizing.

U2 RPWR = 24.9 kΩ. TI equation 9 gives P ≈ (24900/130000 + 0.00118 Vds)/0.0023 = 96.2 W at 25.2 V. TIMER 330 nF × 4 / 85 µA = 15.53 ms, 9.31–29.61 ms with IC limits and ±10% C before bias. Total input C approximately 1140.3 µF, screen at 1368.4 µF. At 25.2 V this stores 0.435 J. With P = 83.3 W and Vx = P/I, unloaded rise C(V² − Vx²)/(2P) + C Vx/I ≈ 5.32 ms. A sensitivity run at 0.76 times power takes about 6.96 ms. That factor comes from the 19/25 mV data point at a different resistor and VDS. It is not a guaranteed tolerance here. Gate charge, capacitor bias, pre-bias and converter turn-on must be measured. At 96.2 W a short deposits 1.49 J nominal, 2.85 J on the long timer, or 3.53 J at 1.24 times nominal power. Automatic retry repeats that stress.

Q2 figure 4-10 single-pulse screen at 25 °C case uses the lower DC curve, roughly 7–8 A at 25 V and 4 A at 45 V. Required current at 25.2 V is 3.82 A nominal, 4.74 A in the 1.24 sensitivity case. A rough linear factor (175−85)/150 = 0.60 reduces the DC readout to 4.2–4.8 A at 85 °C case. There is no demonstrated hot margin at that corner. The 10 ms trace cannot be used as a 30 ms guarantee. At 4 V and 27 A the device sees 108 W. The 45.4 V surge on a charged 25.2 V bus can initially impose 20.2 V × 24 A × 11 µs = 5.33 mJ before gate discharge under an assumed current cap. Actual current may exceed that. TI lists 0.4 K/W maximum junction to case. The 119 W pulse would add at most about 48 K for a fixed case in a lumped model. Localized linear-mode heating and case temperature accumulation still require hot SOA testing. Do not use avalanche energy as linear-mode permission.

U2 PGD releases at SENSE minus OUT of 0.67–1.85 V on a falling differential. D6–D10 hold enables low before release. Worst normal static sink estimate at 25.2 V is 25.2/100k + 5 × 25.2/127k + 6 µA = 1.25 mA versus the 2 mA VOL test. At 25 °C the diode screen gives 0.15 + 0.41 = 0.56 V, and an extra ≤0.30 V at R124. Both are below the operating thresholds. Check hot reverse leakage, cold VF, a retained charge restart and the brief overload during shutdown. This interlock does not prove the pass MOSFET has fully enhanced.

R8/R18 use 127k / 10k. The standby source current comes out of EN. Estimated LM5175 turn-on = 1.23 × 13.7 − 1.5 µA × 127k = 16.66 V. At 1.29 V, 1 µA and ±0.1%, about 17.58 V. R28/R32/R36 now use 127k / 10k, nominal LM76005 turn-on 16.49 V, high corner about 17.18 V with 200 nA. At low line and 16.82 mΩ the bus is about 17.67 V. Verify marginal startup at high resistor drift. C151 nominal motor time constant 9.27 ms. With EN initially 0.6 V and final 1.33 / 1.85 V, time to 1.23 V is about 18.6 / 6.5 ms. Delay varies with bias, diode conduction, bus ramp and threshold. Other rails can start together.


