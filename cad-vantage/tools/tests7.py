fresh(); val('plotscale',25); sett(font='MS Sans Serif',style='Regular',size=18,tcol=0); 
for i,(a,o) in enumerate(((0,0),(0,30),(90,0),(45,45),(30,-30))): sett(angle=a,orient=o); T((10+25*i,20),'Orient')
sett(angle=0,orient=0,font='Arial'); 
for i,(a,o) in enumerate(((0,0),(0,30),(90,0),(45,45),(30,-30))): sett(angle=a,orient=o); T((10+25*i,60),'Orient')
sett(angle=0,orient=0); fontname='Courier'
for i,f in enumerate(('Courier','System','Fixedsys')): sett(font=f); T((10+45*i,95),f+' font')
done('22ORIENT','bitmap fonts, and text with an orientation as well as an angle')
click((166,41)); nap(.2); click((230,121)); nap(.4)
menu('file',138); nap(.6); key('Return'); nap(2); shot('p1','1024x768+0+0'); key('Return'); nap(1); shot('p2','1024x768+0+0'); key('Escape')
openf('16EDIT1.DWG'); pick((0,0),(35,45)); edit('copy'); at(10,10); nap(.5)
