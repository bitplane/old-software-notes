from cad import *
new(); bar('line')
for a,b in zip(((260,250),(360,240),(400,300)),((360,240),(400,300),(290,330))): seg(*a,*b)
pattern(1,1); bar('kidney',1); do('k:Return','w:.8'); at((320,280)); settle(1)
save('FUELLAUF.ZNG'); off(); shot('fuellauf')
