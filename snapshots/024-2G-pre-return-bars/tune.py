import json,subprocess,sys,random,pathlib,shutil
random.seed(9)
best=999
for z in range(int(sys.argv[1])):
 subprocess.run(['python','jobs.py'],stdout=subprocess.DEVNULL,check=True)
 p=subprocess.run(['.\\route.exe'],capture_output=True,text=True,check=True)
 pathlib.Path('results.log').write_text(p.stdout)
 a=[int(l.split()[1]) for l in p.stdout.splitlines() if l.startswith('MISS')]
 n,j,m=json.load(open('jobs.json'));d=json.load(open('order.json'))
 print(z,len(a),a[:8],flush=True)
 if len(a)<best:
  best=len(a)
  for name in ['routes.txt','order.json','results.log']:shutil.copy2(name,'best'+name)
 if not a:break
 for i in a:d[str(i)]=round(max(.16,min(2.3,j[i-1][0])-random.uniform(.18,.87)),3) if j[i-1][0]>.3 else round(random.uniform(1.3,2.6),3)
 json.dump(d,open('order.json','w'))

