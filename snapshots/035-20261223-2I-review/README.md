# Power Conversion PCB • Revision 2I

**Engineering hold. No fabrication or power-up release.**

Start with the [independent review](reports/Independent_Review_2I.md) and [requirement matrix](reports/Requirement_Traceability_Matrix_2I.csv). Seven design gates fail and 34 checks lack complete evidence. KiCad 10.0.9 checks alone cannot qualify this hardware.

|Review material|Supporting records|
|---|---|
|[Schematic](reports/Power_Conversion_2I.pdf) · [Board review](reports/Review_2I.pdf)|[Changes](docs/ChangeLog.md) · [Layout](reports/Layout_Review.md)|
|[Power](calculations/Power.md) · [SOA and thermal](calculations/HotSOA.md)|[Qualification plan](reports/Prototype.md)|
|[BOM](sourcing/BOM.csv) · [Connectors](sourcing/Connectors.csv)|[Order groups](sourcing/Purchase.csv) · [Footprints](reports/FootprintVerification.csv)|
|[ERC](reports/ERC.rpt) · [DRC](reports/DRC.rpt)|[Strict warning review](reports/ERC_review.csv) · [Pin map](reports/PinSweep.csv)|

Open Power_Conversion_PCB.kicad_pro with KiCad 10 and its standard libraries. The current design uses project-local Review symbols, footprints and model substitutes. Working scripts and historical exports in earlier phase directories are historical, including prior readiness claims. Only the 2I snapshot manifest defines this review. No fabrication outputs are included in the review package.
