# plots drawings to HPGL files
def plot(name,f):
    s.tasks('Plot'); s.until('PLOT PARAMETERS'); time.sleep(.8); [s.go(0,120,3,0) for i in range(9)]; time.sleep(.5); s.press(); s.until('THE DRAWINGS TO PLOT'); time.sleep(.8); s.press(); s.until('DRAWING PROJECTS'); time.sleep(.4); s.pick('0Learn'); s.until('mpt'); time.sleep(.8)
    if 'DRAWINGS' not in s.menu() and where(): s.field('Drawing name')
    s.until('DRAWINGS'); s.pick(name,scroll=True); time.sleep(.6); s.press(); s.until('OPT'); time.sleep(.5); s.go(0,500,6); time.sleep(.6); s.press(); s.until('PLOT TO A FILE'); s.calm(); s.press(); time.sleep(.5); s.type(f+'\n'); time.sleep(.7); s.ok(); s.until('DESI-III TASKS',60); time.sleep(.5); print('plotted',name,flush=True)
for n in ('Units','Chain','Placed'):
    try: plot(n,n.upper()+'.PLT')
    except Problem as e: print('!!',n,str(e)[:300]); shot('plot'); break
