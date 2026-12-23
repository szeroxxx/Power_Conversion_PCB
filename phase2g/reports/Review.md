# Power conversion PCB  /  2G

[Review drawings](Review_2G.pdf) · [Indexed schematic](Power_Conversion_2G.pdf) · [Layout and checks](Layout_Review.md) · [Changes](../docs/ChangeLog.md) · [Power](../calculations/Power.md) · [Prototype plan](Prototype.md)

Revision 2G  |  KiCad native XML vs reloaded filled board
498 schematic references = 498 on-board BOM references = 498 matched PCB references. 507 footprints including H1-H6 and FD1-FD3.
1310 distinct numbered pins, 1418 numbered pad shapes, 298 net names including 58 explicit no-connects, 240 functional nets.
0 reference, MPN, footprint or pin-net discrepancies, 0 DNP. All 47 connector pins match the independent harness map.
2674 segments, 1172 vias. Minimum projected courtyard gap 0.1 mm. 42 simplified component models.
No electrical credit for mechanical NPTH, unnumbered paste or fiducials. HS1 shares Q2 copper. F1 uses the holder footprint.

## Model check and release limits

The [model envelope report](ModelBounds.csv) uses transformed 3D mesh bounds for 446 fitted reference assemblies including F1 and Q2. Pairwise axis-aligned bounding boxes give zero overlaps. The STEP representation of C4/C5 is scaled in height to the 22 mm maximum seated envelope. Generic or simplified shapes, local WRL models and the absence of harnesses limit the scope of this result. No check of physical cable bends, full insertion/tool paths or manufacturing tolerances is implied.

[Purchase exceptions](../sourcing/Recheck.csv) include 28 of 107 lines without a complete distributor code, indexed price and enough indicated stock. All supplier values are search-index observations that can be stale or reflect packaging alternatives. Confirm actual exact-part listings before ordering. An empty field means unverified. Neither a search link nor a cached price represents an offer.

Independent OEM dimensional sign-off, hot fault and external BMS coordination, real pulse behavior, loop measurements, local heat and copper qualification remain outside the CAD checks. Do not order boards, assemble or energize from this review alone.
