import h, st, os, time
M=os.environ.get('SCR','high')
SX,SY={'high':(1,1),'med':(1,2),'low':(2,2)}[M]
def even_move(x,y,t=None):
    x0,y0=h.pos(); x,y=int(x),int(y); n=24
    for i in range(1,n+1):
        h.put(x0+2*round((x-x0)*i/n/2), y0+2*round((y-y0)*i/n/2)); time.sleep(.012)
    h.save(x,y); time.sleep(.06)
if M!='high': st.move=h.move=move=even_move
def home():
    a,b=(639,399) if M=='high' else (638,398)
    for p in ((a,b),(0,0),(a,b),(0,0)):
        x0,y0=map(int,h.pos())
        for i in range(1,31): h.put(x0+2*round((p[0]-x0)*i/60), y0+2*round((p[1]-y0)*i/60)); time.sleep(.02)
        h.put(*p); h.save(*p); time.sleep(.15)
def A(x,y): L(x*SX,y*SY)          # left click at a dot of the Atari's screen
def B(x,y): R(x*SX,y*SY)
def seg(c,x,y,x2,y2): cmd(c); A(x,y); B(x2,y2)
def begin():
    home(); L(316,239); time.sleep(1)
    if M=='low': L(222,246)
    else: L(362 if M=='med' else 276,236)
    time.sleep(1)
def away(): move(638,398); time.sleep(.3)
def note(t,x,y,style=1): opt('text style',style); cmd('text'); cmd(t); A(x,y)
def kline(x,y): cmd('kline'); A(x,y)
def point(x,y): cmd('point'); A(x,y)
line=lambda: seg('line',100,100,200,100)
def lines3(): seg('line',300,300,400,300); seg('line',300,320,400,320); seg('line',300,340,400,340)
if M!='high':          # Hatari halves the mouse's steps in these modes and loses dots: go to the corner before each click
    def A(x,y): home(); L(x*SX+2*(SX-1),y*SY+2*(SY-1))
    def B(x,y): home(); R(x*SX+2*(SX-1),y*SY+2*(SY-1))
