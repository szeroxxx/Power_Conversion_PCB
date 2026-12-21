from pathlib import Path
import shutil,hashlib,sys
p=Path('..');b=p/'snapshots/015-20261221-233203-before-2F'
assert not list(p.glob('*.kicad_sch.lck'))
manifest={x:h for h,x in [l.split('  ',1) for l in (b/'SHA256SUMS.txt').read_text().splitlines()]}
for x,h in manifest.items():
 assert hashlib.sha256((p/x).read_bytes()).hexdigest()==h,x
files=list(Path('.').glob('*.kicad_sch'))+[Path('Review.kicad_sym')]+list(Path('Review.pretty').glob('*.kicad_mod'))+list(Path('sourcing').glob('*.csv'))+[Path(x) for x in ['calculations/Power.md','docs/Architecture.md','docs/Matrix.md','reports/Power_Conversion_2F.pdf','reports/Q2_Hot_SOA.pdf','calculations/HotSOA.md','calculations/SOA_sweep.csv','reports/SOA.png','reports/MOSFET_SOA.csv','reports/ConnectorChecks.csv','reports/FootprintVerification.csv','reports/Sheets.csv','reports/Review.md','reports/Layout_Review.md','reports/Connectivity.txt']]
for x in files:
 assert x.is_file() and x.stat().st_size>0,x
 if (p/x).exists():assert (b/x).exists() and (b/x).read_bytes()==(p/x).read_bytes(),x
for x in files:
 if not (p/x).exists() or (p/x).read_bytes()!=x.read_bytes():shutil.copy2(x,p/x)
assert (p/'Power_Conversion_PCB.kicad_pcb').read_bytes()==(b/'Power_Conversion_PCB.kicad_pcb').read_bytes()
print(len(files),'review files installed')

