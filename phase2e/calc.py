from pathlib import Path
base=Path('../snapshots/013-20261221-231717-before-2E')
def orig(n):return (base/n).read_text(encoding='utf-8-sig')
def save(n,v):Path(n).write_text(v,encoding='utf-8')
s=orig('calculations/Power.md').replace('Revision 2D','Revision 2E')
def part(a,b):return s[s.index(a):s.index(b)]
s2=s[:s.index('Solve I =')]+"""**STOP. Q2 is DNP. The following represents a hypothetical populated circuit for stress analysis only. With Q2 absent there is no normal path to VBUS_PROT. Do not bypass it.**

Solve I = 2P / (V + sqrt(V² − 4RP)). Cold channels and shunt alone give 1.6 + 1.6 + 2.30 = 5.50 mΩ. Adding an illustrative 2.39 mΩ cold fuse gives 7.89 mΩ before connections. Hot sensitivity uses 1.7 × (1.6 + 1.6) + 2.323 + 7.70 = 15.463 mΩ including an assumed total fuse, cable, copper and contact allowance of 7.70 mΩ. The last case adds a further 10 mΩ to test sensitivity. These are design scenarios, with no measured thermal or wiring data.

Pack V | A at 5.50 mΩ | A at 7.89 mΩ | A at 15.463 mΩ | system loss W at 15.463 mΩ | A at 25.463 mΩ
---|---:|---:|---:|---:|---:
18.0 |19.225|19.275|19.436|32.85|19.658
22.2 |15.556|15.582|15.667|30.81|15.782
25.2 |13.692|13.710|13.767|29.94|13.845

At 18 V and 20 A the pack delivers 360 W. To deliver 317 W the minimum end-to-end efficiency is 88.06%. The assumed hot input case gives 90.61% and 0.564 A current headroom. At 20.878 A the hot path allows about 369.1 W at the BUS. Four simultaneous 3.6 A motor loads alone use 259.2 W. With 101 W for other loads and conversion losses this exceeds the low-line budget. Stagger starts or provide validated current control. No guaranteed Jetson ride-through on shared faults.

"""+part('At an illustrative local','Q1 at 19.47')+"""Q1 and hypothetical Q2, each at 19.436 A |1.03 W|72.99|R = 2.72 mΩ per channel. Verify available drive and board heat spreading
Each at 23.91 / 27.01 A |1.56 / 1.98 W|48.2 / 37.8|Fully enhanced only. Linear operation is assessed separately
"""+part('U5 / U6 / U7 |','For the 16.82')+"""A 15 K rise at 32.85 W would require below 0.457 K/W to room if the full loss were inside the enclosure. Keep the four brake resistors outside this heat budget. Temperature rise depends on copper, interfaces, airflow and loss distribution.

## 01 and 11 | Input and start sequence

J1.2 is the intended positive lead only. F1 feeds Q1 source. U1 ANODE and EN on the fused side, CATHODE on BAT_REV. Confirm C1 above 100 nF under bias and gate differential within controller limits. U2 VIN pin 2 senses R1 pad 3 and SENSE pin 1 senses pad 4. R1 has two physical ends with dedicated Kelvin takeoffs in the review footprint. Check effective resistance at these points by four-wire measurement.

[Bourns CSI2H-2512K-2L30F](https://www.bourns.com/docs/product-datasheets/csi2h-2512.pdf) is 2.30 mΩ ±1%, 5 W subject to terminal temperature and mounting. U2 slow limit = 55 mV / 2.30 mΩ = 23.913 A. Corners 48.5 mV / 2.323 mΩ and 61.5 mV / 2.277 mΩ give 20.878–27.009 A. A further ±75 ppm/K × 100 K sensitivity extends this to 20.72–27.21 A. The 80–130 mV breaker implies 34.4–57.1 A before delay. At 2.323 mΩ, dissipation for 20 / 23.91 / 27.01 A is 0.93 / 1.33 / 1.70 W. 57.1 A × 100 µs represents 0.76 mJ. Check pulse overload, repetitive energy and terminal temperature.

"""+part('UVLO independent','Allow 2.323')+"""F1 is [0299025.ZXNV](https://www.mouser.in/en/ProductDetail/Littelfuse/0299025.ZXNV?qs=rkYlxpo0zrE2w85Lw%2Fgu1g%3D%3D) 25 A MAXI 32 VDC in [Keystone 3581](https://www.keyelco.com/product.cfm/product_id/14835) 40 A through-hole holder. Verify the series interrupt rating against the available pack short current. Voltage margin 6.8 V at maximum charge. At 20 A the fuse runs at 80% and the holder at 50% of nameplate. A 27 A fault is only 108% of fuse rating. The fuse cannot protect Q2 on the millisecond timescale. At 20 A each 1 mΩ costs 0.40 W. Check fuse time-current, I²t, BMS cutoff, wire and connector withstand, ambient derating and holder contact heating.

### Q2 linear operation fails

[TI LM5069 equation 9](https://www.ti.com/lit/ds/symlink/lm5069.pdf#page=20) gives P = (23200/130000 + 0.00118 × VDS) / 0.00230 = 77.59 + 0.5130 × VDS watts before current limiting. Use I = min(23.913, P/VDS). At 18 / 22.2 / 25.2 V this gives 86.83 / 88.98 / 90.52 W and 4.82 / 4.01 / 3.59 A. The 25.2 V point gives 8.26 mV across R1. The programmed power reaches 80 W near 4.7 V across Q2. It is not capped at 80 W.

C3 = 330 nF. Nominal fault time = C × 4 V / 85 µA = 15.53 ms. IC limits and ±10% C give a 9.31–29.61 ms sensitivity range before bias. The full-charge short requires approximately 1.41 J nominal or 2.68 J at the longer time before power tolerance. At 1.24× power the long pulse is 3.32 J. This multiplier is illustrative, since IC accuracy varies with sense level and VDS.

[Infineon BSC016N06NS diagram 3](https://www.infineon.com/assets/row/public/documents/24/49/infineon-bsc016n06ns-datasheet-en.pdf#page=7) and [local curve used for estimate](../reports/SOA.png). On the log axes at 25.2 V, the 10 ms curve is about 0.7 A at 25 °C case, roughly a fifth of the requested current. This is a visual estimate. Even allowing 1 A for chart uncertainty, the nominal requirement exceeds the shorter pulse curve by over 3.5×. This fails before elevated temperature or auto-retry. Energy or average junction rise alone cannot qualify a linear MOSFET.

The downstream input estimate of 1140.3 µF × 1.2 = 1368.4 µF stores 0.435 J at 25.2 V. With converters held off, constant 77.59 W, I = 23.913 A and Vx = P/I, t = C(V² + Vx²)/(2P) ≈ 5.69 ms. At 0.76× power it is 7.44 ms. These are idealized no-load estimates. A timer near 1 ms would interrupt startup. Include PGD release, gate charge, prebias, load and repeated attempts in the next evaluation.

**One proposed change for approval.** Replace only Q2 with [TI CSD19536KTT](https://www.ti.com/lit/ds/symlink/csd19536ktt.pdf) and restore its D2PAK symbol and land, G1, D2/tab, S3. Keep the corrected 23.2 kΩ and 330 nF for evaluation. The TI curve at room temperature is promising. Recalculate channel loss and prove hot linear SOA for start, fault, clamp, interrupt and worst retry sequence before acceptance. This part is not fitted or approved in 2E.

"""+s[s.index('U2 PGD releases'):].replace('Q1 and bridge FETs','Q1, proposed TDSON Q2 and bridge FETs')
save('calculations/Power.md',s2)
save('docs/Architecture.md',orig('docs/Architecture.md').replace('Architecture 2D','Architecture 2E • Q2 DNP • Do not build').replace('J1 XT90 -> F1 25 A','J1 XT90PB -> F1 MAXI 25 A').replace('Q2 CSD19536KTT','Q2 BSC016N06NS [DNP]').replace('Revision 2D requires approval for Q2, Q7–Q10, changed EN values and sheets 11–13.', 'The 2E layout basis supersedes earlier targets. 20 A continuous input, 23.91 A nominal electronic limit. The BUS path is open because Q2 failed linear SOA.'))
save('docs/Matrix.md',orig('docs/Matrix.md').replace('2D','2E').replace('Approval pending','Corrections applied • layout blocked').replace('24 A target, 25 A fuse','20 A continuous, 23.91 A nominal limit, 25 A MAXI').replace('SOA, clamp','FAIL Q2 linear SOA, DNP. Resolve AMASS polarity, clamp'))

