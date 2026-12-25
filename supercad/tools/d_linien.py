from cad import *
new()
for t in range(6): line(t); lok(); seg(30,50+20*t,180,55+20*t)
for w in range(4):
    line(0,0,0,1 if w else 0); lok(); seg(30,200+30*w,180,210+30*w)
line(0,0,0,2)                      # 0.7 -> 0.1 -> 0.3
for a in range(3):
    for b in range(3):
        if a or b: line()
        do('c:275,%d'%(180+20*a),'w:.3','c:385,%d'%(180+20*b),'w:.3'); lok(); n=3*a+b; seg(300,50+30*n,500,60+30*n)
line(0,0,0); lok(); bar('line',.3); at((540,50),(600,80),(560,140),(610,200)); end(610,200)
save('LINIEN.ZNG'); off(); shot('linien')
