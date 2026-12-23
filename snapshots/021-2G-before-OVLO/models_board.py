modeldir=Path('Review.3dshapes')
def make(name,parts):
 content='#VRML V2.0 utf8\n'
 for x,y,z,w,h,d,color in parts:
  content+='Transform { translation %.5f %.5f %.5f children [ Shape { appearance Appearance { material Material { diffuseColor %s } } geometry Box { size %.5f %.5f %.5f } } ] }\n'%(x/2.54,-y/2.54,z/2.54,color,w/2.54,h/2.54,d/2.54)
 (modeldir/(name+'.wrl')).write_text(content)
def shell(r,w,h,t,col):
 fp=m[r][0];a,bb=d[fp];x=(bb[0]+bb[2])/2;y=(bb[1]+bb[3])/2
 if r=='J1':x=5.7;y=2.85
 if r=='J3':x=0;y=2.75
 if r=='J5':x=0;y=1.5
 parts=[(x,y,1,w,h,2,col)]
 for k in [-1,1]:
  parts+=[(x+k*(w-.8)/2,y,t/2,.8,h,t,col),(x,y+k*(h-.8)/2,t/2,w,.8,t,col)]
 for num,i,j,k,l,*rest in a:
  if num:parts.append(((i+k)/2,(j+l)/2,(t-5)/2,1.0,1.0,t+1,'0.68 0.69 0.64'))
 make(fp.split(':')[1],parts)
for args in [('J1',23.9,14,20,'0.12 0.13 0.14'),('J3',5.4,11,13,'0.93 0.91 0.79'),('J5',6.9,8,11,'0.14 0.15 0.17'),('J6',11.9,8.5,11.5,'0.91 0.88 0.76'),('J16',7.92,8.5,11.5,'0.91 0.88 0.76')]:shell(*args)
for r,w,h,t in [('U9',2,2,.9),('U5',4,6,1),('Q1',6.15,5.15,1.1),('R1',6.35,3.05,1.1)]:
 make(m[r][0].split(':')[1],[(0,0,t/2,w,h,t,'0.13 0.14 0.16'),(-w/2+.45,-h/2+.4,t+.01,.25,.25,.02,'0.79 0.8 0.82')])
make('Keystone_3581_MAXI_REVIEW',[(0,0,7.05,33.65,8.89,14.1,'0.09 0.10 0.12'),(0,0,23.9,29.2,8.8,21.6,'0.52 0.57 0.63')]+[(x,0,6.5,7,6,15,'0.6 0.6 0.56') for x in [-11.195,11.195]])
def model(name):return '(model "${KIPRJMOD}/Review.3dshapes/'+name+'.wrl"(offset(xyz 0 0 0))(scale(xyz 1 1 1))(rotate(xyz 0 0 0)))'
def conv(mm):
 s=mm.group();fp=mm[1].split(':')[-1]
 if not (modeldir/(fp+'.wrl')).exists():return s
 if '(model "' in s:return re.sub(r'\(model "[^"]+"\s+\(offset.*?\n\t\t\)',model(fp),s,flags=re.S)
 return s[:-1]+model(fp)+')'
brd=re.sub(r'\(footprint "([^"]+)".*?\n\t\)',conv,brd,flags=re.S)

