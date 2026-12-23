from pathlib import Path
import hashlib,shutil,zipfile,json,pymupdf as f
src=Path.cwd();root=src.parent;assert root.name=='Power_Conversion_PCB' and src.name=='phase2g'
baseline=root/'snapshots/017-20261222-182110-before-2G';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
for s in (baseline/'SHA256SUMS.txt').read_text(encoding='utf-8-sig').splitlines():
 h,n=s.split('  ',1);assert sha(baseline/n)==sha(root/n)==h,n
for filename in ['strict-drc.json','drc.json']:
 a=json.load(open('reports/'+filename));assert all(a[k]==[] for k in ['violations','unconnected_items','schematic_parity'])
assert 'Errors 0  Warnings 0' in Path('reports/ERC.rpt').read_text()
files=list(Path('.').glob('*.kicad_sch'))+[Path(s) for s in ['Power_Conversion_PCB.kicad_pcb','Power_Conversion_PCB.kicad_pro','sym-lib-table','fp-lib-table','Review.kicad_sym','docs/reference/Power Conversion PCB.pdf']]
for d in ['reports','docs','calculations','sourcing','Review.pretty','Review.3dshapes','reports/views']:
 files.extend(p for p in Path(d).glob('*') if p.is_file() and '2F' not in p.name and p.stem not in ['XT90PB_M_REVIEW','PJ102BH','WSL3637','parity','placement_drc','Locked','Phase2B'])
assert not any(p.suffix in ['.drl','.gbr','.pos'] for p in files)
for p in files:
 if p.suffix=='.pdf':
  q=f.open(p);print(p,len(q));assert len(q)>0
saved=root/'snapshots/026-2G-after-routing-DRC'
saved.mkdir()
for p in files:
 target=saved/p;target.parent.mkdir(exist_ok=True,parents=True);shutil.copy2(p,target)
assert all(sha(p)==sha(saved/p) for p in files)
(saved/'SHA256SUMS.txt').write_text(''.join(sha(p)+'  '+p.as_posix()+'\n' for p in files))
for p in files:
 if (root/p).exists() and sha(root/p)==sha(p):continue
 if (root/p).exists() and not (baseline/p).exists():raise ValueError(p)
for p in files:
 target=root/p
 if target.exists() and sha(target)==sha(p):continue
 target.parent.mkdir(exist_ok=True,parents=True)
 shutil.copy2(saved/p,target)
assert all(sha(root/p)==sha(saved/p) for p in files)
dest=root/'reports/Power_Conversion_PCB_2G_REVIEW_ONLY.zip'
with zipfile.ZipFile(dest,'x',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in files+[Path('SHA256SUMS.txt')]:z.write(saved/p,'Power_Conversion_PCB/'+p.as_posix())
with zipfile.ZipFile(dest) as z:assert z.testzip() is None
print(len(files),dest.stat().st_size)
