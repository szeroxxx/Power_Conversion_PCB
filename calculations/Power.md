# 6S power conversion  /  Revision 2G design calculations

Design envelope 18.0…25.2 V at J1, 22.2 V nominal, 28 Ah, 30 A common-port BMS. Demand limited to 20 A continuous at the board. Figures are analytical budgets. They exclude harness losses and external braking heat. [Hot swap](HotSOA.md) · [Thermal](Thermal.csv) · [eFuse](eFuse.csv) · [Pin voltages](PinSweep.csv) · [Stability](Stability.csv) · [Copper](Copper.csv)

## Energy balance

Output | V | A | External W | Assumed efficiency | Loss W | Peak current basis
---|---:|---:|---:|---:|---:|---
Jetson |19|3|57|93%|4.290|3 A input cap precharged before load
Four motor bridges |18|12|216|94%|13.787|one 3.1 A start with other three ≤2.9 A each
STM32 |9|1|9|90%|1.000|1 A
BTS logic and sensor |5|3|15|89%|1.854|six simultaneous 0.5 A
NeoPixel |5|4|20|90%|2.222|4 A, enforce brightness and inrush limit externally

Sum 317 W. Budget extra 63.5 A² × 45 mΩ / 0.89 for eFuses, 0.65 W for bias including 4 × ~6.2 mA brake loads, and 0.8 W / 0.89 for output contacts and board distribution. Bus requires 344.913 W. Hot path in mΩ comprises Q1 2.72, Q2 4.08, R1 2.34025, fuse 3, holder 0.8, J1 1 and input/return copper 3. Solve I(V−IR) = Pbus.

V | A | Total loss W
---:|---:|---:
18.0|19.520|34.368
22.2|15.725|32.102
25.2|13.815|31.147

0.480 A headroom at low line. With 20 A available, losses cannot exceed 43 W. The voltage ratings are nominal converter setpoints. Allow the drops in eFuse.csv and harness budget at the load. No guarantee of exactly 19 or 5 V at a loaded remote connector. Jetson gets a separate converter and separately protected port. Any bus interruption can still reset it. Stagger motor startup, cap simultaneous demand and inhibit all motor drivers until rails settle.

## Input and interruption

J1 → F1 → Q1/U1 → D1 → R1 → Q2/U2 → C4/C5. [MAXI 0299025](https://www.littelfuse.com/assetdocs/littelfuse-datasheet-299-maxi32v?assetguid=68b8bbe8-3e51-4c7b-bbda-3c71667f75f3#page=2) 25 A, 32 V, 1 kA interrupt, 2.4 mΩ cold, 75 mV typical at rating, 2100 A²s typical melting. [Keystone 3581](https://www.keyelco.com/product.cfm/product_id/14835) 40 A. Loading 80% and 50% respectively. Reserve ≤50°C local with airflow. At 20 A allow 1.20 W fuse and 0.32 W holder. Verify time-current and ambient derating for the enclosed installation.

Assume external loop resistance ≥50 mΩ including cells, BMS and wires. Prospective symmetrical DC 504 A, interrupt margin 1.98×. Require coordinated upstream cutoff within 100 µs for a hard fault, a system requirement outside this PCB. Then ∫I²dt ≤25.4 A²s even ignoring inductive ramp. Q1/Q2/R1 deposited energy ≤69/104/59 mJ at hot on-resistances. R1 upstream of Q2 has independent Kelvin terminals. A 10 mm × 70 µm copper path with conservative K=115 A√s/mm² screens to 6480 A²s, 5 mm to 1620. Per J1 pole at 40% sharing ≤4.07 A²s compared with 12 AWG copper at ~144000 A²s. This wire comparison excludes contact constriction. At 2100 A²s, the same three parts could absorb 5.71/8.57/4.91 J. Typical melting energy excludes arcing. **F1 alone cannot establish semiconductor, narrow land or contact coordination.** Require pack-specific hard-short and lower overcurrent trip curves. U2 limits downstream bus shorts. A direct fault before Q2 relies on external protection.

[Q1 data](https://www.infineon.com/assets/row/public/documents/24/49/infineon-bsc016n06ns-datasheet-en.pdf) 60 V. Reverse battery with discharged board 25.2 V, worst opposite charged node 50.4 V, 9.6 V static headroom. Inhibit live reversal. 20 A at 2.72 mΩ gives 1.088 W. 504 A is below the 936 A cold pulse headline, which alone cannot qualify hot operation. [LM74700](https://www.ti.com/lit/ds/symlink/lm74700-q1.pdf) uses 1 µF pump capacitor. [SMCJ28A](https://www.littelfuse.com/assetdocs/littelfuse_tvs_diode_smcj_datasheet.pdf) 28 V standoff and 45.4 V at stated 33.1 A pulse leaves 14.6 V to Q1 breakdown. At 2 µH and 20 A, stored line energy 0.4 mJ, rising to 13.46 mJ at 116 A. Clamp waveform and source follow current matter. No reverse-plus-surge or indefinite TVS avalanche rating. The LM5175 recommended input maximum is 42 V. Require surge containment at the protected bus.

## Conversion stages

[LM5175](https://www.ti.com/lit/ds/symlink/lm5175.pdf) RT 133k, 200 kHz nominal (180–220), MODE 93.1k, SS 100 nF × 0.8 V / 5.65 µA ≈14.2 ms. EN 127k/10k nominal 16.66 V, upper estimate 17.58 V vs ~17.67 V loaded bus. [LM76005](https://www.ti.com/lit/ds/symlink/lm76005.pdf#page=26) internal ramp compensation, open RT and SS, 400 kHz (350–450) and 6.3 ms. EN ≈16.49 V, high-side limit 6.0…7.8 A, low-side 4.5…5.8 A. 470 nF boot. Feedback Vout=Vref(1+Rtop/10k), Vref=0.8 or 1 V. Buck ripple Vo(1−Vo/Vi)/(Lf), boost Vi(1−Vi/Vo)/(Lf), peak ≈ mean plus half ripple. Table uses nominal rail targets.

Output | Rtop kΩ | nominal V | L µH | ripple/peak A at 18, 22.2, 25.2 V | Isat A | Cin / Cout µF main
---|---:|---:|---:|---|---:|---
Jetson|227.5|19|6.8|0.70/3.76, 2.01/4.01, 3.44/4.72|21.8|30/50
Motors|215|18|4.7|unity, 3.62/13.81, 5.47/14.74|39|60/100
STM32|80.6|9.06|15|0.75/1.38, 0.89/1.45, 0.96/1.48|15.5|30/110
Logic|40.2|5.02|10|0.90/3.45, 0.97/3.48, 1.00/3.50|17.5|30/176
NeoPixel|40.2|5.02|6.8|1.33/4.66, 1.42/4.71, 1.47/4.74|21.8|30/220

At 17.67 V bus, motor mean ~13.0 A at 94%, ideal boost ripple ~0.34 A plus transition effects. At 20% low L and minimum f multiply ripple by 1.39 or 1.43. Worst LED peak ~5.05 A. Input bank RMS buck ≤I/2, highest 6 A, output bank ripple RMS ΔI/√12. LM5175 pulse shunts 10 and 3 mΩ, 53.2 mV buck valley minima 5.32 and 17.73 A, raw boost thresholds 119…221 mV before slope. Fault peaks can exceed inductor saturation. Average shunts 13 and 3.5 mΩ at 43…57 mV give 3.31…4.38 and 12.29…16.29 A before tolerance. Keep external motor limit independent of the converter. Eq. 25 slope capacitance 2 µS L/(5 Rs) gives 272/627 pF. Fit 220/470 pF for extra ramp. Four 49 nC gates at 220 kHz draw up to 43.1 mA per controller. Boot droop 49 nC/470 nF = 104 mV, 261 mV at 40% retained C. Diode average recharge ~11 mA per switching gate. Two conducting FETs at 5.6 mΩ each plus 46 ns overlap, 0.5 Vi I f t per leg, bound individual motor device at about 2.21 W for a 12 A example. Thermal.csv gives local design allowances inside the efficiency budget. Residual loss includes other commutations, capacitance, core, sense, ESR and driver losses. Local maxima are not simultaneous additive estimates.

## Stability

[96 operating points](Stability.csv) use a small-signal continuous current-loop estimate, 10% and 100% loads. s=j2πf. G=Iout/Vout. Common dynamics exp(−s/2fs)/(1+s/πfs) approximate sampling delay and an inner pole at fs/2. Multiply by the following plant and compensator.

* LM5175 uses 0.00127 × Zcomp × (0.8/Vo) × m / [5 Rs (G+sCo)], Zcomp=(R+1/sCs) parallel 1/sCp. R12/R22 1300/560 Ω, Cs 1 µF, Cp 1 nF. For boost m=Vin/Vo and for unity transition m=0.9, multiply by 1−sLG/m² for the right half plane zero. In buck m=1, omit this zero. Nominal Co 51/101 µF.
* LM76005 uses TI Eq. 22 scaling and assumed internal zero at 2.5 kHz. Model 2π × 15.46/Vo × (1+2π2500/s)/(G+sCo). Line-invariant in this approximation.
* Sweep 40%, 60%, 100% retained ceramic C and an additional motor 959.5 µF case including four brake banks. Minimum predicted PM/GM in degrees/dB for Jetson 69.21/12.41, motors 54.78/11.34, MCU 58.17/11.62, logic 55.36/10.61, LED 60.65/12.55. These estimates exclude discontinuous or skipped cycles, nonideal eFuse impedance, actual controller poles, compensator drift and high-frequency parasitics. Check both crossings by injection.

## Branch protection

[TPS259470A data](https://www.ti.com/lit/ds/symlink/tps25947.pdf#page=8). Use I=3334/R. For the lower and upper screens scale by 2970 and 3700 AΩ, or 2822 and 3833 below 1 A, ±0.35% R. Intermediate points and 45 mΩ at 4 A extrapolate TI table values. No UL recognition assumed for 707.09 Ω. NeoPixel estimated 4.186…5.251 A, 4.715 A nominal. 0.72 W and 103.6°C at 74.5 K/W. Minimum 4.95−0.18=4.77 V before connector losses. Use short heavy injection leads.

EN top 100k/49.9k/29.4k to 10k for high/9/5 V, low-voltage EN clamped at 2.5 V. OV top 150k/158k/61.9k/27.4k, then LM4040 shunt, series 8.87k, 10k bottom. Max OV pin ~1.341 V, EN ~4.155 V even in the 45.4 V control-pin sensitivity. Sweep includes ±100 nA and an assumed 2.52 V ceiling. At low shunt current knee regulation can vary. At 4.95 V EN minimum 1.249 V vs 1.223 V rising. The 0.5 V OVLO recommendation applies when operating, pins fall to zero at shutdown. Limit IN to 23 V operating, 28 V absolute. A failed converter passing the bus through is outside this protection envelope. The shunts protect control pins only.

## Motor and braking limits

Use external driver current limiting, 3.1 A for ≤10 ms including stall detection, then disable stalled channel. ITIMER 33 nF ×1.51 V/1.8 µA =27.68 ms, screened 15.3…52.7 ms. Others 2.2 nF nominal 1.85 ms. Fast trip and thermal protection override timing. Start unloaded at ~0.606 V/ms. 210 µF per branch adds ~127 mA. No powered stall endurance.

Per M1–M4, TLV1805 and LM4040 drive Q11–14. Threshold = Vref(1+68.1/10+68.1/1000)−Vdrive × 68.1/1000. Rise 19.695 V, fall 18.878 V, estimated 19.34…20.05 and 18.46…19.30 V including offset, hysteresis and drive spread. With 131.2 µF minimum, 10 mΩ combined ESR and ≤10 µs overall response at 5 A, peak 20.05+0.05+0.381=20.481 V. Motor OVLO input trip low 20.769 V. OVLO senses IN, braking occurs on OUT. Keep the source up throughout braking to satisfy OUT ≤min(23, IN+20). Prevent backdrive while unpowered.

[TE HSC2003R3J](https://www.te.com/en/product-1-1630019-9.html) external chassis mounted, 3.3 Ω ±5%. At 18.46 V and 3.465 Ω plus ≤0.10 Ω wiring and FET path, sink ≥5.17 A. At 21 V/3.135 Ω, 6.70 A, 141 W. Bound returned current at 5 A for 20 ms once per 2 s, ≤2.1 J per channel, ≤8.4 J total. On-pulse rating assumes datasheet mounting, chassis ≤2 K/W per resistor gives ~2.1 K average sink rise, assume ≥5 J/K participating mass for ≤0.42 K bulk pulse step. Winding hotspot requires pulse test. Q11–14 hot loss ≤0.123 W on. A 10 µs transition at 21 V × 6.70 A is ≤1.41 mJ rectangular, 5 kHz and 10 µs total triangular overlap gives ~3.52 W during a braking burst. Require short paired wires and characterize inductance, clamp delay, reverse blocking and pulse SOA. No continuous descent rating.

## STM32 monitor

R40/R41 49.9k each, R42 10k, C94 100 nF, U8 2.5 V, R43 4.7k, U23, K1 then R45 47k. With REF present gain=(10/109.8)×47/(47+4.7+9.089). At 18/22.2/25.2 V expect 1.267/1.563/1.774 V. Filter Thevenin ~7.73 kΩ, 206 Hz. DC pin source ~10.66 kΩ. For a 100 pF pin and wiring budget allow ≥10 µs acquisition (9.01 time constants to 0.5 LSB at 12 bits), ≥8 ms after a full filter step, calibrate actual gain. Specify switched VDD=VDDA=REF3V3. Pin target 0…VDDA, absolute screen −0.3…VDD+0.3 V using [STM32G474](https://www.st.com/resource/en/datasheet/stm32g474ce.pdf). Confirm selected ADC pin type.

One upper short at 25.2 V gives ~157 µA shunt current. Lower open gives ~179 µA. At 18 V with one short the divider itself gives ~2.59 V before clamping. Assume monotonic shunt ≤2.52 V at low knee current. Loaded pin ≤2.30 V including resistor spread, pin short current ≤0.539 mA. At REF absent K1 10 nA ×47k <0.48 mV. U22 trips 3.018…3.142 V. Require a monotonic fall ≤1 V/ms and ≤100 pF line. By 10% overdrive and 50 µs plus 5 µs switch allowance, REF ≥2.66 V. After opening, τ ≤4.71 µs, below 0.3 V within 10 µs. Even 2 µA U23 leakage ×47k gives ~94 mV. No positive injection predicted under those assumptions. Faster removal, broken ground, external bias, shunt failure or signal-before-ground connection require separate system controls. No clamp backfeed into MCU supply intended.
