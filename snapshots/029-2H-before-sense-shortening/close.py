from compare import *
base=Path('../snapshots/017-20261222-182110-before-2G')
def write(file,s):Path(file).write_text(s,encoding='utf8')
a=(base/'docs/Matrix.md').read_text(encoding='utf-8-sig')
mat="""# 2G  /  Requirements and evidence

The three-page [brief](reference/Power%20Conversion%20PCB.pdf) and [original analysis](PDF-analysis.md) are retained. The owner's 2G instructions supersede the earlier sourcing, connector and approval constraints. External loads are design targets. Validation uses [the test sequence](../reports/Prototype.md).

PDF ID | Requirement | 2G implementation | Evidence and limits
---|---|---|---
"""
links=['01,11 • 18–25.2 V, 20 A input / 30 A BMS','J1 Molex 768290006 with 1700010106','02,06 • J3 19 V 3 A','03,07,08,12,13 • four 18 V 3 A outputs','04,06 • J4 9 V 1 A','04,09,10 • J8–10,13,14 separate 0.5 A logic','10 • J15 5 V 0.5 A','05,06 • J5 5 V 4 A','05,11 • J2 protected signal','01 • F1 Q1 D1 R1 Q2','06–10 • 13 eFuses, dump switches','NT1, two return planes','Power and cooling tables','J1–19 and 51 test pads','107 grouped procurement lines','317 W output budget','14 sheets plus 4-layer board','Bench procedure']
ids='B1 B2 J M S D U L A P F G T C E W K V'.split()
for line in a.splitlines():
 key=line.split(' /')[0]
 if key not in ids:continue
 s=links[ids.index(key)]
 evidence='[Power](../calculations/Power.md)' if key not in ['K','V','C','E','G','B2'] else {'K':'[Layout review](../reports/Layout_Review.md). Manufacturing excluded by instruction.','V':'[Test plan](../reports/Prototype.md)','C':'[Pins](../sourcing/Connectors.csv)','E':'[Purchase](../sourcing/Purchase.csv). Stock snapshots incomplete.','G':'[Diagram](../reports/views/Returns.png). External bonds must be controlled.','B2':'[Harness map](../reports/ConnectorChecks.csv). New pin assignment.'}[key]
 mat+=' | '.join(line.split('|')[:2])+f' | {s} | {evidence}\n'
assert mat.count(' | ' )>=54
write('docs/Matrix.md',mat)
write('docs/Architecture.md','''# 2G  /  Power and returns

![Power flow and returns](../reports/views/Returns.png)

See [layout review](../reports/Layout_Review.md) for the split boundary, chassis strategy and external ground restrictions. [Thermal and protection calculations](../calculations/Power.md) set the permitted load profiles. TP51 adds a BAT_REV probe after the ideal diode.
''')
purchase=rd('sourcing/Purchase')
supply=[r for r in purchase if not (r['IndexedPrice1'] and r['DistributorSKU'] and r['IndexedQty'] and int(r['IndexedQty'].replace(',',''))>=int(r['Qty']))]
out('sourcing/Recheck',supply)
print('supply exceptions',len(supply))
vol=rd('reports/ModelBounds');assert len(vol)==446 and all(x['BroadPhase']=='Clear' for x in vol)
extra="""
## Model check and release limits

The [model envelope report](ModelBounds.csv) uses transformed 3D mesh bounds for 446 fitted reference assemblies including F1 and Q2. Pairwise axis-aligned bounding boxes give zero overlaps. The STEP representation of C4/C5 is scaled in height to the 22 mm maximum seated envelope. Generic or simplified shapes, local WRL models and the absence of harnesses limit the scope of this result. No check of physical cable bends, full insertion/tool paths or manufacturing tolerances is implied.

[Purchase exceptions](../sourcing/Recheck.csv) include %d of %d lines without a complete distributor code, indexed price and enough indicated stock. All supplier values are search-index observations that can be stale or reflect packaging alternatives. Confirm actual exact-part listings before ordering. An empty field means unverified. Neither a search link nor a cached price represents an offer.

Independent OEM dimensional sign-off, hot fault and external BMS coordination, real pulse behavior, loop measurements, local heat and copper qualification remain outside the CAD checks. Do not order boards, assemble or energize from this review alone.
"""%(len(supply),len(purchase))
review=Path('reports/Layout_Review.md').read_text(encoding='utf-8-sig').split('## Model check')[0]+extra
write('reports/Layout_Review.md',review)
write('reports/Review.md','''# Power conversion PCB  /  2G

[Review drawings](Review_2G.pdf) · [Indexed schematic](Power_Conversion_2G.pdf) · [Layout and checks](Layout_Review.md) · [Changes](../docs/ChangeLog.md) · [Power](../calculations/Power.md) · [Prototype plan](Prototype.md)

'''+st+extra)
write('reports/Verification_2G.txt',st+'\nDefault ERC 0 / 0. Strict ERC 19 warnings listed in ERC_review.csv. Default and strict DRC 0 / 0.\n446 assembled component envelopes. Zero pairwise bounding-box overlaps.\nNo release files.\n')

