def part(k,*P,x=None,y=None):
    s.cad('s','s'); s.still(); s.key('Return'); s.still(); s.key(k); s.still()
    if k=='e':
        for a,v in (('x',x),('y',y)):
            if v: s.key(a); s.still(); s.type(f'{v}\n'); s.still()
        print(top()); s.key('c'); s.still()
    s.at(*P); s.still(); s.out()
@dr
def partslnt(): newd('PARTSLNT'); part('e',(-6,-4,0),(6,5,0))
@dr
def partunev(): newd('PARTUNEV'); part('e',(-6,0,0),(6,0,0),x=1,y=3)
def newidx(name,steps,area,grid_):
    """File, Create with the unit that is so many rows down the list"""
    if 'La=' in top(): s.cad('e'); s.still()
    s.k('Alt_L+f',.5); s.key('c'); s.still(); s.key('d'); s.wait('Drawing name'); s.type(name+'\n')
    if 'exists' in s.wait('exists','measurement'): s.key('o')
    s.wait('measurement'); time.sleep(.8)
    for i in range(50): s.key('Up'); time.sleep(.05)
    s.still()
    for i in range(steps): s.key('Down'); time.sleep(.12)
    s.still(); print(high(None,1)[0]); s.key('Return'); s.wait('longest'); s.type(f'{area}\n'); s.window()
    for a in 'XYZ': s.wait(a+' axis'); s.type(f'{grid_}\n')
    s.still(); s.edit(); s.still()
@dr
def munits(): newidx('MUNITS',34,50,1); rect((-15,-10,0),(15,10,0))
@dr
def decunit(): newidx('DECUNIT',39,20,1); rect()
