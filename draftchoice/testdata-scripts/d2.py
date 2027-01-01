# batch 2: box, circle, fills, hatches and edits of the box
def B(s): box(s,'40,40','120,100')
def base(s): B(s)
def under(s): line(s,'20,70','160,70')
def solid(s): fill(s,'SOLID'); B(s); fill(s)
def bwo(s): under(s); fill(s,'BW50%',False); B(s); fill(s)
def bws(s): under(s); fill(s,'BW50%',True); B(s); fill(s,None,False)
def hslash(s): hatch(s,'Slash'); B(s); fill(s); box(s,'140,40','180,100')
def hfill(s): fill(s,'SOLID'); hatch(s,'Vert'); B(s); fill(s)
def rot(s): B(s); sel(s,'er'); s.key('a'); s.type('30\n'); time.sleep(.2); s.key('o'); time.sleep(.4); s.xy('40,40'); time.sleep(.5); s.home()
def scaled(s): B(s); sel(s,'es'); s.key('x'); s.type('1.5\n'); s.key('y'); s.type('0.5\n'); time.sleep(.2); s.key('o'); time.sleep(.4); s.xy('40,40'); time.sleep(.5); s.home()
def scaleback(s): s.home(); s.keys('es'); s.win('2,2','3,3'); time.sleep(.3); s.key('r'); time.sleep(.2); s.key('o'); time.sleep(.3); s.home()
def mirror(s,k): B(s); sel(s,'ei'); s.xy('130,20','130,150'); time.sleep(.4); s.key(k); time.sleep(.2); s.key('o'); time.sleep(.5); s.home()
def copy(s): B(s); sel(s,'ec'); s.xy('40,40','140,110'); time.sleep(.5); s.home()
def moved(s): B(s); sel(s,'em'); s.xy('40,40','50,55'); time.sleep(.5); s.home()
def explode(s): B(s); sel(s,'ae'); s.key('y'); time.sleep(.6); s.home()
def circ(s): s.home(); s.keys('dcsro'); s.home(); circle(s,'80,80','110,80')
def csolid(s): fill(s,'SOLID'); circ(s); fill(s)
def chatch(s): hatch(s,'Cross'); circ(s); fill(s)
def cdash(s): style(s,'DASHED',None,3); circ(s); style(s,'SOLID')
def cmoved(s): circ(s); sel(s,'em'); s.xy('80,80','100,95'); time.sleep(.5); s.home()
def cscaled(s): circ(s); sel(s,'es'); s.key('x'); s.type('2\n'); s.key('y'); s.type('1\n'); time.sleep(.2); s.key('o'); time.sleep(.4); s.xy('80,80'); time.sleep(.5); s.home()
def arr(s): box(s,'20,20','30,28'); sel(s,'ea','19,19','31,29'); s.key('l'); s.key('t'); s.type('3\n'); time.sleep(.3); s.key('o'); time.sleep(.4); s.xy('20,20','40,35'); time.sleep(.6); s.home()
D=[('B01','box-base',base,None),
 ('B02','box-fill-solid',solid,None),
 ('B03','box-bw50-opaque-over-line',bwo,None),
 ('B04','box-bw50-seethru-over-line',bws,None),
 ('B05','box-hatch-slash-and-plain',hslash,None),
 ('B06','box-hatch-vert-set-after-fill',hfill,None),
 ('B07','box-rotated-30',rot,None),
 ('B08','box-scaled-1.5x0.5',scaled,None),
 ('B09','box-mirror-flipped',lambda s:mirror(s,'f'),None),
 ('B10','box-mirror-copy',lambda s:mirror(s,'m'),None),
 ('B11','box-copied',copy,None),
 ('B12','box-moved',moved,None),
 ('B13','box-exploded',explode,None),
 ('B14','circle-base',circ,None),
 ('B15','circle-fill-solid',csolid,None),
 ('B16','circle-hatch-cross',chatch,None),
 ('B17','circle-dashed',cdash,None),
 ('B18','circle-moved',cmoved,None),
 ('B19','circle-scaled-2x1',cscaled,None),
 ('B20','array-linear-3',arr,None)]
