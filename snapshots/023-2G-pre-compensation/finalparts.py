from pathlib import Path
p=Path('Review.pretty/Star_8mm.kicad_mod');p.write_text(p.read_text().replace('(start -1 0)(end 1 0)(stroke(width 7.9)','(start -0.1 0)(end 0.1 0)(stroke(width 7.8)'))
p=Path('Review.pretty/Keystone_3581_MAXI_REVIEW.kicad_mod');p.write_text(p.read_text().replace('oval 3.12 0.81','oval 3.72 1.10').replace('rounded slot study only - verify rectangular-tab corner fit','3.72 x 1.10 finished obround for rectangular tabs'))
p=Path('Review.pretty/TI_CSD19536KTT_KTT0002A.kicad_mod')
s=p.read_text()
if '(model ' not in s:
 s=s.rstrip()[:-1]+'''(model "${KICAD10_3DMODEL_DIR}/Package_TO_SOT_SMD.3dshapes/TO-263-3_TabPin2.step"(offset(xyz 0.75 0 0))(scale(xyz 1 1 1))(rotate(xyz 0 0 0)))(model "${KICAD10_3DMODEL_DIR}/Heatsink.3dshapes/Heatsink_AAVID_573300D00010G_TO-263.step"(offset(xyz 0 0 0))(scale(xyz 1 1 1))(rotate(xyz 0 0 90))))'''
 p.write_text(s)

