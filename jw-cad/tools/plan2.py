t0=time.time()
def mark(n): print('%5.0f s'%(time.time()-t0),n)
s.k('X'); s.whole(); s.zoom(100,85,250,205); s.lay(1); s.pen(2,1)
for a,b in ((120,140),(200,220)):
    s.k('D'); s.Lz((a+b)/2+4,108.3); s.Rz(a,110); s.Rz(b,110)
    s.k('X'); 
    for x in (a,b): s.Rz(x,108.5); s.Rz(x,111.5)
mark('mend'); shot('a')
s.whole(); s.lay(3); s.name('Sizes'); s.k('S1'); s.R(110,210); s.R(110,220); s.R(110,190); s.R(180,190); s.R(240,190); s.tell('dim'); s.k('S2'); s.R(90,110); s.R(80,110); s.R(110,110); s.R(110,190); s.tell(); mark('sizes')
s.lay(4); s.name('Words'); s.k('A'); s.key('F5'); s.R(130,155); s.num('Workshop'); s.R(195,155); s.num('Store'); s.key('F7'); s.R(110,60); s.num('Garden shed  1:50'); mark('words'); s.tell(); shot('b'); s.save('plan')
