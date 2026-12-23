from extract import *
import shutil
pos,boxes,pads=json.load(open('places.json'))
b=p.LoadBoard(str(Path('../snapshots/017-20261222-182110-before-2G/Power_Conversion_PCB.kicad_pcb').resolve()))
b.SetCopperLayerCount(4)
back=set(json.load(open('back.json'))) | {'FD4','FD5','FD6'}
tb=b.GetTitleBlock();tb.SetRevision('2H');tb.SetDate('2026-12-22');tb.SetTitle('6S POWER CONVERSION   /   DESIGN REVIEW')
nets={}
for n in sorted(set(N.values())):
 ni=p.NETINFO_ITEM(b,n);b.Add(ni);nets[n]=ni
print('nets',len(nets),flush=True)
def pt(x,y):return p.VECTOR2I(p.FromMM(x),p.FromMM(y))
def loc(r,x,coord):
 a,c,z=coord;x.SetReference(r);x.SetOrientationDegrees(-z if r in back else z);x.SetPosition(pt(a,c))
 x.Reference().SetVisible(False);x.Value().SetVisible(False)
 b.Add(x)
 if r in back:x.Flip(x.GetPosition(),p.FLIP_DIRECTION_TOP_BOTTOM)
def mechanical(r,fp,x,y):
 a=fpget(fp);a.SetAttributes(a.GetAttributes()|p.FP_BOARD_ONLY|p.FP_EXCLUDE_FROM_POS_FILES|p.FP_EXCLUDE_FROM_BOM);loc(r,a,(x,y,0))
for i,(x,y) in enumerate([(6,24),(234,6),(6,174),(234,174),(6,145),(234,56)]):
 mechanical('H'+str(i+1),'MountingHole:MountingHole_'+('3.2mm_M3' if i<4 else '2.5mm'),x,y)
for i,(x,y) in enumerate([(6,34),(234,45),(234,165)]):mechanical('FD'+str(i+1),'Fiducial:Fiducial_1mm_Mask2mm',x,y)
for i,(x,y) in enumerate([(6,34),(234,45),(234,165)]):mechanical('FD'+str(i+4),'Fiducial:Fiducial_1mm_Mask2mm',x,y)
sheets={s.get('name'):s.findtext('title_block/source') for s in t.findall('.//design/sheet')}
for c in t.findall('.//comp'):
 r=c.get('ref');fp=c.findtext('footprint');x=fpget(fp)
 x.SetValue(c.findtext('value'))
 x.SetAttributes(x.GetAttributes() & ~p.FP_EXCLUDE_FROM_BOM)
 for key in ['Manufacturer','MPN']:
  x.SetField(key,c.findtext('./fields/field[@name="'+key+'"]'))
  x.GetField(key).SetVisible(False)
 x.GetField(p.FIELD_T_DATASHEET).SetText(c.findtext('datasheet') or '')
 pg=c.find('sheetpath');x.SetPath(p.KIID_PATH(pg.get('tstamps')+c.findtext('tstamps')))
 x.SetSheetname(pg.get('names').strip('/'));x.SetSheetfile(sheets[pg.get('names')])
 for a in x.Pads():
  if a.GetNumber():a.SetNet(nets[N[r,a.GetNumber()]])
 loc(r,x,pos[r])
for u,v in [((0,0),(240,0)),((240,0),(240,180)),((240,180),(0,180)),((0,180),(0,0))]:
 x=p.PCB_SHAPE(b);x.SetShape(p.SHAPE_T_SEGMENT);x.SetStart(pt(*u));x.SetEnd(pt(*v));x.SetWidth(p.FromMM(.05));x.SetLayer(p.Edge_Cuts);b.Add(x)
assert len(list(b.GetFootprints()))==len(pos)+12
p.SaveBoard(str(Path('placed.kicad_pcb').resolve()),b)
s=Path('placed.kicad_pcb').read_text(encoding='utf8')
print('placed',len(pos),len(s),flush=True)
Path(base+'.kicad_pcb').write_text(s,encoding='utf8')
