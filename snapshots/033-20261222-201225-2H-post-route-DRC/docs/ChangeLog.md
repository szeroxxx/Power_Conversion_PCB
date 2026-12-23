# Revision 2H · 22 December 2026

* Preserved the 2G input in snapshot 027. No edits to the schematic, pin mapping, ratings, output count, protection settings, connector family or outline.
* Rebuilt placement, rear fiducials, reference text, assembly views, both outer routing layers and distribution planes. Updated stackup and 0.60/0.30 mm via rules. Recorded intermediate placements 028–030.
* Corrected placement of R164–168 for their actual overvoltage networks. Shifted U10 to the quiet side. Relocated the first motor high-side gate segment to clear the power path after 031. Removed duplicate CS feeds and isolated the R25 sense via from the L3 current bar after 032.
* Refreshed BOM side assignments, connector checks, estimates, drawings, DRC and expanded DRC. See [layout record](../reports/Layout_Review.md). Prototype review only.

# Engineering change record  /  2F → 2G

Scope | Change | Basis
---|---|---
Source | J1 and harness change to Molex 768290006, 1700010106 and six 768230322 | Three circuits per pole, ≤8 A/contact at 20 A and 40% maximum share. Assign 1–3 return, 4–6 positive. Remove ambiguous AMASS pin numbering.
Fuse | F1 retains 0299025.ZXNV and 3581, front-edge slots and parallel copper | 20 A ≤25 A, interrupt screen at 504 A. See Power.md for limitations.
Input | U1/Q1/D1/R1 retained. U2 latch-off, R6 13.7k, C3 1 µF, Q2 fitted with HS1 | Fault corner 74.20 W, ~1.51× at 85°C. No retry train. Soldered live sink and 40 drain vias.
Converters | U3/U4 R12/R22 to 1.3k/560, C14/C34 to 1 µF. U5–U7 C57–61, C69–76, C84–93 to 22 µF 25 V | Improve modeled gain margin at 40% effective output capacitance. Preserve output setpoints.
Protection | U9–U21 use segmented OV networks with R159–171 and U32–52 shunts. 5 and 9 V EN shunted. R62/R63 9.09 + 698 Ω | 1.341 V maximum screened OVLO pin. LED 4.715 A nominal trip. See eFuse.csv.
Motors | J6 J7 J11 J12 B3P-VH and VHR-3N, 3 positive. J16–19 now use four external HSC2003R3J | Dedicated MGND returns on 1 and 2. At least 5.17 A per active clamp under bounded wiring.
Measurement | R45 becomes 47k | Output time constant 4.7 µs at 100 pF. Recalibrate gain.
PCB | New four-layer layout, H1–6, FD1–3, NT1, edge ports, named pad nets, branch zones, redundant vias, inner current-return strips, local Jetson switching bridge | Full 240 × 180 mm for spreading and access. Additional copper bypasses narrow connections to Q6/Q10. No signal or footprint substitutions during layout.
Evidence | New IPC session check, CLI ERC and DRC, independent pad and harness comparison, zone and model reports, engineering review views | No manufacturing output. Backup 017 preserves the complete 2F design baseline.

The attached baseline comparison lists all changed order codes, footprints and values by reference. Older project notes and revision-labelled reports are historical.
