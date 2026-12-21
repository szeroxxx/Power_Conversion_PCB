from pathlib import Path
import zipfile,csv,re
def edit(n,pairs):
 p=Path(n);s=p.read_text(encoding='utf-8-sig')
 for x,y in pairs:s=s.replace(x,y)
 p.write_text(s,encoding='utf-8')
edit('calculations/Power.md',[('Phase 2B | Power and protection review','Revision 2C | Power and protection review'),('GRM31CR72A104KA01L','C1206C104J1RACTM'),('WSLP2512R0030FEA','WSLP25123L000FEA'),('RT0603BRD0717R4L','PATT0603E17R4BGTS'),('RT0603BRD0714R0L','PATT0603E14R0BGTS'),('Exact Yageo RT series codes','Yageo RT and Vishay PATT order codes'),('## 01 | Battery path','BUS in these calculations denotes VBUS_PROT. REV denotes BAT_REV. Revision 2C uses WFMA2512R0130FEA and two PA2512FKM7T0R007E for the respective 13 and 3.5 milliohm average shunts. Values are unchanged. Qualify pulse behaviour, TCR, thermal rise, and ceramic bias before approval.\n\n## 01 | Battery path')])
p=Path('docs/Architecture.md')
s=p.read_text(encoding='utf-8-sig').replace('Architecture 2B','Architecture 2C')
for k,v in {'BUS':'VBUS_PROT','REV':'BAT_REV','J_REG':'JET_19V','M_REG':'MOT_18V','S_REG':'MCU_9V','L_REG':'LOGIC_5V','N_REG':'LED_5V'}.items():s=re.sub(r'\b'+k+r'\b',v,s)
p.write_text(s,encoding='utf-8')
edit('docs/Matrix.md',[('Revision 2B','Revision 2C'),('11 A3 pages','11 A2 pages'),('Owner changes are recorded','Read [the PDF analysis](PDF-analysis.md) and the [indexed schematic](../reports/Power_Conversion_2C.pdf). Owner changes are recorded')])
p=Path('reports/Review.md')
s=p.read_text(encoding='utf-8-sig').split('## Release blockers')[1].split('## Files')[0]
p.write_text("""# Schematic review | Revision 2C
No release for fabrication, purchasing or energization.

## How to read this set
Open Power_Conversion_2C.pdf. Select a directory box, then a component reference to jump to a supplier row. The first reference group returns to its sheet. Supply links use named nets. Dots show joined wires. MOSFETs use coincident source pins 1–3, gate 4, common drain pad 5. Test points and the return tie are copper features. All fitted symbols carry an MPN field. Each sheet also has a printed component index. Schematic.pdf is the unmodified 11-page KiCad plot.

## Verification
KiCad 10.0.9 ERC reported zero errors and warnings with the existing project settings. No check severities changed. See ERC.rpt for default ignored categories. Original battery-input errors on the positive battery and downstream of F1 were corrected with explicit supply flags for the external pack and fused path. Flags describe power sourcing to ERC. They do not ensure continuity. All 233 exported groups match the archived input pin sets, including NC pins. No auto-named connected nets remain. XML comparison covers 1,008 pin records and 32 scheduled connector pins. Pad number sets were compared with the installed libraries. This does not prove mechanical compatibility. Every mounted symbol's MPN is present on its plotted sheet. The original drawing and pre-edit ERC are preserved in snapshot 008.

## Procurement
313 SMD placements plus 15 through-hole connectors, two radial bulk capacitors and one through-hole fuse holder. F1 clips into that holder. The harness, copper features and removable fuse are counted separately. Purchase.csv consolidates 79 order codes including harness parts. 77 have Mouser or DigiKey catalogue links. AMASS exact matches are open. Only the IndiaURL column tracks specific India listings. Distributor searches are lookup aids. Stock, delivery to India and lot traceability are unconfirmed. LM5175PWPR is the reel option for LM5175PWP. BSC028N06NSATMA1 is the procurement suffix for the Jetson switch.

Nominal-equivalent component updates for sourcing are marked below. Verify land pattern, package drawing, voltage, pulse, thermal and DC bias data before release.

References | Revision 2C ordering code | Function
---|---|---
C2, C53, C65, C80 | C1206C104J1RACTM | 100 nF, 100 V X7R bypass
R17 | WFMA2512R0130FEA | 13 milliohm shunt
R25 | WSLP25123L000FEA | 3 milliohm pulse shunt
R26, R27 | PA2512FKM7T0R007E | parallel 7 milliohm shunts
R50, R68, R74, R98, R104 | PATT0603E17R4BGTS | 17.4 ohm trim
R56 | PATT0603E14R0BGTS | 14 ohm trim

The owner specified EEU-FR1H471 and the mating connector family. Preserve them here. [Panasonic EEE-FK1H471AM](https://www.digikey.in/en/products/detail/panasonic-industry/EEE-FK1H471AM/1879849) is a possible 470 µF 50 V SMD alternative only. A change requires new pads, ripple, ESR, lifetime and temperature qualification.

## Release blockers"""+s+"""
## Version control
Do not regenerate the schematic with legacy build.py or phase2b scripts. Work from the root project. Staging files are excluded from the portable package. Preserve snapshot 009 before any further design changes.
""",encoding='utf-8')
snap=Path('snapshots/009-rev2C-schematic')
snap.mkdir()
import shutil
files=[p for p in Path('.').glob('*') if p.is_file() and p.suffix in ['.kicad_sch','.kicad_pro','.kicad_pcb','.kicad_sym'] or p.name in ['sym-lib-table','fp-lib-table']]
for n in ['Review.pretty','docs','reports','sourcing','calculations']:
 files.extend(p for p in Path(n).rglob('*') if p.is_file() and p.suffix.lower() in ['.md','.pdf','.csv','.kicad_mod','.xml','.rpt','.txt'] and p.name!='fl.pdf' and not (n=='calculations' and p.suffix=='.txt'))
with zipfile.ZipFile('reports/Power_Conversion_PCB_2C.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
 for p in files:
  (snap/p).parent.mkdir(parents=True,exist_ok=True)
  shutil.copy2(p,snap/p)
  if p.parts[0:2]==('docs','reference') and p.name!='Power Conversion PCB.pdf':continue
  z.write(p,'Power_Conversion_PCB/'+p.as_posix())
with zipfile.ZipFile('reports/Power_Conversion_PCB_2C.zip') as z:
 print('ZIP',len(z.namelist()),z.testzip())
 print('sheets',len([s for s in z.namelist() if s.endswith('.kicad_sch')]))
print('saved',len(files))

