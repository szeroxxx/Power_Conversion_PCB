# Revision 2F | Corrections applied • layout blocked
Read [the PDF analysis](PDF-analysis.md) and the [indexed schematic](../reports/Power_Conversion_2F.pdf). Owner changes are recorded in [Phase2B.txt](Phase2B.txt). See [calculations](../calculations/Power.md) and [verification limits](../reports/Review.md). Historical missing inputs below are evidence gaps, not a request to repeat Phase 1.

IDs | Where addressed | Evidence still needed
---|---|---
B1 B2 P | 01 and 11 J1 F1 Q1 Q2 U1 U2 R1 D6–10, 18–25.2 V, 20 A continuous, 23.91 A nominal limit, 25 A MAXI | HOLD Q2 pre-fault case temperature and retry evidence. Resolve AMASS polarity, clamp, BMS and fuse coordination
J | 02 and 06 J3 19 V 3 A | Priority during shared faults and carrier tolerance
M | 03, 07–08 and 12–13 J6 J7 J11 J12 18 V 3 A each | Surge, braking, shared limit
S D U | 04 and 06 J4 9 V 1 A, 09–10 J8–10 J13–15 5 V 0.5 A each | Logic thresholds and load tests
L A | 05–06 J5 5 V 4 A and J2 ADC via 11 U22/U23 | Hot trip, signal accuracy, power sequencing
G T | NT1 star, planned 2/1/1/2 oz | Physical isolation review, routing, airflow and heat
C E | sourcing/BOM.csv, DatasheetAudit.csv and Connectors.csv | Part, footprint and India purchasing review
W F | calculations/Power.md | Model validation and bench tests
K | 14 A2 schematic sheets, reports/ERC.rpt and Nets.xml | ERC clean. PCB untouched, DRC and release deferred
V | Test points present | No bench verification

# Power Conversion PCB | Compliance matrix
Controlling source [Power Conversion PCB](reference/Power%20Conversion%20PCB.pdf), all three pages. Owner instructions supplement the brief. Original requirements below retain their source wording. Revision 2F status supersedes the historical missing information column. Confirmed means specified by owner, pending independent validation. Evidence column gives the future acceptance record.

ID / PDF section | Confirmed obligation | Missing information or verification | Required evidence
---|---|---|---
B1 / 1,7,8 | 6S Li-ion 22.2 V nominal 28 Ah, Daly common-port hardware 24 V (22.2 V) 30 A reference | Cell chemistry/model, parallel count, pack limits, full charge, cutoff, loaded sag, continuous and peak discharge with duration, charge acceptance, protection thresholds/delays and recovery | Pack and BMS manufacturer data, worst-case input budget
B2 / 1,5,7,8 | Use predefined battery connector | Exact MPN, mating drawing, pin numbering, polarity, wire and rating | Signed pin map and footprint check
J / 2,3,7,8 | Priority Jetson Orin Nano Super 19 V x1 dedicated regulator, OVP, overload/short and thermal protection, low noise, output capacitance and transient control | Exact carrier revision, official input limits, power mode, peripherals, continuous and peak W/A and timing, plug polarity/pinout | Schematic, stability, startup, ripple and load-step results
M / 2,3,7 | 18 V x4 separate motor feeds, simultaneous sizing, branch protection, local bypass and surge suppression | Models, rated V, run/start/stall A and durations, coincidence, duty, braking and driver map | Source, copper, vias, connector, fuse and transient calculations plus tests
S / 2,7 | 9 V x1 STM32G474RE kit | Board revision, supply pin/range, jumper settings, USB backfeed paths and load | Board manual and power checks
D / 2,7 | 5 V x5 individually protected BTS7960 logic feeds separate from motor power | Module revision, VCC range/current, logic levels, fifth module role | Module schematic and pin schedule
U / 2,7 | 5 V x1 ultrasonic branch | Model, quantity, combined current and STM32 signal compatibility | Interface and load check
L / 2,7 | 5 V x1 NeoPixel branch | Type, count, brightness limit, max A, wiring lengths, signal levels and injection points | Voltage drop, injection and interface review
A / 2,3 | Onboard divider, filtering and protection for 3.3 V-level STM32 battery ADC signal | ADC pin, reference, sampling, power sequence, maximum pack voltage | Divider tolerance, settling, injection and absolute limits including unpowered MCU, resistor faults and surges
P / 3 | Main fuse, reverse protection, surge suppression, input filtering and inrush assessment | Source fault current, upstream protection, harness and hot-plug conditions | Interrupt rating, coordination, surge energy, filter stability and startup tests
F / 3,7 | Every branch protected against overload and short. No unsafe cross-branch effects or damage to any load. All loads within voltage/current limits | Permitted interruption, fault envelope, noise and load steps | Worst-case analysis and instrumented fault/transient tests monitoring other rails
T / 3,6,7 | Rate all parts for worst voltage, current, temperature and faults | Dimensions, mounting drawing, keepouts, enclosure, airflow, ambient range, layers, copper weight, fab constraints | calculations/ covering regulators, fuses, MOSFETs, diodes, capacitors, inductors, connectors, trace width/thickness, vias, losses, temperature rise, creepage, clearance and margins
G / 3,4,6 | Compact switching loops away from logic and ADC. Keep motor/driver returns out of Jetson, STM32, sensor and measurement paths | External grounds, chassis, USB, communication, noise and safety constraints | Return diagram, impedance and isolation review before any common reference
C / 2,3,4,5 | Test points at input and every output. Label connector, voltage, polarity, signal and ground on silk and in schedule. Keyed polarized retention against reversal and unintended live disconnection | Mates, cable gauges, orientation and derating | PCB review and sourcing/ pin schedule with ref, function, pin, signal, V, ground, pitch, mate and A
E / 5,6,8 | Real parts, prefer Robu.in or established Indian suppliers | Datasheets and availability | sourcing/ BOM with ref, qty, value/description, manufacturer, MPN, package/footprint, ratings, pitch, pin count, mate and India purchase URL
W / 6 | Budget every rail | Verified load profiles and converter data | calculations/ continuous, startup, peak, stall, regulator rating, efficiency basis, dissipation and margin
K / 6 + owner | Complete named schematic, pinouts, protection, PCB layout and fabrication package | Approval gates | Root KiCad files, reports/ ERC and DRC passes, verified footprints, pinouts, holes and orientation, manufacturing/ Gerbers, drills and fab notes
V / 6,7 | Bring-up and acceptance | Limits from verified data | reports/ plan and separate measured results for inspection, continuity, no-load, staged/full load, protection/short, transient and thermal tests

