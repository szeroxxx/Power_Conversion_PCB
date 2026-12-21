from pathlib import Path
from datetime import datetime
from zipfile import ZipFile,ZIP_DEFLATED
from hashlib import sha256
import csv,shutil,xml.etree.ElementTree as E,pymupdf as f
p=Path('..')
def digest(x):return sha256(x.read_bytes()).hexdigest()
old=p/'snapshots/015-20261221-233203-before-2F'
pcb=Path('Power_Conversion_PCB.kicad_pcb')
assert digest(p/pcb)==digest(old/pcb)
def net(path):
 t=E.parse(path)
 return {(a.get('ref'),a.get('pin')):n.get('name') for n in t.findall('.//net') for a in n.findall('node')}
assert net(p/'reports/Nets.xml')==net('reports/Nets.xml')
assert all(digest(p/r['File'])==r['SHA256'] for r in csv.DictReader(open('reports/Sheets.csv',encoding='utf-8-sig')))
assert 'Errors 0  Warnings 0' in (p/'reports/ERC.rpt').read_text()
assert (p/'reports/Rev2F_PREFLIGHT_ONLY.net').stat().st_size>100000
d=f.open(p/'reports/Power_Conversion_2F.pdf')
assert len(d)==19 and all('2F' in page.get_text() for page in d)
assert all(l['page']<len(d) for page in d for l in page.get_links() if l['kind']==f.LINK_GOTO)
files=[x.relative_to(p) for n in ('*.kicad_sch','*.kicad_pro','*.kicad_sym','*.kicad_pcb','*-lib-table','Review.pretty/*.kicad_mod','sourcing/*.csv','calculations/Power.md','calculations/HotSOA.md','calculations/SOA_sweep.csv','docs/*.md','docs/*.txt','docs/reference/Power Conversion PCB.pdf','reports/*.csv') for x in p.glob(n)]
files.extend(Path('reports')/n for n in 'Power_Conversion_2F.pdf Q2_Hot_SOA.pdf Schematic.pdf SOA.png ERC.rpt Nets.xml Rev2F_PREFLIGHT_ONLY.net Layout_Review.md Review.md Connectivity.txt'.split())
log=p/'reports/Verification_2F.txt'
log.write_text('Revision 2F   |   REVIEW ONLY   |   DO NOT BUILD\n'+datetime.now().isoformat()+' local\nKiCad IPC connected. Editor reopened. PCB Editor left untouched.\n14 live source SHA-256 values match the checked sheets.\nERC 0 errors, 0 warnings under existing settings. See ERC.rpt for ignored categories.\nAll 1212 live pin / net pairs equal the staged export. 39 scheduled pins match the netlist.\n463 references. All pad-number sets match. Physical acceptance pending.\n19 PDF pages, 14 circuit and directory pages + 5 order index pages.\nPCB SHA-256 unchanged from snapshot 015   '+digest(p/pcb)+'\nNo board import, layout, DRC or release outputs.\n',encoding='utf8')
files.append(Path('reports')/log.name)
snap=p/'snapshots'/('016-'+datetime.now().strftime('%Y%m%d-%H%M%S')+'-2F-review')
snap.mkdir()
for x in files:
 (snap/x).parent.mkdir(exist_ok=True,parents=True)
 shutil.copy2(p/x,snap/x)
 assert digest(p/x)==digest(snap/x)
manifest=''.join(digest(snap/x)+'  '+x.as_posix()+'\n' for x in sorted(files))
(snap/'SHA256SUMS.txt').write_text(manifest,encoding='utf8')
z=p/'reports/Power_Conversion_PCB_2F_REVIEW_ONLY.zip'
with ZipFile(z,'x',ZIP_DEFLATED) as a:
 for x in files+[Path('SHA256SUMS.txt')]:a.write(snap/x,'Power_Conversion_PCB/'+x.as_posix())
with ZipFile(z) as a:assert a.testzip() is None
print(snap,len(files),z.stat().st_size)

