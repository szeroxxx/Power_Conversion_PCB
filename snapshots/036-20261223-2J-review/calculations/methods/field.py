import numpy as np,math,json,scipy.sparse as sp
from scipy.sparse.linalg import spsolve
from scipy.optimize import brentq
from pathlib import Path
# Symmetry plane on trace centre. Node-to-node fluxes integrated over each half cell.
def line(w,pitch=.005,h=.203,t=.070,mask=.01524,dk=4.4):
 def axis(vals):
  z=[0.]
  for e in vals:
   if e<=z[-1]:continue
   if e<.56:z+=list(np.linspace(z[-1],e,int(math.ceil((e-z[-1])/pitch))+1)[1:])
   else:z+=list(z[-1]+np.geomspace(pitch,e-z[-1],46))
  return np.array(z)
 x=axis([w/2,w/2+mask,.55,4]);y=axis([h,h+mask,h+t,h+t+mask,.55,4])
 xx,yy=np.meshgrid(x,y);film=(xx<=w/2)&(yy>=h)&(yy<=h+t)
 dx=np.diff(x);dy=np.diff(y);xc,yc=np.meshgrid(x[1:]-dx/2,y[1:]-dy/2)
 er=np.where(yc<h,dk,np.where((yc<=h+0.03048)|((xc<w/2+mask)&(yc<=h+t+mask)),3.8,1.))
 def calc(er):
  ids=np.arange(xx.size).reshape(xx.shape)
  def avg(m,axis):
   a=np.pad(m,((1,1),(0,0)) if not axis else ((0,0),(1,1)))
   return (a[1:]+a[:-1])/2 if axis==0 else (a[:,1:]+a[:,:-1])/2
  gh=avg(er*dy[:,None],0)/dx;gv=avg(er*dx,1)/dy[:,None]
  r=np.r_[ids[:,:-1].flatten(),ids[:-1].flatten()];c=np.r_[ids[:,1:].flatten(),ids[1:].flatten()];g=np.r_[gh.flatten(),gv.flatten()]
  A=sp.coo_matrix((np.r_[g,g,-g,-g],(np.r_[r,c,r,c],np.r_[r,c,c,r])),shape=(xx.size,xx.size)).tocsr()
  u=film.flatten().astype(float)
  m=np.where(((yy>0)&~film).flatten())[0];u[m]=spsolve(A[m][:,m],-(A@u)[m])
  return 2*np.sum(g*(u[r]-u[c])**2)*8.8541878128e-12
 a=calc(er);b=calc(er*0+1)
 return 1/(299792458*math.sqrt(a*b)),a/b,a*1e12,b*1e12
w=brentq(lambda z:line(z,.007)[0]-50,.16,.5,xtol=.0001)
w=round(w,3);d={str(x):line(w,x) for x in [.007,.004,.0025]};d['width']=w
print(d);json.dump(d,open('reports/field.json','w'))
