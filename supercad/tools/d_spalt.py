from cad import *
# how wide must a gap be? Drawn zoomed in twice, where one dot is one unit. Gaps of 1 2 3 4 6 8 units in the lower side
new(); menu('B',1,1.5); menu('B',1,1.5); settle(); bar('hollow'); C=[(8+200*(i%3),30+170*(i//3)) for i in range(6)]
for x,y in C: rect(x,y,x+180,y+150)
for (x,y),g in zip(C,(1,2,3,4,6,8)):
    a=x+88; bar('line'); at((a,y+118),(x+28,y+118),(x+28,y+30),(x+152,y+30),(x+152,y+118),(a+g,y+118)); end(a+g,y+118)
pattern(1,1); bar('kidney',1); do('k:Return','w:.8'); settle()
for x,y in C: at((x+88,y+70)); settle(1)
save('SPALT.ZNG'); off(); shot('spalt')
