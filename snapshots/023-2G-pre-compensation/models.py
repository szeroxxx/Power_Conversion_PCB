import re,requests,concurrent.futures
from pathlib import Path
s=Path('placed.kicad_pcb').read_text(encoding='utf8')
k=Path('C:/Program Files/KiCad/10.0/share/kicad/3dmodels')
p=Path('Review.3dshapes');p.mkdir(exist_ok=True)
def fetch(x):
 if (k/x).exists():return
 for url in ('https://gitlab.com/kicad/libraries/kicad-packages3D/-/raw/master/','https://gitlab.com/kicad/libraries/kicad-packages3D/-/raw/10.0/','https://raw.githubusercontent.com/KiCad/kicad-packages3D/master/'):
  try:
   a=requests.get(url+x,timeout=14)
   if b'ISO-10303-21' in a.content[:100]:
    (p/Path(x).name).write_bytes(a.content);print(x,len(a.content),flush=True);return
  except Exception as e:continue
 print('missing',x,flush=True)
with concurrent.futures.ThreadPoolExecutor(6) as e:list(e.map(fetch,sorted(set(re.findall(r'\(model "\$\{KICAD10_3DMODEL_DIR\}/([^"]+)',s)))))

