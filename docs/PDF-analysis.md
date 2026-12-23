# PDF analysis • Power conversion and distribution
Reviewed the three pages of Power Conversion PCB.pdf (SHA-256 35FA73D7C04B27D7689EF9DAFC4E4A7D19E2D96EFC48BC1F2BEDA1A125E4E5CB). The project copy matches the download. Phase 2B supplies the owner's electrical targets. The three example schematics guide the drawing style only.

## 1. Battery, loads and interfaces
The power source is a nominal 22.2 V, 28 Ah 6S Li-ion pack. The 30 A figure describes the referenced common-port BMS. Check the installed model, trip current and delay, charge acceptance, cell limits and harness against manufacturer data. The owner's operating envelope is 18–25.2 V. At the low end the 19 V rail must boost and the 18 V stage has almost no headroom, which calls for buck-boost operation. The 9 V and two 5 V rails use separate bucks.

Destination | Branches | Owner rating | Design implication
---|---:|---|---
Jetson |1|19 V, 3 A|Dedicated converter and eFuse. Validate carrier voltage, peak load, plug and ride-through during upstream faults.
Motor power |4|18 V, 3 A each|12 A shared converter. Verify four-motor starts, stalls, braking sink, branch transient limits and module wiring.
STM32 |1|9 V, 1 A|Use only an approved board input. Verify board version, USB return and ADC reference.
BTS7960 logic |5|5 V, 0.5 A each|Five independent switches. Confirm module VCC, external grounds and fifth driver interface.
Ultrasonic |1|5 V, 0.5 A|Check aggregate sensor demand and 3.3 V signal compatibility.
NeoPixel |1|5 V, 4 A|Separate converter. Verify cable loss, injection points, data levels and brightness limit.
Battery monitor |1 signal|3.3 V MCU domain|Scale full charge, filter, shunt clamp and disconnect. Validate power-down and single faults against the actual ADC.

Thirteen power outputs total 317 W at rated simultaneous load. Logic and motor sources have zero spare continuous current at rating. The ADC connector also brings in a switched reference. Connector polarity, pin numbering and rating must be checked on the actual mating pairs.

## 2. Protection, layout and purchasing
A 25 A fuse, reverse blocking, transient suppression, hot-swap control, decoupling and individual eFuses address different faults. The brief requires proof that one branch cannot damage another. Common bus sag, return bounce, hot-plug overshoot, eFuse retry and braking energy require separate tests. Dedicated Jetson supply does not guarantee immunity to battery interruption. The current circuit cannot yet claim fault containment.
Use NT1 at the input bulk return. Keep motor and driver currents out of the quiet return. Check unintended links through logic wiring, shields and USB before deciding galvanic isolation. Keep switching loops local. Verify copper, vias, clearance, thermal rise, PCB dimensions, holes, enclosure and ambient conditions before layout.
Prefer surface mount parts with traceable ordering codes. Preserve the owner's specified high-current contacts, mechanically loaded interfaces, serviceable fuse and bulk capacitors unless qualified equivalents are approved. Verify retention against live disconnection, especially the barrel jack. Every input and output needs a test point, connector pin table, voltage, polarity and return marking.

## 3. Acceptance and release
Cross-reference docs/Matrix.md, calculations/Power.md and reports/Review.md. The requested deliverable here is the schematic. PCB, DRC, fabrication package, and live tests remain separate approval stages. After electrical review, perform continuity and isolated current-limited bring-up, unloaded startup, staged loads, simultaneous loading, thermal soak and controlled fault/transient tests with all other rails monitored. Establish pass windows from actual device manuals and record measured waveforms before release. The reference schematics do not supply electrical ratings for this board.
