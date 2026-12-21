# Schematic review | Revision 2C
No release for fabrication, purchasing or energization.

## How to read this set
Open Power_Conversion_2C.pdf. Select a directory box, then a component reference to jump to a supplier row. The first reference group returns to its sheet. Supply links use named nets. Dots show joined wires. MOSFETs use coincident source pins 1–3, gate 4, common drain pad 5. Test points and the return tie are copper features. All fitted symbols carry an MPN field. Each sheet also has a printed component index. Schematic.pdf is the unmodified 11-page KiCad plot.

## Verification
KiCad 10.0.9 ERC reported zero errors and warnings with the existing project settings. No check severities changed. See ERC.rpt for default ignored categories. Original battery-input errors on the positive battery and downstream of F1 were corrected with explicit supply flags for the external pack and fused path. Flags describe power sourcing to ERC. They do not ensure continuity. All 233 exported groups match the archived input pin sets, including NC pins. No auto-named connected nets remain. XML comparison covers 1,008 pin records and 32 scheduled connector pins. Pad number sets were compared with the installed libraries. This does not prove mechanical compatibility. Every mounted symbol's MPN is present on its plotted sheet. The original drawing and pre-edit ERC are preserved in snapshot 008.

## Procurement
313 SMD placements plus 15 through-hole connectors, two radial bulk capacitors and one through-hole fuse holder. F1 clips into that holder. The harness, copper features and removable fuse are counted separately. Purchase.csv consolidates 79 order codes including harness parts. 77 have Mouser or DigiKey catalogue links. AMASS exact matches are open. Only the IndiaURL column tracks specific India listings. Distributor searches are lookup aids. Stock, delivery to India and lot traceability are unconfirmed. LM5175PWPR is the reel option for LM5175PWP. BSC028N06NSATMA1 is the procurement suffix for the Jetson switch.

Nominal-equivalent component updates for sourcing are marked below. Verify land pattern, package drawing, voltage, pulse, thermal and DC bias data before release.

References | Revision 2C ordering code | Function
---|---|---
C2, C53, C65, C80 | C1206C104J1RACTM | 100 nF, 100 V X7R bypass
R17 | WFMA2512R0130FEA | 13 milliohm shunt
R25 | WSLP25123L000FEA | 3 milliohm pulse shunt
R26, R27 | PA2512FKM7T0R007E | parallel 7 milliohm shunts
R50, R68, R74, R98, R104 | PATT0603E17R4BGTS | 17.4 ohm trim
R56 | PATT0603E14R0BGTS | 14 ohm trim

The owner specified EEU-FR1H471 and the mating connector family. Preserve them here. [Panasonic EEE-FK1H471AM](https://www.digikey.in/en/products/detail/panasonic-industry/EEE-FK1H471AM/1879849) is a possible 470 µF 50 V SMD alternative only. A change requires new pads, ripple, ESR, lifetime and temperature qualification.

## Release blockers
1. Verify pack discharge, fault current, BMS delay, wiring, connector and 25 A fuse interruption, ambient derating and holder temperature. XT90 family 30 A, 0.4 mΩ gives 0.29 W at 27 A per rated resistance. Family drawing XT90PW30-M.G.* differs from locked XT90PW-M30.G.Y. Pitch 10.9 mm, power drills 3.8 and slots 0.6 x 1.4 match family. Confirm exact suffix and polarized mating face. No live disconnect. FLR thickness constraint unresolved.
2. Check pass FET linear SOA and thermal impedance, simultaneous converter startup, timer bias, TVS energy, reverse transients, UVLO chatter, turn-off overshoot and auto-retry heat. Probe U2 supply at Kelvin pin under hot-plug. No guaranteed load shedding or Jetson hold-up. Unregulated failure can exceed eFuse limits.
3. Simulate and measure LM5175 compensation, unity transitions, driver current and short-circuit saturation. Check LM76005 output tolerance, current limits, load steps, ceramic effective capacitance, thermal coupling, actual duty and ripple. Verify eFuse trips, blanking and retry at hot corners. LED low-trip estimate leaves about 45 mA. Driver logic branches share a fully allocated source. Motors need a verified regenerative energy sink and startup limits. Branch fault independence unproven.
4. Verify MCU reference drive, shutdown timing, off leakage, clamp knee error, ADC acquisition and fault injection. Static estimates do not establish transient safety. Confirm sensor, driver and LED signal interfaces and return paths. Review enclosure, cooling, isolation and actual carrier limits.
5. XT30 family V1.2 drawing specifies 15 A and 0.8 mΩ (~13 mW at 4 A), 5 mm main spacing. Drawing shows 1.7 mm power holes vs installed footprint 1.9 mm. Confirm manufacturing revision. Both XT footprints show pad 1 RET and 2 positive. AMASS mechanical sheets do not independently certify that numbering. Check a real keyed pair before routing. Same Sky PJ-102BH drawing page 2 identifies pin 1 centre, 2 sleeve, 3 switch, mating plug 5.5 x 2.5 mm. Verify retention, output cable and open switch. Check XH orientation, wire and crimp.
6. Recheck all land patterns including WSL Kelvin pad sides, RPW corner paste, PWP exposed pad, RNP thermal pad, TDSON common drain, relay SOP, slots, diode and electrolytic markings. Panasonic bulk nominal 12.5 mm diameter and 5 mm pitch. Confirm PCB clearance and insulation. Supplier listings indicate catalogue presence only. Validate order codes, including sense resistor variants, sub-10-ohm trim and ceramic suffixes. Some Datasheet fields are family or catalogue links. No inventory or purchase approval.
7. No layout, thermal routing, EMI test, DRC or fabrication outputs. PCB file unchanged. Test input with current-limited instrumentation only after safety issues are resolved. Bench plan must cover staged loads, battery corners, simultaneous starts, ADC sequencing, controlled faults and temperature.


## Version control
Do not regenerate the schematic with legacy build.py or phase2b scripts. Work from the root project. Staging files are excluded from the portable package. Preserve snapshot 009 before any further design changes.
