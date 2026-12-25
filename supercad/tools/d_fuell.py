from cad import *
# a closed outline filled from a point inside, then another layer-wide case: the same with the last side left out
def outline(n):
    for a,b in list(zip(((260,250),(360,240),(400,300),(290,330)),((360,240),(400,300),(290,330),(260,250))))[:n]: seg(*a,*b)
new(); outline(4); pattern(1,1); bar('kidney',1); do('k:Return','w:.8'); at((320,280)); settle(1)
bar('filled'); pattern(3,5); rect(300,260,340,290); circ(150,150,40); pattern(0,2); circ(190,150,40)
save('FUELL.ZNG'); off(); shot('fuell')
