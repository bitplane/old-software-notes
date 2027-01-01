begin()
start('delpart',36,6,'cyl','cyl','cyl'); el(3); d('delete'); time.sleep(.8); c(250,238); time.sleep(1); done('delpart')
start('inspart',36,6,'cyl','cyl'); el(1); d('insert'); time.sleep(1); shot('ins-a'); f(to=15); time.sleep(.5); done('inspart')
key('Escape'); home(); menu('Input',3); new('big'); build(); defaults(dia=36,length=2,thick=0.5); b('elli'); b(*['cyl']*40); b('elli'); b('flip'); time.sleep(1); shot('big-a'); b('define'); time.sleep(1); shot('big-b'); done('big')
