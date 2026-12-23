# Q2 • Revision 2F hot safe operating area

**Decision — hold layout.** The replacement is conditionally viable. Its hot fault margin has not been demonstrated for this assembly. This calculation bounds the case temperature needed to support the selected controller settings. No temperature, switching waveform or pulse duration in this analysis is a bench measurement.

[Graph](../reports/Q2_Hot_SOA.pdf) · [1,784-point sweep](SOA_sweep.csv) · [TI SLPS540C, Figure 4-10](https://www.ti.com/lit/ds/symlink/csd19536ktt.pdf#page=6) · [TI SNVS452G, §§9.2.1.2.3–5](https://www.ti.com/lit/ds/symlink/lm5069.pdf#page=20)

## Electrical and mechanical mapping

TI CSD19536KTT, 100 V, ±20 V gate, maximum 2.4 mΩ at 10 V and 25 °C, 175 °C absolute junction ceiling, θJC maximum 0.4 K/W. U2 drive spans 11.4–12.6 V above OUT in steady regulation. Measure gate overshoot and negative ringing. Pin 1 gate goes to HS_GATE, pin 2 drain goes to PASS_D, pin 3 source goes to VBUS_PROT. The mechanical exposed metal marked 4 in KTT0002A represents the drain tab. The footprint uses electrical number 2 there. No separate centre lead is soldered.

[TI KTT0002A](https://www.ti.com/lit/ds/symlink/csd19536ktt.pdf#page=13) drawing 4222117/D, pp. 13–15. Review land has 3.82 × 1.05 mm gate/source pads at y = ±2.54 mm. The tab pad is 7.48 × 8.55 mm. Lead and tab centres are 10.30 mm apart. The 6 × 7 tab apertures, 0.97 × 0.95 mm on 1.17 × 1.15 mm pitch, provide about 60.5% coverage for the example 0.125 mm stencil. Body height 4.7 mm maximum. Validate mask expansion, paste process, thermal attachment and the live drain clearance. No board layout or stencil file has been released.

## Fault calculation

[TI equation 9](https://www.ti.com/lit/ds/symlink/lm5069.pdf#page=20) gives P in W = (23200/130000 + 0.00118 VDS) / 0.00230. Take the lesser of 23.913 A or P / VDS. The 25.2 V case draws 3.592 A, giving 90.52 W and 8.26 mV at the shunt. R6 has remained 23.2 kΩ. C3 has remained 330 nF. Nominal timeout is C3 × 4 V / 85 µA = 15.53 ms. The 3.76–4.16 V, 51–120 µA and ±10% capacitance limits yield 9.31–29.61 ms before capacitor bias, aging and temperature. Include the gate-shutdown tail separately.

The datasheet has no 30 ms curve. Use the DC curve as a conservative lower bound for a single pulse at fixed case temperature. No credit is taken for cooling during the fault. The 10 ms curve would be optimistic. The chart is digitized from the red polyline on PDF page 6, using the log grid 0.1–1000 V and 0.1–1000 A. At 25.2 V the DC estimate is 7.40 A at a 25 °C case. Chart values are approximate, not additional guaranteed specifications.

Following [TI equation 19 and the 1.3× recommendation](https://www.ti.com/lit/ds/symlink/lm5069.pdf#page=21), I_bound(TC) = I_DC25 × (175 − TC) / 150. At fixed VDS this is also a power ratio. The conservative case limit for 1.3× nominal demand is 175 − 150 × 1.3 × I_req / I_DC25.

VDS | Demand | 25 °C DC | 85 °C bound | Ratio at 85 °C | Case limit for 1.3×
---|---:|---:|---:|---:|---:
18 V | 4.82 A | 12.55 A | 7.53 A | 1.56 | about 100 °C
22.2 V | 4.01 A | 9.03 A | 5.42 A | 1.35 | about 88 °C
25.2 V | 3.59 A | 7.40 A | 4.44 A | 1.24 | about 80 °C
28.13 V | 3.27 A | 6.23 A | 3.74 A | 1.14 | about 73 °C

28.13 V is an OVLO sensitivity outside the normal pack range. The 45.4 V TVS data point in the CSV is a separate transient sensitivity. The full fault time at that voltage is not a claimed event. Confirm actual surge voltage, pulse length and shutdown trajectory. The normal VDS sweep covers 3.2–25.2 V in 0.1 V steps, including the entry to current limiting. Below 3.2 V the nominal current is limited and the DC allowable current increases as VDS falls. The full-charge end is limiting. At an illustrative 75 °C, the estimate is 4.93 A, or 1.37× nominal. An 85 °C example misses the screening target. Neither is an actual case-temperature limit from the enclosure.

The controller's 19/25/31 mV power-limit accuracy test uses 48 V and 150 kΩ. The 1.24 multiplier is a stress example, not a guaranteed tolerance at this setting. Including 0.1% high R6 and R1 low by 1% plus 0.75% thermal excursion gives about 4.54 A for this example. Do not simultaneously claim the 1.3× design margin as an independent tolerance measurement. Full power-limit accuracy, current spikes, case heating and retry effects need confirmation.

## Start, shutdown and repeated faults

- Stored energy into 1368.4 µF at 25.2 V is 0.435 J. Conservative constant nominal 77.59 W gives 5.69 ms unloaded ramp. The 0.76× power sensitivity gives 7.44 ms, leaving 1.87 ms to the calculated minimum timer, before DC bias. The nominal timeout covers 1.5× the nominal ramp. The two unfavorable cases combined do not show that margin. Verify actual effective C3, PGD release, controller load and gate waveforms.
- Gate charge is 118 nC typical, 153 nC maximum at TI's 10 V, 50 V and 100 A test point. With 10 µA source the full test charge would take 15.3 ms. Prior to conduction the fault timer is not necessarily charging. Do not simply add this to the computed ramp. At 1.75 mA sink, discharging that test charge takes about 87 µs. The breaker has a faster 45 mA minimum pulldown under its specified test, giving a 3.4 µs charge estimate. Neither figure guarantees turnoff time at actual bias. Check the first spike, lead inductance, cable energy, gate and drain voltages, and the controller response together.
- Nominal short energy is 1.41 J. The long timer increases it to 2.68 J, or 3.32 J in the 1.24× power example. At 112.25 W the junction-to-case rise bound at fixed case using 0.4 K/W is 44.9 K. This cannot establish linear SOA or long-term case temperature by itself.
- [LM5069-2 restart sequence](https://www.ti.com/lit/ds/symlink/lm5069.pdf#page=15) has seven cycles between VH and VL, then discharge to about 0.3 V. Delay = C × [7(VH − VL)(1/Ichg + 1/Idis) + (VH − 0.3)/Idis]. Nominal delay 3.10 s and duty 0.498% give about 0.45 W fault average. Sweeping VH, VL and charge/sink limits independently with the final threshold held at 0.3 V gives up to about 1.25% duty, or 1.40 W at 112.25 W. This excludes turnoff tails and is a sensitivity study. Confirm the pre-pulse case temperature at thermal equilibrium under recurring faults.

## Thermal acceptance

Q2 at 20 A and 1.7 × 2.4 mΩ dissipates 1.63 W. At an illustrative 50 °C local ambient and proposed case target of 75 °C, allowable effective case-to-air resistance is about 15.3 K/W. At 18 V full load, Q2 dissipates 1.55 W and allows about 16.2 K/W. At 25.2 V full load it dissipates 0.775 W and allows about 32 K/W. Heat from Q1, R1, converters and the enclosure consumes part of this budget. TI's 62 K/W junction-to-ambient reference alone cannot prove it. The 1.7 multiplier is an engineering sensitivity, not a guaranteed hot resistance. The preferred remedy is an electrically isolated thermal path from the live drain to a heat spreader with validated cooling, or a separately qualified pass stage. Never short the tab to a grounded heatsink.

**Required evidence before signoff** includes the maximum local temperature, casing and cooling path, temperature under worst continuous load before a fault, startup into the maximum input bank, steady retry heating and simultaneous VDS, VGS, ID and TIMER captures or equivalent validated manufacturer design data. Verify every point against its matching pulse duration and starting temperature. Do not use a battery short to obtain this evidence.

