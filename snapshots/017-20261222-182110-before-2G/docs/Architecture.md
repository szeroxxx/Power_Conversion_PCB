# Power Conversion PCB | Architecture 2F • hot SOA conditional • Do not build
The owner revision [Phase2B.txt](Phase2B.txt) supersedes older targets in Locked.txt. Review alongside [Power.md](../calculations/Power.md) and [Review.md](../reports/Review.md).

    6S Li-ion 28 Ah / 18.0–25.2 V / BMS reference 30 A
      J1 XT90PB -> F1 MAXI 25 A -> LM74700-Q1 and Q1 -> BAT_REV with SMCJ28A
       | BAT_REV -> split sense divider / ground clamp / U23 under U22 / PhotoMOS -> J2 ADC
       + Kelvin 2.30 mΩ -> LM5069-2 and Q2 CSD19536KTT -> VBUS_PROT with 2 x 470 µF 50 V
          | 23.91 A nominal / 27.0 V rising OVLO / auto-restart
          | HS_GOOD -> D6 to D10 -> all five enables, extra motor RC
          + LM5175    JET_19V 19 V -> J3 Jetson 3 A
          + LM5175    MOT_18V 18 V -> J6 J7 J11 J12 motor power 3 A each
          |   + Each protected motor supply -> brake resistor -> switched drain to MGND
          |   + J16 through J19 each connect one external HSC2004R7J
          + LM76005   MCU_9V  9 V -> J4 STM32 1 A
          + LM76005   LOGIC_5V  5 V -> J8 J9 J10 J13 J14 driver logic + J15 ultrasonic
          |                         0.5 A per output / 3 A total
          + LM76005   LED_5V  5 V -> J5 NeoPixel 4 A continuous

All 13 power outputs use TPS259470ARPWR auto-retry. Approximate thresholds are 3.6 A compute and motors, 1.3 A STM32, 0.65 A logic and sensor, 4.5 A LED. See connector schedule for new reference assignments. Voltage targets are converter setpoints. Account for switch and cable drops.

## Return strategy
Motor converter and motor-power branches return on MGND to NT1 at bulk negative. Jetson, ADC, STM32, driver logic, sensors and LED use GND. Keep the LED return separate from the ADC reference corridor. Do not force fast switching currents through the star or across plane cuts. Use local bypass loops. Verify driver modules, chassis, USB and cable shields do not create a second ground join. No galvanic-isolation conclusion yet. The ADC optical contact is a signal disconnect, not system isolation.


The 2F layout basis supersedes earlier targets. 20 A continuous input, 23.91 A nominal electronic limit. Q2 is present. Prove the maximum case temperature and retry envelope before release. Keep resistor chassis electrically insulated. Each brake load returns only to its own switch. Keep the loop local and do not connect switched pins to ground. See the review for demonstrated limits and open fault paths.
