# Incoming board audit  /  2G

The 161-file backup 027-20261222-195004-before-2H was checked against the live project and snapshot 026. All the 026 design hashes matched. No schematic edit is required.

* KiCad board read-back gives 240 × 180 mm and four copper layers. 70/35/35/70 µm, FR4 at Dk 4.3, Df 0.02 with 175/1020/175 µm dielectrics and two 10 µm masks.
* All 507 footprints face up. These comprise 446 fitted assemblies, 51 test pads, NT1, six holes and three fiducials. Back has no components or fiducials. L1/L2/L3/L4 segments 2497/0/0/177 and filled zones 72/2/4/13, plus 1172 full-depth vias. Fresh zone refill, parity and DRC give zero errors, warnings or opens. 
* North J1/F1, J4, J6/7 and J16/17. West J2/J3/J5. South J8–15 and J18/19. Edge entry vertical. J12 is close to H4, restrict insulating hardware to 7 mm OD. The Q1, shunt and Q2 cluster at (73,11), (81,10), (100,19) includes an electrically live heatsink. Keep this corridor free under the board. The L1/L2 inductors occupy (65,83) and (184,86). Keep tall parts above and maintain airflow through eFuses and bridge switches.
* L1 and L2 GND and MGND divide at x=138. The 8 mm net tie at (138,28) is the only direct bond. L3 is primarily protected bus and L4 carries the motor and auxiliary trunks. No serial communication pair identified.
* The original single-sided population and missing bottom optical targets fail the new assembly brief. Tight escape routing and crowded programming parts create rework pressure. Existing DRC found no spacing fault using the project defaults. It cannot prove thermal rise, clearance to external cables, contamination performance or hot SOA. Repartition feedback support, protection programming and monitoring with local returns.
