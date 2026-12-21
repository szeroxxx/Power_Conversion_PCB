from pathlib import Path
lib=Path('Review.pretty')
def rect(x,y,w,h,lay='F.Fab',pen=0.1):
 return f'(fp_rect(start {x} {y})(end {x+w} {y+h})(stroke(width {pen})(type default))(fill none)(layer "{lay}"))'
def hole(n,x,y,w,h,d):
 return f'(pad "{n}" thru_hole {"circle" if w==h else "oval"}(at {x} {y})(size {w} {h})(drill {d})(layers "*.Cu" "*.Mask"))'
def land(n,x,y,w,h,paste=True):
 layers='"F.Cu" "F.Paste" "F.Mask"' if paste else '"F.Cu"'
 return f'(pad "{n}" smd rect(at {x} {y})(size {w} {h})(layers {layers}))'
def save(name,descr,items,dim,attr='through_hole',tie=''):
 x,y,w,h=dim
 items+=rect(x,y,w,h)+rect(x-.5,y-.5,w+1,h+1,'F.CrtYd',.05)
 data=f'(footprint "{name}"(version 20240108)(generator "pcbnew")(layer "F.Cu")(descr "{descr}")(attr {attr}){tie}(property "Reference" "REF**"(at 0 {y-1.8} 0)(layer "F.SilkS")(effects(font(size 1 1)(thickness 0.15))))(property "Value" "{name}"(at 0 {y+h+1.7} 0)(layer "F.Fab")(effects(font(size 1 1)(thickness 0.15))))'+items+')'
 (lib/(name+'.kicad_mod')).write_text(data,encoding='utf8')
# AMASS drawing 2025V0. Keyed end shown on right in the mechanical view. Electrical ordering is on hold.
save('XT90PB_M_REVIEW','XT90PB-M.G.Y - mechanical study only - polarity and plating on hold',hole(1,0,0,8.4,8.4,6.1)+hole(2,11,0,8.4,8.4,6.1)+'(fp_line(start 13.8 -4.6)(end 15.6 -2.8)(stroke(width 0.2)(type default))(layer "F.Fab"))',(-4.9,-4.95,20.8,10.9))
# 3581 Rev C. Slots centred on the physical terminal axes, 0.81 x 3.12 rectangular callout versus rounded NC routing.
save('Keystone_3581_MAXI_REVIEW','3581 C - rounded slot study only - verify rectangular-tab corner fit', ''.join(hole(n,x,y,5.0,2.35,'oval 3.12 0.81') for n,x in [(1,-11.195),(2,11.195)] for y in (-2.085,2.085)),(-16.825,-4.445,33.65,8.89))
# Two actual terminals. Sense pad extensions are masked. Copper bridges at inner edges preserve separate routed sense nets.
z=''
for i,k in [(1,-1),(2,1)]:
 z+=land(i,k*2.6,0,1.8,3.4)
 z+=land(i+2,k*.58,-2.15,.36,.6,False)
 for a,b,c,d in [(1.85,-.25,.58,-.25),(.58,-.25,.58,-2.15)]:
  z+=f'(fp_line(start {a*k} {b})(end {c*k} {d})(stroke(width 0.3)(type default))(layer "F.Cu"))'
save('CSI2H_2512K_Kelvin','CSI2H-2512K-2L30F - 2 physical lands, separate Kelvin copper takeoffs',z+rect(-3.85,-2.7,7.7,5.4,'F.CrtYd',.05),(-3.175,-1.525,6.35,3.05),'smd','(net_tie_pad_groups "1,3" "2,4")')
file=lib/'CSI2H_2512K_Kelvin.kicad_mod'
file.write_text(file.read_text().replace(rect(-3.675,-2.025,7.35,4.05,'F.CrtYd',.05),'')) 
p=lib/'RPW0010A.kicad_mod'
base=Path('../snapshots/013-20261221-231717-before-2E/Review.pretty/RPW0010A.kicad_mod').read_text()
p.write_text(base.rstrip()[:-1]+rect(-1.55,-1.55,3.1,3.1,'F.CrtYd',.05)+rect(-1,-1,2,2)+'(fp_circle(center -1.48 -1.48)(end -1.36 -1.48)(stroke(width 0.1)(type default))(fill solid)(layer "F.SilkS")))')

