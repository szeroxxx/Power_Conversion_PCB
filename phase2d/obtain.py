import requests,pymupdf as f,concurrent.futures as cf,pathlib,sys
def get(v):
 n,url=v.split('=',1) if '=' in v else (v,'https://www.ti.com/lit/ds/symlink/'+v+'.pdf')
 try:
  b=requests.get(url,timeout=12).content;d=f.open(stream=b,filetype='pdf');txt=[' '.join(p.get_text().split()) for p in d]
  if 'Access Denied' in txt[0]:raise ValueError('blocked')
  pathlib.Path('evidence/'+n+'.pdf').write_bytes(b)
  pathlib.Path('evidence/'+n+'.txt').write_text('\n'.join(txt),encoding='utf8')
  print(n,len(d),txt[0][:65])
 except Exception as e:print(n,str(e)[:65])
with cf.ThreadPoolExecutor(8) as pool:list(pool.map(get,sys.argv[1:]))
