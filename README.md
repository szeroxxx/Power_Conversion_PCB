# Power Conversion PCB • Revision 2J

**Engineering hold. Do not fabricate or energize.** The low-input stress case requires 20.211 A against the 20 A limit. The board requires an independent cooling system with isolated permits on J20. No bypass.

[Independent review](reports/Independent_Review_2J.md) · [82 requirements](reports/Requirement_Traceability_Matrix_2J.csv) · [41 prior open items](reports/Carryover_2J.csv) · [Changes](docs/ChangeLog.md)

|Review|Supporting evidence|
|---|---|
|[15-page schematic](reports/Power_Conversion_2J.pdf) · [Board views](reports/Review_2J.pdf)|[Layout](reports/Layout_Review.md) · [Pin sweep](reports/PinSweep.csv)|
|[Power](calculations/Power.md) · [Thermal and SOA](calculations/HotSOA.md)|[Ports](calculations/Ports.csv) · [Validation plan](reports/Prototype.md)|
|[BOM](sourcing/BOM.csv) · [Connectors](sourcing/Connectors.csv)|[Sourcing](sourcing/Purchase.csv) · [Partial prices](sourcing/CostScreen.csv)|
|[ERC](reports/ERC.rpt) · [DRC](reports/DRC.rpt)|[Strict warning review](reports/ERC_review.csv) · [Footprints](reports/FootprintVerification.csv)|

Open Power_Conversion_PCB.kicad_pro with KiCad 10 and standard libraries. The 036 snapshot manifest identifies the current review. Earlier scripts and unlisted reports belong to previous revisions. No manufacturing release.
