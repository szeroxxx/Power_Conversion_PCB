# Revision 2D | Electrical review before layout

**Disposition — Hold.** The design has been revised in KiCad. Do not purchase, manufacture or energize from this set. No measured results, PCB, routing qualification or final component approval are implied.

[Interactive schematic and index](Power_Conversion_2D.pdf) · [KiCad plot](Schematic.pdf) · [Per-reference BOM](../sourcing/BOM.csv) · [Grouped BOM](../sourcing/Purchase.csv) · [Technical evidence](../sourcing/DatasheetAudit.csv) · [Connectors](../sourcing/Connectors.csv) · [Calculations](../calculations/Power.md) · [Matrix](../docs/Matrix.md)

## Changes requiring approval

Location | Change | Consequence
---|---|---
01 | Q2 becomes TI CSD19536KTT with D2PAK drain tab | Replaces the locked hot-swap MOSFET. New thermal and land requirements
03 | Q7–Q10 become BSC028N06NS like the Jetson bridge | Reduced charge, increased channel loss. Q1 remains BSC016N06NS
04–05 | R28/R32/R36 now 127 kΩ | More low-line headroom
06, 09–10 | Seven upper EN resistors now 29.4 kΩ | Protects EN at 25.2 V in a converter pass-through scenario, reduces undervoltage headroom
11 | U2 PGD inhibits five enables, staggered motor EN. U22 supervises U23 ahead of K1 | Controlled power-up and earlier disconnect on slow MCU collapse
12–13 | Two polymer capacitors and a powered shunt per motor | Four mandatory off-board 4.7 Ω brake resistors, cooling and harnesses. Approval required for mechanical impact

## Verification record

KiCad 10 reports zero errors and warnings under unchanged project settings. [ERC](ERC.rpt) records the existing ignored categories. [Connectivity](Connectivity.txt) summarizes independent XML checks. Power flags declare supply sources only. The schematic has 14 A2 pages including the directory. The interactive PDF adds four linked order-code pages. All 412 fitted circuit references including F1 have links. The physical holder is an extra BOM line, only one footprint is needed for the F1 assembly. TP and NT are PCB features.

All 91 order codes have an evidence row. The review covers selected ratings, part codes and circuit functions. It is not full datasheet qualification. Multiple passive families use series documents and archived reference sheets. XT90PW-M30.G.Y still lacks a matching controlled drawing. Both AMASS entries lack exact distributor links. Of the other 89 listings, some are regional. Price, authenticity, stock and India shipping are unverified. Old revision reports are historical. Use the root schematic and 2D reports. Do not regenerate with earlier scripts.

## Required evidence before approval

1. **Input.** Measure source fault current and BMS disconnect delay. Verify fuse and holder derating, contacts and pack wiring. Verify Q2 at hot start, maximum input capacitance, overload, auto-retry, prebias and OVLO turn-off using a limited-energy test setup. The hot SOA screen is marginal. A 62 K/W reference layout would exceed the 125 °C design target at low line and 50 °C local air. Demonstrate an effective heat path under 48 K/W at the modeled steady load, with additional margin for coupling. Verify PGD sink voltage and fast restart with C151 charged.
2. **Conversion.** Measure switching currents, bootstrap drive, VCC, gate ringing, input and output ripple, load steps and loop response including bypass of the unity transition in simple models. The PWM cycle limit can exceed inductor saturation in faults. Confirm current sharing, hot peak, saturation, short-circuit response, controller supply dissipation and gate charge. Validate actual ceramic capacitance, branch fault containment and Jetson voltage through simultaneous start and retry. An independent disconnect is needed if the system must withstand raw surge pass-through from a failed converter. Retaining the specified eFuse cannot guarantee this.
3. **Braking.** Characterize worst-case returned current, energy, cable inductance, active bridge mode, cold or unpowered regeneration, missing brake resistor, fast-trip and stall duration. Confirm OUT minus IN below the TI limit including a disconnected input. Check external resistor case and wire temperatures. The comparator and external load are proposed hardware. There is no verified motor-energy rating. A 12 A shared output does not cover four unrestricted motor starts.
4. **Sensitive rails.** Verify the LED 4 A target at hot low-trip and low-voltage corners. Confirm actual Jetson carrier, cable retention, permissible 9 V entry, logic currents, LED injection and sensor levels. Check MCU pin absolute limits and supply collapse including an open ground, USB supply and ADC sample timing. No back-power guarantee. Verify the system harness does not bridge the star through BTS7960, chassis or USB. Isolation review remains open.
5. **Mechanical.** Pin numbers match installed footprints. This check cannot determine mating polarity. Check the two AMASS pairs with keyed samples. The XT30 family drawing shows 1.7 mm holes versus 1.9 mm in the library. XT90 family suffix differs. Check PJ-102BH centre pin and actual mating cable. Verify JST wire sizes, crimp tooling and retention. Resolve the FLR footprint thickness note against the 1.6 mm JST reference board. Verify the RPW corner paste, exposed pads, PWP and RNP package variants, D2PAK tab, TDSON common drain, PhotoMOS, Kelvin shunt, diode and capacitor polarity and every recommended land pattern. Use the auxiliary test nodes only with suitable instrument pull-ups.
6. **Thermal and release.** Define operating ambient, airflow and sink path. Log local air, case temperatures and transient response during staged loading. Final trace, via, clearance, coupling, EMC and thermal checks require an approved physical design. PCB layout, DRC and manufacturing exports remain deferred.

The preserved baseline is snapshots/010-before-2D. A staged checkpoint precedes the EN and brake drive adjustments. The completed review set is snapshots/011-2D-review.

