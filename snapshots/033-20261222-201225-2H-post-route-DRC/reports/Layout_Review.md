# Power Conversion PCB · Revision 2H layout review

**Engineering review only · 22 December 2026**  
[16-page drawing set](Review_2H.pdf) · [Incoming board](Incoming_2G/Audit.md) · [Board](../Power_Conversion_PCB.kicad_pcb) · [Frozen 2G schematic](Power_Conversion_2G.pdf) · [BOM](../sourcing/BOM.csv) · [Checks](Connectivity.txt)

## What changed

The 240 × 180 mm outline, 14 schematic sheets, 19 vertical headers, branch ratings and protection values are preserved. The incoming board used all 446 assemblies on top, 2,497 top and 177 bottom segments, 1,172 vias and 91 filled zones. It lacked back fiducials and bottom population. Incoming checks found no opens or DRC errors. See [incoming DRC](Incoming_2G/Initial.rpt).

The new placement groups 279 fitted assemblies on top and 167 below. Top retains J1–19, F1, shunts, power stages, magnetic parts, hot devices and 51 test pads. Bottom carries the complete protected monitor including U8, K1, U22 and U23, local ceramics, clamp and reference parts, compensation support, eFuse settings and timing, and brake threshold networks. Sensitive feedback dividers stay close to their IC pins. The 510 footprints include NT1, test pads, six holes and six fiducials, giving 340 front and 170 back. HS1 and holder hardware share their assembly locations. The BOM identifies separate harness items.

[Top placement](views/Placement-Top.png) · [Bottom placement](views/Placement-Bottom.png) · [Before routing, top](views/Placement-3D-top.png) · [Before routing, bottom](views/Placement-3D-bottom.png) · [Final top](views/3D-top.png) · [Final bottom](views/3D-bottom.png)

## Physical stack and design rules

![Stackup](views/Stackup.png)

Layer | mm | Material | Dk | Df
---|---:|---|---:|---:
Top mask |0.020|Epoxy|3.8|0.025
L1 |0.070|2 oz finished|–|–
Prepreg |0.1855|7628 RC46%|4.74|0.020
L2 |0.035|1 oz|–|–
Core |0.930|FR-4|4.60|0.020
L3 |0.035|1 oz|–|–
Prepreg |0.1855|7628 RC46%|4.74|0.020
L4 |0.070|2 oz finished|–|–
Bottom mask |0.020|Epoxy|3.8|0.025

KiCad nominal 1.60 mm, ENIG. [PCBWay regular 4-layer option 4](https://www.pcbway.com/multi-layer-laminated-structure.html) supplies the reference geometry for high copper retention. Outer base 0.0525 mm plated to 0.070. The described 1.58 mm ±10% process and 1.551 mm modeled sum including masks are distinct. The profile omits local plating and press variation. Mask parameters and loss tangents are engineering inputs pending material confirmation. Check actual finished thickness and registration before committing tooling.

Use a 2 oz multilayer fine-line process. [JLCPCB multilayer capabilities](https://jlcpcb.com/capabilities/Capabilities?type=1) give 0.15/0.15 mm trace/space for 2 oz and 0.09/0.09 for 1 oz. The project uses 0.15 mm as the board-wide minimum. [PCBWay standard 2 oz design rules](https://www.pcbway.com/helpcenter/ordering_parameter_instruction/What_is_the_Min_Track_Spacing_for_1oz__2oz__3oz__Copper_weight_.html) are coarser. The stack and fine-line rules come from different published references. No shop has accepted this combination. Request a matched stack and CAM check for 2 oz etch, 0.15 mm MSOP gaps, mask webs and silk legibility. JLCPCB's 2 oz mask dam guidance uses 0.20 mm pad spacing. Closely spaced pads may need grouped mask openings and stencil review. J4/J5 nominal plated land rings 0.225/0.240 mm are below the 0.254 mm 2 oz PTH guidance. Obtain a fine-ring process or qualify revised lands before release. Do not confuse these terminal lands with the vias.

* 1,213 through vias, pad 0.60 mm, drill 0.30, nominal ring 0.15. Tented both sides. No microvias. Board rules require at least 0.25 mm hole-to-copper and hole-to-hole, 0.50 copper-to-edge, 0 mask expansion. [All pad and drill sizes](PadGeometry.csv). Check the plated slots at F1.
* Functional separation only. Controlled dry enclosed service in a common battery domain. 18.0–25.2 V working input, 45.4 V transient screen inherited from 2G. Minimum copper spacing and clean flat surface path 0.15 mm on either side, including fine-pitch escapes. This corresponds to 168 V/mm at 25.2 V and 303 V/mm at the transient screen. Power zones use local clearances above the floor where space permits. No insulation credit for mask. Field strength alone cannot qualify polluted or condensing service, altitude, sustained overvoltage or safety isolation. Check actual surge and contamination environment.
* [Layer plots](views/Layers.pdf) · [Front routing](views/Top.pdf) · [Mirrored back routing](views/Bottom.pdf) · [Legends](views/Silkscreen.pdf). Front and rear legends use their own viewing side. Inspect real print weight, polarities, connector keys, test labels and voltage marks on first article.

## Routing and current paths

| Layer | Tracks | Length_mm | ThroughVias | FilledZones | Pour_mm2 | PourPct |
|---|---|---|---|---|---|---|
| F.Cu | 1852 | 2812.5 | 1213 | 78 | 39258.1 | 90.88 |
| In1.Cu | 0 | 0 | 1213 | 2 | 41435.2 | 95.91 |
| In2.Cu | 0 | 0 | 1213 | 10 | 40637.2 | 94.07 |
| B.Cu | 737 | 1291.1 | 1213 | 15 | 39268.6 | 90.9 |

The same through barrels traverse every layer. Fill is the same-net polygon union, divided by 43,200 mm². Pads and tracks are excluded as separate contributions. The outer fill difference is 0.02 percentage points. No thieving added. Inspect local density with the panel vendor.

* L1 and L4 share input copper through J1, F1, Q1, R1 and Q2. L3 distributes VBUS_PROT using 179 vias across the net. Jetson power stays west, with 24 vias on JET_19V. A 28.31 mm² JET_SW2 island on L3 connects the local via banks. No fast signal depends on this island as a reference.
* MOT_18V uses L3 and outer copper east with 80 vias distributed across the trunk. Each 3 A branch has a surface route into plated output pins. The 12 A MOT_SW1 path now runs directly on top. Moving a gate segment below removed a single-pair bottleneck. The two remaining MOT_SW1 vias feed a local switching connection. The mesh screen fell from 60.32 to 1.92 mV across Q7 to L2.
* LED_5V has 21 vias, MCU_9V 16 and LOGIC_5V 37. LED and Jetson protected outputs run directly to plated contacts. LOGIC_5V on L3 supplies five separate BTS logic branches and the sensor. [Pour area by rail](ZoneArea.csv).
* R1 uses dedicated Kelvin takeoffs to U2. KELVIN_P and KELVIN_N planar lengths are 23.53 and 23.59 mm. Removed parallel load pickup from Q4/Q10 on JET_CS and MOT_CS. The R16/R25 force copper has recessed edges at the sense takeoffs, with an L3 relief around the motor sense via. R16/R25 and R17/R26/R27 remain two-terminal devices. Their physical pads and return impedances contribute uncertainty. Verify pickup error during switching. Do not assume ideal four-wire accuracy.
* All five converter FB nets remain on top at 5.81–11.07 mm, projected over L2 ground. Compensation uses local layer transitions. Feedback, ADC and gate nets stay in their own ground regions. The bottom ADC_SW route is 18.85 mm over ground. Antipads remove some local coverage on other nets. The slow HS_GOOD distribution crosses the partition. Measure common-mode disturbance during simultaneous switching.

## Ground paths

![Grounding](views/Grounding.png)

L1, L2 and L4 separate GND from MGND at nominal x = 138 mm. L3 includes local ground assistance, supply polygons and converter shunt copper. J1 negative sees GND. Motor branch and brake returns stay on MGND until NT1 at (138, 28), beside C4/C5. Via stitching stays on the same net. All mounting and tooling holes are unplated. No intentional chassis connection. External motor modules with common logic/power grounds, host USB, shields or test leads can bypass NT1. Measure the whole harness disconnected and provide isolation where module internals create an alternate path.

## Signal integrity

[All 240 nets](SignalAudit.csv) · [Convergence](field.json)

No routed clock, data interface or differential pair has a specified line impedance. No Z50_SE, Z90_DIFF or Z100_DIFF class was added. Neither differential gap nor skew tuning applies. The audit sums all routed segments plus 1.6 mm per via, including branches. Plane extent is excluded. A conservative 7.3 ps/mm uses bulk Dk 4.74. Compare six one-way flights against assumed loaded edges.

Group | Longest tree, mm | Six flights, ns | Assumed edge, ns
---|---:|---:|---:
Gate / bootstrap |33.42|1.464|2
Analog |34.11|1.494|5
Local bias and enable |51.66|2.263|20
HS_GOOD |252.03|11.039|20

R7 is a 100 kΩ pull-up. Even 10 pF gives 2.2 µs for a 10–90% rise. The active pull-down can be much faster. These edge assumptions need a scope test at both ends, especially the PGD falling edge and gate ringing. Investigate damping or routing changes if measured edges invalidate the screen. Switching nets are compact power loops sized for parasitics and current. A branched sum is different from an end-to-end transmission line.

For a future single-ended reference use L1/L2 or L4 over uninterrupted L3 only. Target 50 Ω ±10% as a design exercise. A 2D electrostatic finite-volume solve at 0.268 mm width gives 50.07 Ω on both faces with 0.1855 mm dielectric, Dk 4.74, copper 0.070 and epoxy 0.020. Loaded and air capacitances 124.21 and 35.726 pF/m give effective Dk 3.477 and Z = 1/(c√(C·Cair)). Finest grid 2.5 µm, 4 µm result 50.04 Ω. Rectangular isolated line. Final etch, roughness and coating need vendor recalculation. [JLCPCB's calculator guide](https://jlcpcb.com/help/article/user-guide-to-the-jlcpcb-impedance-calculator) limits the standard calculation. These are independent solver results.

## Voltage drop, vias and thermal margins

[Power budget](../calculations/Power.md) · [Analytical widths](../calculations/Copper.csv) · [Numerical paths](../calculations/PathDrop.csv) · [Bus solution](../calculations/BusDrop.csv) · [Thermal sensitivity](../calculations/Thermal.csv) · [Spreading](../calculations/Spreading.csv)

The [PCBWay calculator relation](https://www.pcbway.com/pcb_prototype/trace-width-calculator.html) provides an IPC-2221 screening estimate. I = k ΔT^0.44 A^0.725 with area in mil² and k = 0.048 outer or 0.024 inner. Target rise ≤20 K. Calculate drop from 21 nΩ·m hot resistivity. The lane examples below are effective widths for sizing. They do not establish minimum width at each neck or actual temperatures. No claim of IPC-2152 validation.

| Path | A | EffectiveWidthAssumed_mm | Cu_um | LengthAssumed_mm | Drop_mV | Loss_W | Rise_K_screen | ParallelViasIfFullTransfer |
|---|---|---|---|---|---|---|---|---|
| Input pair per leg | 20 | 10 | 70 | 100 | 60.0 | 1.2 | 8.96 | 27 |
| In2 trunk | 20 | 36 | 35 | 140 | 46.667 | 0.9333 | 16.45 | 27 |
| Motor distribution | 12 | 8 | 70 | 100 | 45.0 | 0.54 | 4.05 | 16 |
| In2 auxiliary motor trunk | 12 | 22 | 35 | 105 | 34.364 | 0.4124 | 11.59 | 16 |
| In2 logic strip | 3 | 10 | 35 | 115 | 20.7 | 0.0621 | 1.82 | 4 |
| CS assist shared with top | 7 | 13 | 35 | 33 | 10.662 | 0.0746 | 8.1 | 10 |
| LED | 4 | 2 | 70 | 40 | 24.0 | 0.096 | 3.28 | 6 |
| Jetson or motor branch | 3 | 1.5 | 70 | 50 | 30.0 | 0.09 | 2.74 | 4 |
| STM32 | 1 | 0.6 | 70 | 45 | 22.5 | 0.0225 | 1.02 | 2 |
| Logic per output | 0.5 | 0.4 | 70 | 30 | 11.25 | 0.0056 | 0.41 | 1 |
| NT1 bridge | 15 | 8 | 70 | 8 | 4.5 | 0.0675 | 6.73 | 20 |
| Brake on pulse | 6.7 | 2.4 | 70 | 30 | 25.125 | 0.1683 | 7.84 | 9 |

A 0.30 mm barrel with 20 µm assumed wall has about 0.01885 mm² section and 1.78 mΩ at 1.6 mm length. A 0.75 A allocation gives 1.34 mV and 1.00 mW. At 20 K the internal conductor relation gives approximately 1.04 A for this area. Use the lower 0.75 A for planning full transfers. The counts in the last column are theoretical full transfers. Parallel surface copper, terminal barrels and plane paths carry part of the load. Via totals by net are not a substitute for local sharing.

The separate resistive model rasterizes filled copper, tracks, lands and barrels with 0.08–0.21 mm cells. It uses four-neighbor sheet conductance, ideal source contacts, distributed load taps, rectangular pad approximations, 0.5 mΩ PTH and two equal half-barrel resistances. Vias are sampled end to end. Peak segment currents at inner taps may differ. Numerical estimates omit plating variations, apertures within pads, contact losses, switching frequency effects and self-heating. Mesh alignment and truncated margins limit precision. Values are one-way, except where explicitly paired.

* 20 A through BAT_IN, BAT_FUSED, BAT_REV and PASS_D gives 22.89 + 4.47 + 1.85 + 5.64 = 34.85 mV before the main bus. VBUS_PROT gives 15.64 mV load-weighted with Q3/Q7/U5/U6/U7 at 3.6/13.3/0.6/1.1/1.4 A. Together about 1.01 W of positive-path copper. The highest effective via estimate is 0.898 A on PASS_D, above the 0.75 A allocation and about 1.44 mW. Also check BAT_FUSED and VBUS_PROT for crowding. Measure the actual barrel and neck temperature before sustained load.
* 12 A motor trunk approximately 8.45 mV load-weighted, branches 4.77–5.13 mV each at 3 A. The 7 A low-side stress screen gives 18.65 mV between Q10 and R25. Scope the shunt with a differential probe at the lands and controller. Test incrementally before operating the drive.
* 19 V source and branch 5.17 + 4.73 mV. NeoPixel 7.76 + 5.18 mV. MCU 2.66 + 2.76 mV. Logic distribution 9.20 mV. Verify full round trip including connectors, return planes and cable under load.
* The 2G budget at 18 V has only 0.48 A headroom to 20 A. The 317 W target requires overall efficiency ≥88.06% at 18 V. The new positive-side estimate consumes much of the previous 1.2 W input pour allowance. Do not add overlapping lane, device and efficiency estimates together. Measure input power and enforce the existing load limits.

### Device screen at 50 °C local ambient

Retain ≥200 LFM forced flow at the board and through the fins, an external airflow interlock, and 8 mm insulated standoffs. Device loss and thermal resistance assumptions are carried forward because the major heat sources remain on top and the new underside avoids their projected bodies. T = 50 + P θ. The [table](../calculations/Thermal.csv) includes +10% θ sensitivity. This is a lumped estimate without coupled thermal simulation.

Part | Loss, W | Estimated °C | Check
---|---:|---:|---
Q1 |1.088|88.1|Source terminal spreading
F1 / holder |1.20 / 0.32|92.0 / 62.8|Contact resistance and fuse derating
R1 |0.936|82.8|Sense drift
Q2 |1.632|73.7 case / 74.3 junction|75 °C case target
Q7–10 hottest |2.21|116.3|122.9 °C at +10% θ
L2 |1.55|96.5|Core and winding
U6 / U7 |1.514 / 1.782|98.4 / 107.0|Air wake and thermal pad
U11 |0.72|103.6|4 A load
J1 |0.40|62.0|Current sharing in three contacts per pole

Q2 uses CSD19536KTT with live soldered Boyd 573300D00010G heatsink. At 20 A and 1.7 × 2.4 mΩ, limit effective case-to-air resistance to 15.32 K/W. Assumed 14.5 K/W gives only 1.3 °C margin. +10% raises case to 76.0 °C. Require shutdown on cooling loss. PASS_D pours total 487.17 mm² front and 492.72 mm² rear. 36 of 40 drain vias sit within 15 mm. Nearby copper areas overlap and cannot be summed as independent heat sinks. [Hot-swap limitations](../calculations/HotSOA.md) remain in force.

## Mechanical and assembly checks

[47-pin connector schedule](../sourcing/Connectors.csv) · [Body bounds](ModelBounds.csv) · [Footprint parity](FootprintVerification.csv)

Coordinates in mm from the top-left datum looking at the front. Vertical approach check uses the projected body, with free space above and wires taken outboard after clearing the header. Gaps are distances to adjacent modeled bodies and to the nearest 7 mm OD mounting hardware.

| Ref | Function | Edge | X_mm | Y_mm | BodyGap_mm | HardwareGap_mm | VerticalAccess |
|---|---|---|---|---|---|---|---|
| J1 | BAT | North | 13.0 | 6.0 | 2.52 | 4.68 | Clear |
| J2 | BAT_ADC | West | 5.0 | 50.0 | 26.7 | 15.05 | Clear |
| J3 | JETSON | West | 5.0 | 86.0 | 5.62 | 55.8 | Clear |
| J4 | STM32 | North | 132.0 | 5.0 | 1.54 | 96.55 | Clear |
| J5 | NEOPIXEL | West | 5.0 | 126.0 | 8.38 | 41.05 | Clear |
| J6 | MOTOR_1 | North | 156.0 | 7.0 | 4.91 | 72.51 | Clear |
| J7 | MOTOR_2 | North | 204.0 | 7.0 | 4.91 | 24.51 | Clear |
| J8 | BTS_LOGIC_1 | South | 15.75 | 174.0 | 13.53 | 3.8 | Clear |
| J9 | BTS_LOGIC_2 | South | 36.75 | 174.0 | 13.53 | 24.8 | Clear |
| J10 | BTS_LOGIC_3 | South | 57.75 | 174.0 | 13.53 | 45.8 | Clear |
| J11 | MOTOR_3 | South | 175.0 | 173.0 | 4.91 | 45.59 | Clear |
| J12 | MOTOR_4 | South | 220.0 | 173.0 | 4.91 | 0.59 | Clear |
| J13 | BTS_LOGIC_4 | South | 78.75 | 174.0 | 13.53 | 66.8 | Clear |
| J14 | BTS_LOGIC_5 | South | 99.75 | 174.0 | 13.53 | 87.8 | Clear |
| J15 | ULTRASONIC | South | 120.75 | 174.0 | 13.53 | 104.8 | Clear |
| J16 | Brake 1 | North | 175.0 | 7.0 | 3.15 | 53.52 | Clear |
| J17 | Brake 2 | North | 223.0 | 7.0 | 3.15 | 5.52 | Clear |
| J18 | Brake 3 | South | 156.0 | 173.0 | 3.15 | 68.56 | Clear |
| J19 | Brake 4 | South | 201.0 | 173.0 | 3.15 | 23.56 | Clear |

The modeled vertical approach is clear for all 19 headers. Minimum adjacent body gap 1.54 mm at J4. Minimum hardware gap 0.59 mm at J12. Use vertical insertion and extraction and insulated tools from above. Leave the north battery/fuse corridor and edge latches unobstructed. Assume at least 45 mm clear above the board plus plug height and cable bend allowance as needed. Do not force a bend at the crimp. The harness, installed bend radius, latch stroke, hand access and enclosure are outside the supplied models. Validate with actual mating parts.

* All 446 populated body bounding boxes clear one another, with 404 STEP-based and 42 approximate entries. No back body under a top Q, U, L, J, F1, R1 or C4/C5. Minimum projected separation from these parts 2.30 mm. Closest back body to a modeled PTH pad envelope 6.53 mm. HS1 uses solder feet, no through-screw. Retain insulating guards over live metal.
* Tallest underside model extends 2.62 mm. Reserve 3.2 mm for SMD, trim solder tails to ≤3.5 mm where permitted, allow 8 mm from board to insulated base. Verify underside MLCC retention on second heat cycle. Four M3 centers (6,24), (234,6), (6,174), (234,174). Two 2.5 mm tooling holes at (6,145) and (234,56). Provide breakaway rails clear of the connectors and three optical targets per side. Do not bridge return domains with fixtures.
* Print and reflow the underside first. Inspect K1, the ADC, ceramics and setting parts. Support the board in a pocket fixture for top reflow. Check solder balance on large pours and retention of the underside parts. Assemble HS1 with its qualified solder operation and verify isolation from tools and chassis. Selectively solder connectors, fuse holder and electrolytics with the underside protected. Inspect both faces, exposed pads, joints, shunt sense points, labels and orientation. A second stencil, placement, thermal cycle, fixtures, inspection and potential rework increase assembly cost.

## Verification and prototype limits

[Standard DRC](DRC.rpt) · [Expanded DRC](strict-drc.json) · [ERC](ERC.rpt) · [Intentional NCs](IntentionalNC.csv) · [Prototype plan](Prototype.md)

KiCad 10 CLI zone refill, all track errors and schematic parity gave zero violations, warnings, opens and parity differences. The expanded DRC copy promoted ignored checks to warnings, with zero reported issues. The unchanged schematic returned zero errors and warnings with its project ERC settings. A historical expanded ERC review is separate. All 498 references, 1,310 unique pins and 1,418 electrical pad shapes match the design netlist. 58 intentional NC nets are listed separately.

Use the controlled prototype plan. First verify CAM limits and mating fit. Check NT1, keying, polarity and insulation with the unpowered harness. Validate inrush, latching, short response, braking, PGD edges, actual ADC accuracy, gate ringing, interference, efficiency, connector sharing and thermal soak at voltage and load corners using protected sources. Hardware validation is outstanding. No release files were generated.
