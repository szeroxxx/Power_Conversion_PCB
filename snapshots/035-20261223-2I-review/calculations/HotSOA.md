# 2I • Input disconnect and hot SOA

Use the electrical limits in [LM5069 pp. 5–6, 20](https://www.ti.com/lit/ds/symlink/lm5069.pdf), [LT6108-1 pp. 2–5](https://www.analog.com/media/en/technical-documentation/data-sheets/610812fa.pdf), [R1 manufacturer's table](https://www.bourns.com/docs/product-datasheets/csi2h-2512.pdf) and [CSD19536KTT Figure 4-10](https://www.ti.com/lit/ds/symlink/csd19536ktt.pdf). Screens use an assumed ±1.75% R1 including ±1% initial plus 75 ppm/K over 100 K, ±0.35% thin film, no aging. Bourns alloy data alone cannot bound Kelvin pickup over temperature. R1 has two solder lands. Copper-only terminals 3/4 tie to 1/2 inside the footprint. There is no missing pair of soldered leads.

## Current

2H R1 and U2 pins 2/1 alone gave 48.5/55/61.5 mV divided by 2.30 mΩ, with tolerance 20.72/23.91/27.22 A. Even ideal R would need ≤2.425 mΩ at the low threshold and ≥2.46 mΩ at the high threshold to span 20–25 A. A single shunt adjustment cannot close both limits.

2I U53.8 and .1 receive R1.3 and .4 via matched R172/R173. U53.5/.6 and R174 set the comparator voltage, .3 pulls U2.3 UV low, .2/.7 remain powered from BAT_REV. C166 is bypass. Latching until power removal prevents intentional repetitive heating. Trip nominal 0.400×200/(1580×0.00230) = 22.014 A. With s=±1 calculate

    I = [(0.400+s×0.008) × (200/1580) × (1+s×0.0035)/(1−s×0.0035)
         /(1−s×0.003) + s×0.00055] / [0.00230×(1−s×0.0175)]

Screen 20.757–23.328 A. Allowance 550 µV covers 450 µV offset and 350 nA×200 Ω plus small bias mismatch. Check actual drift, tap error, measured common-mode rejection and power-on state. At 25.2 V the pull-up is below 472 µA, compared with 220 mV low at 500 µA. Typical comparator delay near 3 µs plus U2 UV delay about 11 µs and gate discharge must be measured. This is an overload trip, not an instantaneous current clamp. U2 remains independent. The lower of both thresholds leaves only 0.72 A above 20 A. The BMS/fuse sequence is unverified.

## Power and time

R6 on U2.7 changed 13.7k → 12.7k. Invert TI Eq. 9. The regulated sense voltage is R6/(130000 VDS) + 0.00118 V. At 25.2 V nominal 5.057 mV, close to the 5 mV design floor. It drops below 5 mV above approximately 25.57 V. Do not treat the extrapolation into OV as a guarantee. The datasheet specifies 19/25/31 mV at 48 V with 150k. Apply 0.76 and 1.24 factors as sensitivity at our operating point. Require vendor characterization or measured bound. 

    Imax = min(0.0615, 1.24 × (12700×1.0035/(130000×VDS) + 0.00118)) / 0.00225975
    at 25.2 V = 2.782 A, 70.11 W, required after 30% margin = 3.617 A
    at 18.0 V = 3.64 A approximately

C3 on TIMER pin 6 assumed 0.75–1.10 µF, fault duration = CV/I. 0.75 µF×3.76/120 µA = 23.50 ms, 1.1 µF×4.16/51 µA = 89.73 ms plus gate delay. Initial insertion about 0.35–1.53 s using 3–8 µA, separate from fault timing. At 70.11 W max timer energy ≈6.30 J. U2 is the −1 latch version. No auto-cycle permitted after trip.

C4/5 plus 20×10 µF and 3×100 nF total 1140.3 µF nominal. Estimated low 752+0.4×200.3 = 832.1 µF, high 1128+1.1×200.3 = 1348.3 µF. At 25.2 V, Q = 33.98 mC, E = 0.428 J. Min constant-power term = 0.76×12700×0.9965/(130000×0.00234025) = 31.62 W. C(V²+(P/Ilim)²)/(2P) at 20.72 A ≈13.59 ms unloaded, below 23.50 ms. Ig, Qg, pre-load and converter inrush after PGD are additional. If assumed C3 falls below 0.434 µF this comparison fails. Verify DC bias and ramp with five converters installed.

## SOA evidence and remaining gap

[SOA_sweep.csv](SOA_sweep.csv) interpolates the DC polyline, log/log, in the TI PDF. Chart coordinates x=98.9417…284.5071 map 0.1…1000 V. y=78.7935…210.5937 map 1000…0.1 A. The final segment runs from (185.6966,121.5165) to (238.1053,179.9576). At 25.2 V read 7.400 A at 25 °C. Use the [TI hot-SOA method](https://www.ti.com/lit/ta/sszt750/sszt750.pdf) as a screening approximation, multiply by (175−Tcase)/150. At 75/85/96 °C, margin 1.773/1.596/1.401× against 2.782 A. Worst regulated ratio over 1–25.2 V at 85 °C = 1.596×. Below 1 V device conduction and resistive load dominate. At 28.4 V, 85 °C ratio 1.448×, 96 °C ratio 1.271× and the controller extrapolation is unsupported. At 45.4 V DC margin is only 0.962× at 85 °C. This is a transient condition. An unbounded surge fails review.

Fast breaker corner 130 mV/2.25975 mΩ = 57.53 A at threshold. Delay up to 1.2 µs specified for 150 mV step with no gate load, with a slower current loop of order 45 µs. The 100 µs curve at 25.2 V reads above 300 A at 25 °C, or above 180 A using the same derating at 85 °C. A rectangular 57.53 A, 25.2 V, 100 µs example would dissipate 0.145 J and needs 74.8 A SOA. The threshold is not a ceiling on the inductive overshoot. Verify VDS(t), ID(t), transient thermal impedance, actual clearing and recovery before accepting any hot short. Do not reuse the 2H 3.59 A estimate as evidence.

## Thermal limits

[Thermal.csv](Thermal.csv) lists per-device sensitivities. These are assumptions for 50 °C air at 200 LFM, an added 5 K neighbour penalty, an intermediate resistance case and still air. The intermediate column interpolates resistance, not fan speed. T = Ta + Pθ. None is a measured board θJA.

* Q2 400×2.4 mΩ×1.7 = 1.632 W. [Boyd HS1](https://info.boydcorp.com/hubfs/Thermal/Air-Cooling/Boyd-Board-Level-Heatsinks-Catalog.pdf) use 10 K/W forced, 18 natural plus assumed 4.5 interface/spreading. Case 73.66 °C isolated, 78.66 °C including neighbours, 81.03 °C with another 10% loss, 95.39 °C stressed without air. Add up to 0.4 K/W junction-to-case for dissipation. Stressed forced margin to the 75 °C target is −6.03 K. The modeled 85 °C SOA has margin, but contact, live drain tab and sink mounting need verification. To meet 75 °C require combined path ≤11.14 K/W at 55 °C.
* Q1 1.088 W at assumed hot resistance. [Q7–10](https://www.infineon.com/assets/row/public/documents/24/49/infineon-bsc028n06ns-datasheet-en.pdf) screen each hardest switch using I²×2.8 mΩ×1.7 + 0.5×25.2×I×30 ns×220 kHz + 0.22 W parasitic allowance. Actual VCC drive differs from 10 V, switching and body diode loss are unverified. The 2.22 W envelope exceeds the 125 °C goal at 34 K/W. Need ≤31.5 K/W. L2 0.978 W calculated hot winding + 0.6 W assumed core, 99.2 °C forced. Confirm full load and PWM.
* U5–7 screen I²×(150D+85(1−D)) mΩ + 0.5×25.2×I×20 ns×450 kHz + 0.12 W. U7 requires ≤27.5 K/W for 115 °C design goal versus assumed 31. U11 16×45 mΩ = 0.72 W, estimated 104 °C, 127 °C still air exceeds recommended operation. RON at hot 4 A requires evidence. F1 estimate 99.8 °C with adjacent heat. To stay below the proposed 85 °C limit at 1.40 W require ≤21.4 K/W. Contact losses and fuse-life requirements are independent.
* Require validated directed cooling to these ceilings and a fail-safe loss-of-flow inhibit before power operation. No fan interlock is implemented here. No lifetime or safe continuous temperature claim.

