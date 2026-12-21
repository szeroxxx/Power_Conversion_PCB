import pymupdf as f, requests, concurrent.futures, pathlib, bs4
def get(item):
 n,url=item
 try:
  r=requests.get(url,timeout=16)
  if r.content[:4]!=b'%PDF':
   print(n,r.status_code,len(r.content),[str(a.get('href'))[:140] for a in bs4.BeautifulSoup(r.content,'html.parser').select('a[href]') if '.pdf' in str(a.get('href'))][:4]);return
  d=f.open(stream=r.content,filetype='pdf')
  print(n,len(d),' '.join(d[0].get_text().split())[:75])
  if len(d[0].get_text())<300 and 'denied' in d[0].get_text().lower():return
  pathlib.Path('evidence/'+n+'.pdf').write_bytes(r.content)
  pathlib.Path('evidence/'+n+'.txt').write_text('\n'.join(' '.join(p.get_text().split()) for p in d),encoding='utf8')
 except Exception as e:print(n,str(e)[:80])
def run(items):
 with concurrent.futures.ThreadPoolExecutor(7) as pool:list(pool.map(get,items.items()))
if __name__=='__main__':run({
'Keystone':'https://www.keyelco.com/product-pdf.cfm?p=14835',
'K2':'https://www.mouser.com/datasheet/2/215/3581-3049887.pdf',
'K3':'https://www.keyelco.com/product.cfm/product_id/14835',
'BSC016':'https://www.infineon.com/dgdl/Infineon-BSC016N06NS-DataSheet-v02_06-EN.pdf?fileId=db3a3043353fdc160135532b353c483c',
'BSC2':'https://www.infineon.com/assets/row/public/documents/24/49/infineon-bsc016n06ns-datasheet-en.pdf?fileId=db3a3043353fdc160135532b353c483c',
'XT90':'https://www.china-amass.net/uploads/25.XT90PB-M-SPEC-2025V0.pdf',
'XT30':'https://www.china-amass.net/xt30upb-m-product/',
'Bourns':'https://www.bourns.com/docs/product-datasheets/csi2h-2512.pdf',
'R6':'https://www.yageogroup.com/component-documentation/download/specsheet/RT0603BRD0723K2L',
'M1':'https://www.molex.com/content/dam/molex/molex-dot-com/products/automated/en-us/salesdrawingpdf/392/3928/39281023_sd.pdf',
'M2':'https://www.molex.com/content/dam/molex/molex-dot-com/products/automated/en-us/salesdrawingpdf/430/43045/430450212_sd.pdf',
'MAXI':'https://m.littelfuse.com/~/media/automotive/datasheets/fuses/automotive-fuses/littelfuse_maxi_32v_blade_fuses.pdf'})
