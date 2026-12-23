from pathlib import Path
exec(Path('mesh.py').read_text(encoding="utf-8-sig").split('import numpy')[0])
from nets import out
A=[]
for a in rd('calculations/PathDrop'):
 name=a['Net'];n=next(h[2] for h in pads if h[2].split('/')[-1]==name)
 S=[h for h in pads if h[2]==n];start=a['Source'];loads=a['Loads'].split('/')
 def mean(r):
  z=[h for h in S if h[0]in r.split('/')]
  return [sum((h[j]+h[j+2])/2 for h in z)/len(z) for j in [3,4]]
 x,y=mean(start);u,v=max(map(mean,loads),key=lambda t:math.dist(t,[x,y]))
 dx,dy=u-x,v-y;L=math.hypot(dx,dy);dx/=L;dy/=L
 layers={}
 for l in ['F.Cu','In1.Cu','In2.Cu','B.Cu']:
  parts=[metal.get((n,l),Polygon())]+[LineString([(a0,b0),(a1,b1)]).buffer(w/2)for k,ll,a0,b0,a1,b1,w in T if k==n and ll==l]
  parts.extend(box(x0,y0,x1,y1)for r,num,k,x0,y0,x1,y1,h,dr,circ in S if h or l==('B.Cu' if r in back else 'F.Cu'))
  layers[l]=unary_union(parts)
 cuts=[]
 for i in range(1,math.ceil(L/.2)):
  X=x+.2*i*dx;Y=y+.2*i*dy
  line=LineString([(X-dy*310,Y+dx*310),(X+dy*310,Y-dx*310)])
  widths=[g.intersection(line).length for g in layers.values()]
  cuts.append((sum(w*t for w,t in zip(widths,[.07,.03,.03,.07])),X,Y,*widths))
 if not cuts:continue
 area,X,Y,*W=min(cuts)
 A.append(dict(Net=name,Source=start,To=a['Loads'],Cross_x=round(X,3),Cross_y=round(Y,3),F_mm=round(W[0],3),In1_mm=round(W[1],3),In2_mm=round(W[2],3),B_mm=round(W[3],3),Section_mm2=round(area,5),Note="Gross parallel metal across whole section. See PathDrop for current sharing."))
out('calculations/Sections',A)
print(A[0],A[3])

