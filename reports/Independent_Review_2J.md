# Independent review • Revision 2J

**NOT READY - Critical/Major design failures remain**

KiCad electrical connectivity is clean. The system has not demonstrated 317 W at 18 V within 20 A. Do not order, energize or connect loads from these drawings. The new J20 must remain open until the external cooling safeguards have been engineered and validated.

The [82-row matrix](Requirement_Traceability_Matrix_2J.csv) records 41 PASS, 1 FAIL, 40 UNVERIFIED. [Carryover](Carryover_2J.csv) compares every one of the seven earlier failures and 34 earlier unknowns. Six former failures received design or sourcing changes and remain conditional. The other 34 still lack at least one required piece of evidence. A computed margin under stated assumptions is evidence only for that screen.

## Seven previous failures

|Gate|Action and result|Outstanding condition|
|---|---|---|
|A03 · full-load input|R1 2 mΩ, U7 251 kHz. At 18 V the component estimate is 19.008 A, target 19.515 A and stress 20.211 A.|**FAIL**. Need 3.65 W less bus demand in the stress case. Test all hot corners and guarantee ≥88.06% battery-to-load efficiency. No reduction in simultaneous loads was assumed.|
|A06 · priority|U54 sheds traction via MOT_RUN. U53 separately latches the main disconnect. U3 starts earlier nominally.|At a severe step U2 or U53 can cut all rails. Prove ride-through before connecting the Jetson.|
|B02 · fuse|Used MAXI 299 ambient table and added F1 plate interface. Air-only estimate 99.8 °C. Estimated with plate 82.3 °C.|Measure holder and contacts below 85 °C or tighter specified limit. Verify fuse interrupt and BMS coordination.|
|B13 · Q2|Stressed case estimate 70.1 °C on a 60 °C plate and 81.0 °C without it. 4.9 K modeled headroom to 75 °C.|Measure sink, contact pressure and thermal path under simultaneous load.|
|C10 · power heat|With a plate, Q7/Q9 95/104 °C, U7 86 °C. Without it Q7 and U7 exceed design targets.|Conditional on heat spreading, vias, fan, driver timing and cooling path.|
|C11 · fan degradation|Added J20, split UV feed and external dual-permit specification.|No system-level hardware validation for operation, stuck contacts, stopping delay or restart.|
|F04 · availability|Changed unavailable lines. All 121 order groups show sufficient quantities in indexed listings.|No live procurement confirmation. External FS1 uses RS. Verify every MOQ, packaging, date, India delivery and stock.|

## Critical evidence still missing

* **Fault survival.** [SOA](../calculations/HotSOA.md) at 25.2 V and 85 °C gives 4.440 A / 3.200 A = 1.388, down from 2I due to the smaller R1. At 28.4 V the ratio is only 1.259 on the DC extrapolation. The input controller operates outside the verified sense floor there. Test actual surge and hot interruption before accepting the design. A rated shunt and a clean ERC do not establish selectivity.
* **Driver system.** Motor inertia, dump repetition, stall waveforms and common grounds determine the protection limits. At 6 A the modeled headroom before the reverse differential limit is only 28.5 µs near brake onset. Verify hot and cold start, dump disconnect and external isolation. No general guarantee of a 3 A stall cutoff.
* **Receiver.** Redundant 20k bleeds help if one opens. Rapid VDDA collapse still needs a verified receiving pin and discharge or local clamping design. [ADC corner table](../calculations/ADC.csv) assumes conducting switches. It excludes power-off transitions.
* **Mechanical and procurement evidence.** [516 logical footprint mappings](FootprintVerification.csv) agree. Pad and symbol parity is distinct from independent checking of every manufacturer drawing, pin polarity, paste and tolerances. A nominal library model cannot validate the actual lug, terminal, fuse, harness or insulated boss. Treat all unqualified lines as blocked.

## Major and minor findings

[Port sweeps](../calculations/Ports.csv) include a 4.818–5.235 V screen for J5 after R39 correction. Verify 15 mV high-end allowance, overshoot, soft start and real cable drop. Scope U9–21 and all converter loops. The [thermal interface](../calculations/CoolingFootprints.csv) is a proposed system boundary. This package does not include a fabricated chassis, fan controller, complete external relay assembly or a validated heat sink. See [test limits](Prototype.md).

JLCPCB JLC041621-7628 is the single candidate at 240 × 180 mm, 2/1/1/2 oz, ENIG. Required finished thickness, plating, 0.15 mm spacing, reflow, tolerances, lead time and availability require a confirmed quotation. The 0.315 mm calculation produces 50.03 Ω on a reference microstrip only. [Layout analysis](Layout_Review.md) covers the 252 functional nets. Check gate loops, return crossings, H06 via concentration and thermal bow. The optional 0.15 mm silkscreen audit flags a 0.1182 mm gap between L2 and Q7 outlines, outside the electrical and pin marks.

[Purchase](../sourcing/Purchase.csv) groups 121 order codes. [Partial cost](../sourcing/CostScreen.csv) extends 51 INR listings to ₹13,883.57 and one USD listing to $39.60. 69 have no price. Do not treat the subtotal as a quotation, minimum cost or landed cost. Verify cut-tape versus reel SKU and volume breaks. No freight, GST, tooling, plate, auxiliary HVAC, assembly or test charges included.

## CAD evidence and scope

KiCad 10.0.9. [ERC](ERC.rpt) and [DRC](DRC.rpt) show zero configured errors and warnings, zero unconnected and zero parity discrepancies. [Disabled categories](Disabled.json) were promoted on a copy and exclusions cleared. Strict DRC has zero findings. Strict ERC reports 18 warnings and no errors. [ERC review](ERC_review.csv) maps seven intentional shared junctions and eleven single-sheet global labels to exact pins. [Pin map](PinSweep.csv) covers 1,360 electrical pins with 57 explicit no-connects, and 1,468 electrical pad shapes. There are 280 top and 184 bottom fitted positions, 51 test pads and NT1. Six fiducials and six mechanical footprints bring the board total to 528. Outer layers have 1,862 and 858 routed segments, with 1,285 through vias. [Board PDF](Review_2J.pdf) pages 4–15 show placement, routing, planes, legends and renders. [Schematic](Power_Conversion_2J.pdf) sheet 14 shows the new interlock and trip paths.

[Baseline files](BaselineGit.csv) were checked before changes. The earlier gitlink and historical material in this public repository were left untouched. Release review covers only the new manifest. Path and credential-pattern filtering of new artifacts is not an audit of all historical content. Local temporary CAD files are outside the manifest. No fabrication data was generated.
