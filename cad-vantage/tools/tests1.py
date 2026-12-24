fresh(); [f() for f in (lambda:radio('linetype',0),lambda:val('linewidth',0),lambda:color('linecolor',0,5),lambda:radio('pointtype',0),lambda:color('pointcolor',0,5),lambda:val('pointsize',2),lambda:just(0,0))]
key('Escape'); fresh()
# line types and widths
for i in range(5): setl(t=i); L((10,90-8*i),(60,90-8*i))
setl(t=0)
for i,w in enumerate((0.5,1,2.5,5)): setl(w=w); L((70,90-10*i),(120,90-10*i))
setl(t=1,w=5); L((70,45),(120,45))
setl(t=0,w=0); L((10,10),(40,40),(70,10),(100,40),(130,10))
done('02LINES','line types, widths, and a joined run of lines')
fresh()
# colours: every one of the 48 in the box, 8 across
for r in range(6):
    for c in range(8): setl(c=(c,r)); L((5+16*c,90-15*r),(17+16*c,90-15*r))
setl(c=(0,5)); done('03COLORS','the 48 basic colours of the colour box, in the same rows and columns')
fresh()
C((25,75),(45,75)); setl(t=1); C((25,75),(25,65)); setl(t=0,w=2); C((25,25),(40,25)); setl(w=0)
A((85,75),(70,75),(55,75)); A((55,55),(70,55),(85,55)); setl(c=(0,1)); A((110,75),(100,75),(100,85)); setl(c=(4,3)); A((120,85),(120,75),(130,75))
setl(t=2); A((80,25),(65,25),(65,40)); setl(t=0,w=3,c=(2,3)); A((115,40),(115,25),(100,25)); setl(w=0,c=(0,5)); A((60,10),(55,10),(60,20)); A((90,10),(80,10),(90,10))
done('04CIRARC','circles and arcs, start centre end, going anticlockwise')
