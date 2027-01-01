begin(); k("Alt_L+c"); time.sleep(.8); shot("b13-start")
key('Escape'); home(); menu('Input',3); new('big'); build(); defaults(dia=36,length=2,thick=0.5); b('elli'); b(*['cyl']*40); b('elli'); b('flip'); time.sleep(1); b('define'); time.sleep(1)
el(2)
for p in range(2,27):
    if p<14:
        many('nozzle',[dict(id='N%02d-%d'%(p,i+1),dist=[0.2,0.6,1,1.4,1.8][i],dia=2,angle=[0,90,180,270,45][i]) for i in range(5)],pics=False)
    elif p<20: detail('platform','P%02d'%p,dist=1,start=0,end=180,area=300,weight=400)
    elif p<23: detail('insulation','IN%02d'%p,dist=0,height=2,thick=2,density=8)
    else: detail('tray','T%02d'%p,dist=0.5,n=2,spacing=12,weight=20,height=2,density=50)
    print('part',p,flush=True); graph(); k('Prior')
done('big'); shot('big-c')
