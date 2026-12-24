cmd('l'); x('mousemove',300,300); nap(.2); key('F2'); nap(.6); shot('g1'); key('Escape'); nap(.2); radio('pointtype',0); val('plotscale',25)
fresh(); setp(t=1,s=2,c=(0,1)); setl(t=0,w=0,c=(0,5)); L((10,10),(50,10)); C((90,50),(100,50)); P((20,80)); A((110,20),(100,20),(100,30))
radio('snap',1); shot('sn0'); cmd('l'); click(px(48,10.4)); radio('snap',2); shot('sn1'); click(px(100.3,50.3)); radio('snap',1); click(px(109.5,21)); radio('snap',3); click(px(20.5,80.5)); radio('snap',0); shot('sn2')
done('21SNAPS','four objects, then three lines joined by snaps: end of line, centre of circle, end of arc, the point')
# views
fresh(); setl(t=0,w=0,c=(0,5)); L((10,10),(40,10),(40,30),(10,30),(10,10)); C((100,80),(110,80))
menu('view',84); nap(.5); shot('v1'); menu('view',118); shot('v2'); sel(2); key('Return'); nap(.5); shot('v3'); menu('view',101); nap(.5); menu('view',135); click((200,300)); click((330,300)); nap(.5); shot('v4'); menu('view',101); nap(.4); shot('v5'); done('T2')
# other fonts
click((166,41)); nap(.2); click((230,121)); nap(.4); opt('font'); shot('f1'); key('Escape'); click((166,41)); nap(.3); shot('f2'); key('Escape','Escape')
