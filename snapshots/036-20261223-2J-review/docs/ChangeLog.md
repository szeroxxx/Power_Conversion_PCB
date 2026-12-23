# 2J • Power and cooling corrections

* Replaced R1 and U53, retuned R174, added the U54 motor latch with R176–178, R181 and C167. Added R182/C169 to the main latch. Changed R8 and C151 to prioritize compute. Wired J20, R2, R175 and C168 into UV. Added sheet 14 and refreshed the project sheet directory.
* Increased current-limit headroom at R17 and R26/R27. Replaced L3 and L5 with the L4 type. Added R179 for U7. Trimmed R39 after the loaded J5 check failed. Added R180 and doubled R45 for redundant ADC discharge. Updated trims, capacitors and brake feedback ordering codes. [All part changes](../reports/Changes.csv) include off-board additions.
* Rerouted outer layers and added a return via at R174. Refilled zones and verified schematic parity. Added a cooling interface schedule, external permit requirements and partial pricing. Recalculated the copper, current, SOA, ADC, branch and thermal screens. Kept the 317 W and 20 A requirements unchanged.
* Preserved the 035 baseline. Review only. No Gerbers, drills, placement release or fabrication data.

# Revision 2I • 23 December 2026

Independent engineering review. No manufacturing release. [Detailed disposition](../reports/Independent_Review_2I.md).

* Preserved 2H in snapshot 034 and stored regenerated evidence under reports/Audit_2H. Root and 13 child sheets marked 2I. Board outline, original placements, connector families and locked port ratings retained.
* Input protection sheet 01, U2.7 R6 13.7k to 12.7k for lower Q2 stress. Retain Q2 CSD19536KTT, −1 LM5069 latch and existing sink. Added underside LT6108HMS8-1#PBF U53, matched R172/R173 200 Ω, R174 1.58k and C166 100 nF 100 V. Sense across R1, latch UV low before the high LM5069 threshold could exceed 25 A continuously. Updated library and board fields.
* Sheets 06–10 U9–21 TPS259470ARPWR to TPS259470LRPWR with equivalent pin layout, to avoid repeated fault cycling. ADC R40/R41 49.9k to 10k, R42 10k to 2k, R43 4.7k to 1.3k, R45 47k to 10k. Revised notes and computed loaded calibration. Firmware conversion must change.
* Review.pretty includes DGS0010A_Heavy for U2, J4_Vertical_Heavy and J5_Vertical_Heavy. Reduced U2 pad widths to 0.30 mm, 1.45 mm length on 4.40 row centres. J4/J5 increased ring from 0.225/0.240 to 0.285/0.290 mm.
* Selected JLC041621-7628 nominal 1.6 mm. Updated pressed dielectric, mask, copper and Dk in board. L1 segments unchanged, L4 +24. Two new routing vias plus 57 reinforcing vias. GND +6 and MGND +10. Refilled zones. Board text ≥1.0 mm high, ≥0.15 mm strokes. Added brake pulse and ADC REF markings and new refs. Moved R173 legend. All board categories enabled. Separate 0.15 mm silk test in reports in addition to general graphic spacing 0.05.
* Rebuilt BOM, connector pin schedule, order groups, counts, net exports, placement maps, schematic PDF, 3D, review atlas, ERC/DRC, pin and geometric checks. Recalculated SOA, ADC, power, thermal, copper, field, timing, branch and converter screens. Added test plan, matrix and design hold. Backed up review as snapshot 035. Git publishing uses the existing main branch. No Gerber, drill, assembly placement or manufacturing files generated.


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
