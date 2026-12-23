from nets import *
pos,back,pads=json.load(open('coord.json'));back=set(back)
pos={r:v for r,v in pos.items() if not r.startswith(('FD','H'))}
C,V,P,N=net('reports');m={r:[C[r].findtext('footprint'),V[r],P[r]]for r in C}

