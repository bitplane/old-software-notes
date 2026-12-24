# practice.py - on the emulator machine: two practice pieces drawn at hand speed with the mouse and the keys, each step timed
import time
P=lambda x,y:((x-14720)/4,(y-13024)/4)
K=640/560 # the program squeezes the mouse's 640 pixels into the 560 beside the panel
def step(name,f):
    t=time.time(); f(); d=time.time()-t; LOG.append((name,d)); print(f'{d:6.1f} s  {name}',flush=True)
LOG=[]
def draw(s,k,*p,first=True):
    """mouse to the first point, key, then mouse and right button for the rest"""
    s.move(p[0][0]*K,p[0][1]); s.pause(); s.key(k); s.pause()
    for q in p[1:]: s.move(q[0]*K,q[1]); s.pause(); s.press(3); s.pause(.25,.4)
def ans(s,*v):
    for x in v: s.pause(); s.type(str(x)); s.key('Return'); s.pause(.2,.35)
def menu(s,f,*k):
    s.key(f); s.pause(.3,.5)
    for x in k: s.key(x); s.pause(.3,.5)
def wall(s,a,b,e1,e2): draw(s,'Alt_L+l',a,b); ans(s,e1,e2)
def txt(s,at,t,size): s.move(at[0]*K,at[1]); s.pause(); s.key('t'); s.pause(); s.type(t); s.key('Return'); s.pause(); s.key('Home'); ans(s,0,size)
def shed(s):
    def setup(): menu(s,'F6','e'); s.key('Home','Control_L+End'); ans(s,'.125'); menu(s,'F6','g'); s.key('Control_L+End'); ans(s,'6'); menu(s,'F6','s'); menu(s,'F6','d'); s.key('Control_L+End'); ans(s,'6')
    step('scale, grid, snap and wall gap',setup)
    step('top wall',lambda:wall(s,(80,105),(320,105),1,1)); step('left wall',lambda:wall(s,(80,105),(80,273),1,1)); step('right wall',lambda:wall(s,(320,105),(320,273),2,2))
    step('front wall, left part',lambda:wall(s,(80,273),(176,273),2,0)); step('front wall, right part',lambda:wall(s,(236,273),(320,273),0,2))
    step('door',lambda:(draw(s,'l',(176,273),(176,213)),s.key('Escape'),draw(s,'a',(176,273),(176,213),(236,273)),s.key('Escape')))
    step('bench',lambda:(draw(s,'b',(104,117),(296,153)),s.key('Escape')))
    def pot(): s.move(128*K,135); s.pause(); s.key('n'); s.pause(.3,.4); s.type('pot'); s.key('Return'); s.pause(.4,.5); draw(s,'c',(128,135),(140,135)); s.key('Escape')
    step('a pot, as an object',pot)
    for i in range(3): step(f'copy {i+1} of the pot',lambda i=i:(s.move((164+36*i)*K,135),s.pause(),menu(s,'F3','c')))
    def path():
        s.move(128*K,309); s.pause(); s.key('n'); s.pause(.3,.4); s.type('slab'); s.key('Return'); s.pause(.4,.5); draw(s,'b',(128,309),(140,321)); s.key('Escape'); s.pause()
        s.move(176*K,285); s.pause(); s.key('n'); s.pause(.3,.4); s.type('path'); s.key('Return'); s.pause(.4,.5); draw(s,'Alt_L+f',(176,285),(236,357)); s.pause(.4,.6); shot('fill'); s.key('Down'); s.pause(); s.key('Down'); s.pause(); s.key('Return'); s.pause(.5,.6)
    step('a slab, and a path filled with it',path)
    def dim(way,a,b,at): s.move(a[0]*K,a[1]); s.pause(); s.key('d'); s.pause(.3,.4); s.key(way); s.pause(.3,.4); s.key('c'); s.pause(.3,.4); s.move(b[0]*K,b[1]); s.pause(); s.press(3); s.pause(.3,.4); s.move(at[0]*K,at[1]); s.pause(); s.press(3); s.pause(.3,.4); s.key('Home'); ans(s,'.8')
    step('width',lambda:dim('h',(80,273),(320,273),(200,393))); step('depth',lambda:dim('v',(320,105),(320,273),(380,189)))
    step('two texts',lambda:(txt(s,(260,213),'SHED','.8'),txt(s,(104,177),'BENCH','.6')))
    step('redraw',lambda:menu(s,'F5','r'))
def rose(s):
    c=P(15840,13984)
    def petal():
        s.move(c[0]*K,c[1]); s.pause(); s.key('n'); s.pause(.3,.4); s.type('petal'); s.key('Return'); s.pause(.4,.5)
        draw(s,'y',c,P(15840,13424),P(15560,13664)); s.key('Escape'); draw(s,'y',c,P(15840,13424),P(16120,13664)); s.key('Escape'); draw(s,'l',P(15840,13824),P(15840,13584)); s.key('Escape'); s.pause()
    step('one petal, as an object',petal)
    for i in range(1,8): step(f'petal {i+1}',lambda i=i:(s.move(c[0]*K,c[1]),s.pause(),menu(s,'F3','c'),menu(s,'F3','r'),s.key('Home'),ans(s,45*i)))
    def leaf(): s.move(c[0]*K,c[1]); s.pause(); s.key('n'); s.pause(.3,.4); s.type('leaf'); s.key('Return'); s.pause(.4,.5); draw(s,'l',P(15840,13504),P(15840,13304)); s.key('Escape'); draw(s,'c',P(15840,13264),P(15880,13264)); s.key('Escape'); menu(s,'F3','r'); s.key('Home'); ans(s,22)
    step('a stamen, as an object',leaf)
    for i in range(1,8): step(f'stamen {i+1}',lambda i=i:(s.move(c[0]*K,c[1]),s.pause(),menu(s,'F3','c'),menu(s,'F3','r'),s.key('Home'),ans(s,22+45*i)))
    def ring(): s.move(c[0]*K,c[1]); s.pause(); s.key('n'); s.pause(.3,.4); s.type('ring'); s.key('Return'); s.pause(.4,.5); menu(s,'F6','w'); s.key('Control_L+End'); ans(s,'.5'); draw(s,'c',c,P(15960,13984)); s.key('Escape'); draw(s,'c',c,P(16680,13984)); s.key('Escape')
    step('two thick circles',ring); step('redraw',lambda:menu(s,'F5','r'))
