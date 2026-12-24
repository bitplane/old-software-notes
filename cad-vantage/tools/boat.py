import cv; AREA=cv.AREA=(450,600)
cv.menu.__globals__['menu0']=cv.menu
def menu(m,y): cv.menu0(m,y-4)
def px(a,b): return (round(1+a*6.81),round(729-b*6.81))
def mv(p): x('mousemove',*p)
def glide(a,b,n=12):
    for i in range(1,n+1): mv((round(a[0]+(b[0]-a[0])*i/n),round(a[1]+(b[1]-a[1])*i/n))); time.sleep(.02)
P0=[(450,600)]
def go(a,b): q=px(a,b); glide(P0[0],q); P0[0]=q; time.sleep(.1); x('click',1); nap(.25)
def optm(n): click((166,37)); nap(.2); click((230,OPT[n]-4)); nap(.45)
cv.opt=optm; opt=optm; cv.OPT=OPT
new(); key('n'); nap(.4); t0=time.time(); LOG=[]
def step(n): LOG.append((n,round(time.time()-t0,1)))
def run(*p): cmd('l'); [go(*q) for q in p]
def E(): click(AREA,3); nap(.35); click((562,227)) ; nap(.2)
step('start'); cv.color('linecolor',0,3); cv.val('linewidth',.6); run((30,30),(100,30),(90,18),(38,18)); radio('snap',1); go(30,30.2); radio('snap',0); step('hull, closed with End snap')
shot('b0','1024x768+0+0'); cv.color('linecolor',0,5); cv.val('linewidth',1); run((62,30),(62,90)); step('mast'); cv.val('linewidth',0); cv.color('linecolor',4,3)
run((60,34),(60,88),(34,34),(60,34)); run((64,36),(64,80),(92,36),(64,36)); step('two sails'); shot('b1','1024x768+0+0')
cv.color('linecolor',5,1); cmd('a'); go(2,8); go(8,14); go(14,8); go(14,8); go(20,14); go(26,8); step('two waves, arcs')
pick((1,3),(26,9)); key('ctrl+c'); at(2,8); key('ctrl+v'); [at(2+24*i,8) for i in(1,2,3,4)]; edit('clear'); step('eight more waves by copy'); menu('view',161); shot('b3','1024x768+0+0')
saveas('P2BOAT.DWG'); dump('P2BOAT.DWG'); step('end')
for a,b in zip(LOG,LOG[1:]): print(b[0],round(b[1]-a[1],1))

key('ctrl+z'); nap(.4); shot('x1','1024x768+0+0')
text((5,95),'W'*70+'END'); nap(.3); shot('x2','1024x768+0+0'); key('ctrl+s'); nap(1); shot('x3','1024x768+0+0')
pick((1,92),(9,97)); edit('scale'); at(5,95); nap(.3); sel(-1); key('Return'); nap(.6); shot('x4','1024x768+0+0'); key('Return'); nap(.3); key('Escape'); nap(.3)
new(); nap(.3); shot('x5','1024x768+0+0'); key('Escape')
saveas('X1.DWG'); dump('X1.DWG')
