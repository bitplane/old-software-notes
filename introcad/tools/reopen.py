"""reopen.py - opens every plain drawing again and takes its picture, with the rulers off"""
from icad import *
A=['lines','boxes','circles','arcs','arclong','freehand','spiral2','text','colours','linetypes','groups','ungrouped','parts','edited','grids','far','snapped']
awake(1); h=Icad(speed=3)
try:
    for n in A:
        h.restore(); h.menu('options',4); h.menu('project',1); h.fileok(n+'.cad'); time.sleep(1.5); h.goto(620,396); time.sleep(.3); grab().crop((OX,OY,OX+640,OY+400)).save(D+'/shots/open-'+n+'.png'); print(n,flush=True)
    h.restore(); h.menu('part',0); h.fileok('dumbbell.prt'); h.c(5,3,1,False); time.sleep(.5); grab().crop((OX,OY,OX+640,OY+400)).save(D+'/shots/open-dumbbell.png'); print('end')
finally: h.close(); awake(0)
