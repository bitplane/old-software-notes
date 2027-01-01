new(); menu('Generate','Extrude'); alt('r',1); setseg(50,1); time.sleep(1); alt('a'); idle()
block('EXTMAX',-8,-4,8,4); sv('EXTMAX')
tool('Extrude',1,1)
def ani(n,steps,h):
    if os.path.exists(C+n+'.ANI'): return
    menu('File','StartAni'); fsel(n+'.ANI')
    for i in range(steps):
        record('a-%s-%d'%(n.lower(),i))
        if i<steps-1: view(h=h)
    menu('File','StopAni'); print(n,os.path.getsize(C+n+'.ANI') if os.path.exists(C+n+'.ANI') else 'NOT SAVED',flush=True)
load('BOX.3D'); view(h=3,v=2,zoom=10)
menu('Modes','Wire'); menu('Modes','All'); ani('ALLLINES',1,0)
menu('Modes','Edges'); ani('EDGES',1,0); menu('Modes','All')
load('BOX.3D'); view(h=3,v=2,zoom=10); menu('Modes','Solid'); ani('SIX',6,3); menu('Modes','Wire')
