from pathlib import Path
import re
b=Path('../snapshots/015-20261221-233203-before-2F')
def read(n):return (b/n).read_text(encoding='utf-8-sig')
def save(n,s):Path(n).write_text(s,encoding='utf8')
s=read('calculations/Power.md').replace('Revision 2E','Revision 2F')
def sub(a,z,t):
 global s
 s=s[:s.index(a)]+t+'\n\n'+s[s.index(z):]
sub('**STOP. Q2','At an illustrative local',"""**Engineering review only.** Q2 now uses TI CSD19536KTT. [Hot SOA, retry and cooling](HotSOA.md) remain conditional. No layout release.

Solve I = 2P / (V + sqrt(V² − 4RP)). Cold channels and shunt give 1.6 + 2.4 + 2.30 = 6.30 mΩ. With 2.39 mΩ typical fuse, 8.69 mΩ before connections. Hot sensitivity uses 1.7 × (1.6 + 2.4) + 2.323 + 7.70 = 16.823 mΩ with an assumed total fuse, cable, copper and contact allowance of 7.70 mΩ. Last column adds 10 mΩ. These are scenarios, with no measured thermal or wiring data.

Pack V | A at 6.30 mΩ | A at 8.69 mΩ | A at 16.823 mΩ | total loss W at 16.823 mΩ | A at 26.823 mΩ
---|---:|---:|---:|---:|---:
18.0 |19.241|19.291|19.466|33.38|19.689
22.2 |15.565|15.591|15.682|31.15|15.798
25.2 |13.698|13.716|13.778|30.20|13.856

At 18 V, 20 A permits 360 W. Minimum end-to-end efficiency is 88.06%. The hot case gives 90.47% and 0.534 A current headroom. Margin to the 20.878 A minimum slow threshold is about 1.41 A, reduced to 1.25 A with illustrative shunt drift. At 20.878 A the hot path permits about 368.5 W at the BUS. Four simultaneous 3.6 A motors alone use 259.2 W. Adding 101 W for other loads plus conversion losses exceeds the low-line budget. Stagger starts or validate current control. No guaranteed Jetson ride-through.""")
sub('Q1 and hypothetical','U5 / U6 / U7 |',"""Q1 at 19.466 A |1.03 W|72.8|2.72 mΩ hot scenario
Q2 at 19.466 A |1.55 W|48.5|4.08 mΩ. Hot SOA imposes a tighter case limit
Q2 at 23.91 / 27.01 A |2.33 / 2.98 W|32.2 / 25.2|Fully enhanced, exclude indefinite overload""")
s=s.replace('overload\n\nU5','overload\nU5').replace('32.85 W','33.38 W').replace('0.457 K/W','0.449 K/W')
sub('### Q2 linear operation fails','U2 PGD releases',"""[Littelfuse MAXI 32 V](https://www.littelfuse.com/assetdocs/automotive-passenger-car-catalog?assetguid=455de39d-b1d0-41f5-bcdc-c08d0451fa9c#page=22) data and [0299025.ZXNV](https://www.digikey.com/en/products/detail/littelfuse-inc/0299025-ZXNV/700660) indicate a 1 kA breaking rating at rated voltage. At 25.2 V an ideal source would need at least 25.2 mΩ total short-circuit path resistance to limit current to 1 kA by resistance alone. No such lower bound is known. At 20 A, cold fuse heating is about 0.96 W. The MAXI family typical derating table lists 23 A at 65 °C, 21 A at 85 °C and 18 A at 110 °C for 25 A. The 20 A load has only 1 A margin at 85 °C and exceeds the 110 °C value. Measure local holder heating and check the exact application. See [catalogue table](https://www.mouser.com/pdfDocs/Automotive-Passenger-Car-Catalog-2.pdf#page=23).

### Q2 hot-swap qualification

The updated [full analysis](HotSOA.md), [temperature sweep](SOA_sweep.csv) and [margin graph](../reports/Q2_Hot_SOA.pdf) use TI CSD19536KTT with 23.2 kΩ, 330 nF and 2.30 mΩ. At 25.2 V, 90.52 W gives 3.59 A for 15.53 ms nominal. The conservative 1.3× screen requires a case at or below approximately 80 °C before a short. No claim is made for the unmeasured enclosure.""")
s=s.replace('Q1, proposed TDSON Q2 and bridge FETs |60 V Vds|14.6 V static margin before ringing','Q1 and bridge FETs |60 V Vds|14.6 V static margin before ringing\nQ2 CSD19536KTT |100 V Vds|54.6 V static margin. Verify linear operating trajectory')
save('calculations/Power.md',s)
save('docs/Architecture.md',read('docs/Architecture.md').replace('2E','2F').replace('Q2 DNP','hot SOA conditional').replace('Q2 BSC016N06NS [DNP]','Q2 CSD19536KTT').replace('The BUS path is open because Q2 failed linear SOA.','Q2 is present. Prove the maximum case temperature and retry envelope before release.'))
save('docs/Matrix.md',read('docs/Matrix.md').replace('2E','2F').replace('FAIL Q2 linear SOA, DNP.', 'HOLD Q2 pre-fault case temperature and retry evidence.'))
r=read('reports/Review.md')
r="""# Revision 2F • Preflight decision

**HOLD before PCB import.** Approval covered replacing Q2. The updated schematic passes ERC, but thermal, protection and hardware evidence remains incomplete. Do not order, assemble or energize this review revision.

## What changed

Q2 is now TI CSD19536KTT, quantity one, DNP removed. Gate 1 connects to HS_GATE, drain 2 including tab to PASS_D and source 3 to VBUS_PROT. The dedicated KTT0002A land follows the manufacturer's lead and exposed-pad dimensions and example stencil. It is pending assembly review. This is the only component change from 2E. The previous 23.2 kΩ power resistor, 330 nF timer, 2.30 mΩ shunt and LM5069-2 retry mode remain. [Mouser India](https://www.mouser.in/en/ProductDetail/Texas-Instruments/CSD19536KTT?qs=MiqG6Kq1qKP2NIsb3jZrDg%3D%3D) and [DigiKey India](https://www.digikey.in/en/products/detail/texas-instruments/CSD19536KTT/5215835) list the exact part. Stock varies. No sourcing release for the BOM.

[Indexed schematic](Power_Conversion_2F.pdf) · [BOM](../sourcing/BOM.csv) · [Order groups](../sourcing/Purchase.csv) · [Electrical calculations](../calculations/Power.md) · [2E snapshot](../snapshots/015-20261221-233203-before-2F/SHA256SUMS.txt)

## Conditions for a subsequent layout decision

1. **Q2 thermal path and fault stress.** At 25.2 V the required 3.59 A gives a 4.67 A margin target. The conservative DC curve gives about 4.44 A at an illustrative 85 °C case. The threshold for 1.3× is near 80 °C. Validate the actual maximum pre-fault temperature, controller tolerance, short interruption, OVLO, gate waveform, startup and repetitive pulses. The 75 °C proposed case target at 50 °C local air would require around 15.3 K/W case-to-air at 20 A. [Graph](Q2_Hot_SOA.pdf) · [Analysis](../calculations/HotSOA.md) · [All 14 MOSFETs](MOSFET_SOA.csv).
2. **Fuse and pack.** Verify the available fault current against the 1 kA fuse interrupt rating, BMS and cable let-through, local holder temperature, plated slot corners and vertical extraction. A 30 A BMS rating does not establish the available fault current or trip delay.
3. **Physical fit and polarity.** The intended orientation is recorded in [the pin schedule](../sourcing/Connectors.csv). Verify the keyed positive and negative terminals on the actual de-energized AMASS pairs, prove the cable end connections, check the J3 centre-positive pigtail and qualify loaded contacts. Validate R1 by a four-wire coupon measurement. Confirm the remaining 3D clearances and package drawing checks below.
4. **Transient and branch limits.** Verify LM5175 stability through buck/boost transition and gate drive. Motor bias requires at least 12.025 A for four 3 A branches. Bound simultaneous starts, stall, unpowered regeneration and brake resistor cooling. Require validated Jetson ride-through, U7 thermal limits and ADC shutdown injection. Prove external harnesses preserve the intended return bond.
5. **5 V fault protection.** The 29.4 kΩ / 10 kΩ EN network can reach 7.15 V if 28.13 V reaches the branch, versus 6.5 V absolute maximum. A larger divider alone conflicts with normal startup. Protect the low-voltage bus independently against converter pass-through, then verify interruption and residual surge energy. The [TPS25947](https://www.ti.com/lit/ds/symlink/tps25947.pdf#page=9) LED channel has only a 3.994 A low-trip sensitivity for the 4 A requirement. This extrapolation does not guarantee operation. Validate ILM at the actual resistor, temperature and tolerance or requalify the branch and its upstream load limit. No protection threshold has been silently changed.

Repeat the electrical and sourcing audit on the final configuration before import. Routing, thermal copper and DRC follow successful preflight.

"""+r[r.index('## Checks and limitations'):]
r=r.replace('35 footprint identifiers, 1,214','36 footprint identifiers, 1,212').replace('after accounting for Q2 source 1–3, gate 4 and drain 5 replacing source 3, gate 1 and drain 2, plus removal of J3.3','after accounting for Q2 gate 1, drain 2 and source 3 replacing gate 4, drain 5 and sources 1–3').replace('Rev2E','Rev2F').replace('27 are unresolved and 67','26 are unresolved and 68').replace('Q1–14 use','Q1 and Q3–14 use')
save('reports/Review.md',r);save('reports/Layout_Review.md',r)
save('reports/Connectivity.txt','2F. 463 board references, 1212 pin entries, 227 multi-pin nets and 37 NC. All 39 connector pins match. Exactly one component changed. Q2 G1 HS_GATE, D2/tab PASS_D, S3 VBUS_PROT. No board import.\n')

