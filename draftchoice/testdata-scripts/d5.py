# batch 5: every fill pattern that testdata/ has not
NAMES=('HORIZ VERTICAL CROSS RIGHT SLASH STICH WAFFLE BW3% BW6% BW13% BW38% BW50% BW63% BW75% BW88% BW93% DASH PLUS BOX GRID1 GRID2 WAVE1 WAVE2 WEAVE '
 'CROSS2 FDOLMITE HORIZ1 HORIZ2 HYNCMB2 WEBWORK DOLO2 DSLASH2 CHECK1 SQUARE XWEAVE BDOTS').split()
def fills(s,names):
    for i,n in enumerate(names):
        x,y=20+(i%4)*60,130-(i//4)*55; fill(s,n); box(s,f'{x},{y}',f'{x+40},{y+40}')
    fill(s)
D=[(f'F0{k+1}',f'fills-{k+1}',lambda s,k=k:fills(s,NAMES[12*k:12*k+12]),None) for k in range(3)]
