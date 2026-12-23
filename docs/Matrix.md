# 2G  /  Requirements and evidence

The three-page [brief](reference/Power%20Conversion%20PCB.pdf) and [original analysis](PDF-analysis.md) are retained. The owner's 2G instructions supersede the earlier sourcing, connector and approval constraints. External loads are design targets. Validation uses [the test sequence](../reports/Prototype.md).

PDF ID | Requirement | 2G implementation | Evidence and limits
---|---|---|---
B1 / 1,7,8  |  6S Li-ion 22.2 V nominal 28 Ah, Daly common-port hardware 24 V (22.2 V) 30 A reference  | 01,11 • 18–25.2 V, 20 A input / 30 A BMS | [Power](../calculations/Power.md)
B2 / 1,5,7,8  |  Use predefined battery connector  | J1 Molex 768290006 with 1700010106 | [Harness map](../reports/ConnectorChecks.csv). New pin assignment.
J / 2,3,7,8  |  Priority Jetson Orin Nano Super 19 V x1 dedicated regulator, OVP, overload/short and thermal protection, low noise, output capacitance and transient control  | 02,06 • J3 19 V 3 A | [Power](../calculations/Power.md)
M / 2,3,7  |  18 V x4 separate motor feeds, simultaneous sizing, branch protection, local bypass and surge suppression  | 03,07,08,12,13 • four 18 V 3 A outputs | [Power](../calculations/Power.md)
S / 2,7  |  9 V x1 STM32G474RE kit  | 04,06 • J4 9 V 1 A | [Power](../calculations/Power.md)
D / 2,7  |  5 V x5 individually protected BTS7960 logic feeds separate from motor power  | 04,09,10 • J8–10,13,14 separate 0.5 A logic | [Power](../calculations/Power.md)
U / 2,7  |  5 V x1 ultrasonic branch  | 10 • J15 5 V 0.5 A | [Power](../calculations/Power.md)
L / 2,7  |  5 V x1 NeoPixel branch  | 05,06 • J5 5 V 4 A | [Power](../calculations/Power.md)
A / 2,3  |  Onboard divider, filtering and protection for 3.3 V-level STM32 battery ADC signal  | 05,11 • J2 protected signal | [Power](../calculations/Power.md)
P / 3  |  Main fuse, reverse protection, surge suppression, input filtering and inrush assessment  | 01 • F1 Q1 D1 R1 Q2 | [Power](../calculations/Power.md)
F / 3,7  |  Every branch protected against overload and short. No unsafe cross-branch effects or damage to any load. All loads within voltage/current limits  | 06–10 • 13 eFuses, dump switches | [Power](../calculations/Power.md)
T / 3,6,7  |  Rate all parts for worst voltage, current, temperature and faults  | Power and cooling tables | [Power](../calculations/Power.md)
G / 3,4,6  |  Compact switching loops away from logic and ADC. Keep motor/driver returns out of Jetson, STM32, sensor and measurement paths  | NT1, two return planes | [Diagram](../reports/views/Returns.png). External bonds must be controlled.
C / 2,3,4,5  |  Test points at input and every output. Label connector, voltage, polarity, signal and ground on silk and in schedule. Keyed polarized retention against reversal and unintended live disconnection  | J1–19 and 51 test pads | [Pins](../sourcing/Connectors.csv)
E / 5,6,8  |  Real parts, prefer Robu.in or established Indian suppliers  | 107 grouped procurement lines | [Purchase](../sourcing/Purchase.csv). Stock snapshots incomplete.
W / 6  |  Budget every rail  | 317 W output budget | [Power](../calculations/Power.md)
K / 6 + owner  |  Complete named schematic, pinouts, protection, PCB layout and fabrication package  | 14 sheets plus 4-layer board | [Layout review](../reports/Layout_Review.md). Manufacturing excluded by instruction.
V / 6,7  |  Bring-up and acceptance  | Bench procedure | [Test plan](../reports/Prototype.md)
