import struct,json
f=open('clearance.glb','rb');f.read(12);l,tag=struct.unpack('II',f.read(8));a=json.loads(f.read(l));nodes=a['nodes']
from place import pos,back,collections,Path,re
from utilh import out
import sys,itertools
sys.path.insert(0,'.deps')
import numpy as np
from scipy.spatial.transform import Rotation as R
def shape(i,M):
 n=nodes[i]
 U=np.eye(4);U[:3,:3]=R.from_quat(n.get('rotation',[0,0,0,1])).as_matrix()@np.diag(n.get('scale',[1,1,1]));U[:3,3]=n.get('translation',[0,0,0])
 if 'matrix' in n:U=np.reshape(n['matrix'],(4,4)).T
 Y=M@U
 if 'mesh' in n:
  for p in a['meshes'][n['mesh']]['primitives']:
   d=a['accessors'][p['attributes']['POSITION']]
   yield from (np.array([list(pt)+[1] for pt in itertools.product(*zip(d['min'],d['max']))])@Y.T)[:,:3]*1000
 for j in n.get('children',[]):yield from shape(j,Y)
geom=collections.defaultdict(list)
for i in nodes[0]['children']:geom[nodes[i]['name']].extend(shape(i,np.eye(4)))
print(len(geom))
P,V,T=json.load(open('auditboard.json'))
for r,(x,y,z) in pos.items():
 if r in geom or r.startswith(('TP','NT')):continue
 fi=P[r][3][0].replace('${KIPRJMOD}','.')
 s=Path(fi).read_text()
 for t,k in re.findall('translation ([-0-9. ]+) children .*?size ([-0-9. ]+) }',s):
  o=np.array(t.split(),float);w=np.array(k.split(),float)
  for v in itertools.product([-1,1],repeat=3):
   u,b,h=(o+w*v/2)*2.54
   xx,yy,hh=R.from_euler('z',z,degrees=True).apply([u,b,h])
   geom[r].append([x+xx,1.511+hh,y-yy])
print(len(geom))
env={r:np.array([np.min(pts,0),np.max(pts,0)]) for r,pts in geom.items()}
hits=[]
for (r,u),(k,v) in itertools.combinations(env.items(),2):
 d=np.minimum(u[1],v[1])-np.maximum(u[0],v[0])
 if np.min(d)>.001:hits.append([r,k,d.round(3)])
print('overlaps',len(hits),hits[:10]);print({k:env[k].round(2) for k in ['F1','Q2','C4','J1','J6','R1','L1']})
boardZ=round(float(np.median([nodes[i]['translation'][1]*1000 for i in nodes[0]['children'] if nodes[i]['name'].startswith('R') and nodes[i]['name'] not in back])),4)
print('boardZ',boardZ)
out('reports/ModelBounds',[dict(Ref=k,Model='Approximate' if '.wrl' in P[k][3][0] else 'Library STEP',Xmin=round(u[0,0],3),Xmax=round(u[1,0],3),Ymin=round(u[0,2],3),Ymax=round(u[1,2],3),Side='BOTTOM' if k in back else 'TOP',Height_mm=round(-u[0,1] if k in back else u[1,1]-boardZ,3),Zmin=round(u[0,1],3),Zmax=round(u[1,1],3),BroadPhase=','.join(b if k==a else a for a,b,d in hits if k in [a,b]) or 'Clear') for k,u in env.items()])
