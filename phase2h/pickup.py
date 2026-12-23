from pathlib import Path
import re
b=Path('Power_Conversion_PCB.kicad_pcb')
s=(Path('../snapshots/032-2H-before-pickup')/b).read_text(encoding='utf8')
for a,c in [('(xy 204 99.7) (xy 166 99.7)','(xy 204 99.7) (xy 174.55 99.7) (xy 174.55 98.65) (xy 173.25 98.65) (xy 173.25 99.7) (xy 166 99.7)'),('(xy 170.45 86.4) (xy 170.45 98.8)','(xy 170.45 86.4) (xy 170.45 95.65) (xy 169.52 95.65) (xy 169.52 96.35) (xy 170.45 96.35) (xy 170.45 98.8)'),('(xy 78.55 82.6)\n','(xy 78.55 82.6) (xy 78.55 73.35) (xy 79.45 73.35) (xy 79.45 72.65) (xy 78.55 72.65)\n')]:
 assert s.count(a)==1,(a,s.count(a))
 s=s.replace(a,c)
def fix(m):
 t=m[0];x,y=map(float,re.search(r'\(start ([.\d]+) ([.\d]+)',t).groups())
 if '(width 0.2)' in t and 'F.Cu' in t and (('MOT_CS"' in t and x>=187.6 and y<=105) or ('JET_CS"' in t and x<=60.2 and y<=76.9)):
  print(x,y);return ''
 return t
s=re.sub(r'\n\t\(segment\n.*?\n\t\)',fix,s,flags=re.S)
b.write_text(s,encoding='utf8')
