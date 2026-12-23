from pathlib import Path
import shutil,zipfile,hashlib,datetime,os
R=Path('..').resolve()
bk=next((R/'snapshots').glob('027-*'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
base='Power_Conversion_PCB'
for i in bk.rglob('*'):
 if i.is_file() and i.name!='SHA256SUMS.txt':assert sha(i)==sha(R/i.relative_to(bk)),i
for x in Path('.').glob('*.kicad_sch'):assert sha(x)==sha(R/x)
updates=[Path(base+'.kicad_pro'),Path(base+'.kicad_pcb')]+[p for p in Path('reports').rglob('*') if p.is_file() and not p.name.startswith('temp') and p.name!='Nets.xml']
updates+=[Path('calculations')/f for f in ['Copper.csv','BusDrop.csv','PathDrop.csv','Spreading.csv','Thermal.csv','HotSOA.md']]
updates+=list(Path('docs').glob('*.md'))+[Path('sourcing')/f for f in ['BOM.csv','Purchase.csv','Connectors.csv']]
for p in updates:
 assert p.exists() and p.stat().st_size>0,p
 if (R/p).exists():assert (bk/p).exists(),p
snap=R/'snapshots'/('033-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S')+'-2H-post-route-DRC')
snap.mkdir()
def cp(src,p):
 dst=snap/p;dst.parent.mkdir(exist_ok=True,parents=True);shutil.copy2(src,dst);assert sha(dst)==sha(src)
for p in updates:cp(p,p)
for p in [*Path('.').glob('*.kicad_sch'),Path('Review.kicad_sym'),Path('fp-lib-table'),Path('sym-lib-table'),*Path('Review.pretty').glob('*'),*Path('Review.3dshapes').glob('*')]:cp(R/p,p)
for n in ['calculations/Power.md','sourcing/DatasheetAudit.csv','sourcing/Recheck.csv','docs/Matrix.md','docs/PDF-analysis.md','docs/reference/Power Conversion PCB.pdf','reports/Power_Conversion_2G.pdf','reports/Rev2G.net','reports/Nets.xml','reports/Prototype.md','reports/NoConnects.csv','reports/MOSFET_SOA.csv','reports/Q2_Hot_SOA.pdf','reports/ERC_review.csv','reports/strict-erc.json','reports/Sheets.csv']:
 cp(R/n,n)
for p in (R/'calculations').glob('*.csv'):
 if not (snap/'calculations'/p.name).exists():cp(p,p.relative_to(R))
for n in ['field.py','mesh.py','bus.py','netsh.py','physical.py','utilh.py','place.py','auditboard.json','sides.json']:
 cp(Path(n),Path('analysis')/n)
(snap/'README.md').write_text('# 6S Power Conversion PCB · 2H\n\n[Engineering record](reports/Layout_Review.md) · [Drawing set](reports/Review_2H.pdf) · [BOM](sourcing/BOM.csv) · [Change log](docs/ChangeLog.md)\n\nOpen Power_Conversion_PCB.kicad_pro in KiCad 10. The circuit stays at 2G. The board and review documents are 2H. No release data. Analysis scripts are archived with the source read-back for traceability.\n',encoding='utf8')
(snap/'SHA256SUMS.txt').write_text(''.join(sha(i)+'  '+i.relative_to(snap).as_posix()+'\n'for i in sorted(snap.rglob('*')) if i.is_file()),encoding='utf8')
z=R/'reports'/'Power_Conversion_PCB_2H_REVIEW_ONLY.zip'
with zipfile.ZipFile(z,'x',zipfile.ZIP_DEFLATED,compresslevel=5)as f:
 for i in snap.rglob('*'):
  if i.is_file():f.write(i,'Power_Conversion_PCB/'+i.relative_to(snap).as_posix())
with zipfile.ZipFile(z)as f:
 assert f.testzip()==None
 print(len(f.namelist()),z.stat().st_size,sha(z))
for p in updates:
 dst=R/p
 if dst.exists():assert sha(dst)==sha(bk/p)
 dst.parent.mkdir(exist_ok=True,parents=True)
 tmp=dst.with_name(dst.name+'.pending-2H')
 assert not tmp.exists()
 shutil.copy2(snap/p,tmp)
 os.replace(tmp,dst)
 assert sha(dst)==sha(snap/p)
print(snap,len(updates),sha(R/(base+'.kicad_pcb')))
