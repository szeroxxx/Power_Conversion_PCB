# Phase 2 | Owner design basis


- Battery input: 6S Li-ion, 18.0–25.2 V operating design range, 22.2 V nominal, 28 Ah
- BMS reference: 30 A
- Board input current limit: 22 A
- Main fuse: 25 A
- 19 V Jetson Orin Nano Super output: 3 A continuous
- 18 V motor outputs: 4 separate protected branches, 3 A continuous each
- Shared 18 V converter rating: 12 A total
- 9 V STM32G474RE output: 1 A
- 5 V BTS7960 logic outputs: 5 separate protected branches, 0.5 A current limit each
- 5 V ultrasonic output: 0.5 A current limit
- Shared 5 V logic converter rating: 3 A total
- 5 V NeoPixel output: 5 A
- Battery monitor: 100 kΩ / 10 kΩ divider, 0–2.29 V ADC output for 0–25.2 V battery input
- PCB construction planned for layout phase: 4 layers, 2 oz outer copper, 1 oz inner copper
- Grounding: motor return region separated from Jetson/STM32/sensor/ADC return region, joined only at one star point near the input bulk capacitors

LOCKED ARCHITECTURE AND EXACT MAIN PART NUMBERS

Input:
- J1 battery connector: Amass XT90PW-M30.G.Y
- F1 main fuse: Littelfuse 0ATO025.V, 25 A
- Fuse holder: Littelfuse 178.6165.0001
- Input TVS: Littelfuse SMCJ30A
- Input bulk capacitors: 2 × Panasonic EEU-FR1V471, 470 µF / 35 V
- Input ceramic capacitors: Murata GRM32ER71H106KA12L, 10 µF / 50 V
- Reverse-polarity controller: TI LM74700QDBVTQ1
- Reverse-polarity MOSFET: Infineon BSC016N06NS
- Hot-swap / inrush / input-current-limit controller: TI TPS2491DGSR
- Hot-swap MOSFET: Infineon BSC016N06NS
- Set input current limit to 22 A

19 V Jetson rail:
- Controller: TI LM5175PWP, four-switch buck-boost
- MOSFETs: 4 × Infineon BSC028N06NS
- Inductor: Coilcraft XAL1010-682MED, 6.8 µH
- Output: 19 V / 3 A
- Branch eFuse: TI TPS259470LRPWR, set to 3.2 A, OVLO approximately 20 V
- Connector: Same Sky PJ-102BH, 5.5 × 2.5 mm, centre-positive

18 V motor rail:
- Controller: TI LM5175PWP, four-switch buck-boost
- MOSFETs: 4 × Infineon BSC016N06NS
- Inductor: Coilcraft XAL1510-472MED, 4.7 µH
- Shared converter output: 18 V / 12 A total
- Four branch eFuses: TI TPS259470LRPWR, set to 3.5 A each, OVLO approximately 19 V
- Four connectors: Amass XT30PW-M
- Each output is labelled 18 V / 3 A for one motor / BTS7960 motor-power input

9 V STM32 rail:
- Regulator: TI LM76005RNPR
- Inductor: Coilcraft XAL1010-153MED, 15 µH
- Output: 9 V / 1 A
- Branch eFuse: TI TPS259470LRPWR, set to 1.2 A, OVLO approximately 9.8 V
- Connector: JST B2B-XH-A

5 V logic rail:
- Regulator: TI LM76005RNPR
- Inductor: Coilcraft XAL1010-103MED, 10 µH
- Shared output: 5 V / 3 A
- Six branch eFuses: TI TPS259470LRPWR, set to 0.5 A each, OVLO approximately 5.6 V
- Five outputs for BTS7960 logic/VCC
- One output for ultrasonic sensor
- Connectors: JST B2B-XH-A

5 V NeoPixel rail:
- Regulator: TI LM76005RNPR
- Inductor: Coilcraft XAL1010-682MED, 6.8 µH
- Output: 5 V / 5 A
- Branch eFuse: TI TPS259470LRPWR, set to 5 A, OVLO approximately 5.6 V
- Connector: Amass XT30PW-M

Battery monitor:
- Top resistor: Vishay CRCW1206100KFKTA, 100 kΩ
- Bottom resistor: Vishay CRCW120610K0FKTA, 10 kΩ
- Filter capacitor: Murata GRM188R71H104KA93D, 100 nF / 50 V
- Clamp: Diodes Incorporated BAT54S
- Series resistor: Vishay CRCW06031K00FKTA, 1 kΩ
- Connector: JST B3B-XH-A
- Pin 1: BAT_ADC
- Pin 2: GND
- Pin 3: 3V3_REF

Mating connector parts:
- JST XHP-2 for 2-pin cable housings
- JST XHP-3 for the 3-pin cable housing
- JST SXH-001T-P0.6 crimp contacts


## Implemented signal paths
BAT -> F1 -> ideal diode Q1 -> REV with TVS -> parallel sense pair -> Q2 -> BUS with bulk bank.
BUS feeds both LM5175 bridges and three LM76005 converters independently. Each regulated node feeds individual latch-off eFuses. REV also feeds the ADC divider. NT1 joins MGND and GND at the planned bulk return. Keep high di/dt loops local. External driver ground links may bypass NT1. Check common-mode currents and isolation before layout.
See ../calculations/Power.md for unresolved faults. No release or layout authorization.
