from cad import *
# does a dashed outline hold the fill? Six solid cells, in each an outline of line type 1 to 6 and a fill inside it. A leak stays in its cell
new(); bar('hollow'); C=[(10+100*(i%3),26+80*(i//3)) for i in range(6)]
for x,y in C: rect(x,y,x+90,y+70)
for i,(x,y) in enumerate(C):
    if i: line(i); lok()
    rect(x+20,y+16,x+70,y+54)
line(0); lok(); pattern(1,1); bar('kidney',1); do('k:Return','w:.8'); settle()
for x,y in C: at((x+45,y+35)); settle(1)
save('STRICH.ZNG'); off(); shot('strich')
