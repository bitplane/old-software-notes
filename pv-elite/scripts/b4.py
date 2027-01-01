begin()
def one(n,kind,name,first=(),**v):
    sh(n,first=first); detail(kind,name,**v); done(n)
sh('nozcls'); detail('nozzle','N1',dist=2,dia=4,ok=False,close=False); c(403,240); time.sleep(.6); c(340,274); time.sleep(.6); shot('cls'); k('Alt_L+o'); k('Alt_L+c'); done('nozcls')
sh('nozgrd'); detail('nozzle','N1',dist=2,dia=4,ok=False,close=False); c(403,261); time.sleep(.8); shot('grd')
key('Escape'); time.sleep(.4); k('Alt_L+o'); k('Alt_L+c')
sh('noztwo'); many('nozzle',[dict(id='N1',dist=2,dia=4),dict(id='N2',dist=4,dia=6,angle=180)],pics=False); done('noztwo')
sh('nozdel'); many('nozzle',[dict(id='N1',dist=2,dia=4),dict(id='N2',dist=4,dia=6,angle=180)],pics=False); done('nozdel')
d('detail'); c(187,DET['nozzle']); time.sleep(.6); shot('del0'); k('Alt_L+d'); time.sleep(1); shot('del1')
