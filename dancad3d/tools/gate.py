T0=time.time()
def lap(t): 
    global T0; print('%-28s %5.0f s'%(t,time.time()-T0)); T0=time.time()
s.k('Escape',1); s.k('y',1); s.root(); s.k('d',.6); s.k('s',.8); mid(); s.ask(22); time.sleep(1); shot('g0'); s.k('Escape',.6); s.root(); T0=time.time()
def cube(a,b):
    s.cmd('3 c',None,a,None,b,log=False); mid(); s.walk([None,None],log=False)
cube((-.75,-5.5,-.25),(-.25,0,.25)); shot('g1'); lap('first post'); 
s.root(); cube((10.25,-5.5,-.25),(10.75,0,.25)); shot('g2'); lap('second post')
s.root(); s.draw((-2,0,0),(13,0,0),(13,-1.5,-11),(-2,-1.5,-11),(-2,0,0),new=True); lap('ground, 4 lines'); shot('g3')
s.draw((0,-4.5,0),(10,-4.5,0),(10,-.5,0),(0,-.5,0),(0,-4.5,0),new=True); shot('g4'); lap('gate frame, 4 lines')
s.draw((0,-3.5,0),(10,-3.5,0)); s.draw((0,-2.5,0),(10,-2.5,0)); s.draw((0,-1.5,0),(10,-1.5,0)); s.draw((0,-.5,0),(10,-4.5,0)); lap('three rails and a brace'); shot('g5')
s.root(); s.k('v i',1.5); still(); shot('g6')
