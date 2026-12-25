t0=time.time()
s.lay(4); s.k('A1'); s.key('F5'); s.R(130,150); s.num('Workshop'); s.R(200,150); s.num('Store'); s.key('F7'); s.R(110,60); s.num('Garden shed  1:50'); print('words',time.time()-t0); s.k('X'); s.save('plan'); s.dxf('plan'); s.k('X'); s.zoom(60,50,260,230); s.k('X'); time.sleep(.4); s.M(400,10); shot('b')
