exec(open('r3.py').read())
TAB=dict(units=387,scale=430,grid=470,layers=515,sheets=564)
def dlg(tab): c(169,31); c(220,150,least=2); c(TAB[tab],252,least=.6)
def ok(): c(790,485,least=1.5)
def toolbar(y, x=251): c(x,110,least=.6); c(x-61,y,least=.8)
def two(): draw('line',5,10,15,10); draw('line',5,20,15,20); pick(10,20); toolbar(141)   # second line on Floor Plan
def layers_base(): two()
def hidden(): two(); dlg('layers'); c(508,305); ok()
def locked(): two(); dlg('layers'); c(545,305); ok()
def lcolor(): two(); pick(10,20); app(); c(100,501); c(334,501); c(299,325,least=.5); dlg('layers'); c(680,305,least=.8); c(668,169,least=.8); ok()
def lrename(): two(); dlg('layers'); c(406,305); c(406,305,least=.6); key('Home',.1); key('shift+End',.1); ty('Walls'); key('Tab',.5); ok()
def ladd(): two(); dlg('layers'); c(415,441,least=1); ty('Test Layer'); key('Tab',.5); ok(); pick(10,10); c(251,110,least=.6); 
def sheets(mode):
    def f():
        draw('line',5,10,15,10); dlg('sheets'); c(415,441,least=1); ty('Upper'); key('Tab',.5); c(637,304,least=.8); c(647,mode,least=.6); ok()
        c(403,110,least=.6); c(330,141,least=1); draw('rect',5,20,15,25)
    return f
def units(y):
    def f():
        draw('line',5,10,15,10); dlg('units'); c(686,311,least=1); c(690,y,least=.8); ok()
    return f
def negative():
    units(493)(); pick(10,10); std(); 
    for row,v in ((501,'-10'),(518,'-5')):
        c(100,row); key('Home',.1); key('shift+End',.1); ty(v); key('Return',.6)
def scale96(): draw('line',5,10,15,10); dlg('scale'); c(550,343); key('Home',.1); key('shift+End',.1); ty('96'); key('Tab',.5); ok()
def grid(): dlg('grid'); shot('grid'); c(875,485,least=1)
def landscape(): draw('line',5,10,15,10); c(169,31); c(220,197,least=2); c(713,328,least=.8); c(716,459,least=1.5)
R = {'layers-two': layers_base, 'layer-hidden': hidden, 'layer-locked': locked, 'layer-color-red': lcolor, 'layer-renamed': lrename,
     'sheet-other-grayed': sheets(323), 'sheet-other-hidden': sheets(350), 'sheet-other-normal': sheets(337),
     'units-meters': units(607), 'units-feet-negative': negative, 'scale-1-96': scale96, 'page-landscape': landscape, 'grid': grid}
