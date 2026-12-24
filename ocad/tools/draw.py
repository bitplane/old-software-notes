#!/usr/bin/env python3
# draw.py NAME - print the mouse and key words that draw one of our test maps, starting from our symbol set
import sys
ORDER=open('/tmp/ocad-learn/order.txt').read().split()   # symbol numbers in the order of the symbol box
TOOL=dict(obj=509,point=535,curve=567,ellipse=592,circle=617,right=642,straight=668,free=692)
def sy(n):
    i=ORDER.index(str(float(n))); return [f'{905+23*(i%5)},{107+23*(i//5)}']
def tool(t): return [f'{TOOL[t]},81']
END='g:34,-25'
def pts(p): return ':'.join(f'{x:g},{y:g}' for x,y in p)
def poly(s,*p,t='straight'): return tool(t)+sy(s)+['G:'+pts(p),END,'w:.2']
def at(s,x,y): return sy(s)+[f'g:{x},{y}','w:.1']
def drag(s,a,b): return sy(s)+['G:'+pts([a,b]),'w:.1']
def seg(s,t,*pairs): # every pair is one drag
    return tool(t)+sy(s)+['G:'+pts(q) for q in pairs]+[END,'w:.2']
def sq(s,x,y,w=8,h=8): return poly(s,(x,y),(x+w,y),(x+w,y+h),(x,y+h))
def hold(s,t,p): # freehand: one long drag through many places
    return tool(t)+sy(s)+['free:'+pts(p),'w:.3']
T={}
T['points']=tool('straight')+at(101,-30,20)+at(101,-20,20)+at(101,0,0)+at(102,-30,10)+at(102,-20,10)+at(103,-30,0)+drag(103,(-20,0),(-10,0))+drag(103,(10,0),(10,10))+drag(103,(20,0),(10,10))+drag(103,(20,-10),(10,-10))+drag(102,(10,-20),(16,-12))+at(101,30,-24)
L=[201+i for i in range(15)]
T['lines']=sum([poly(s,(-30,22-6*(i//2)) if i%2==0 else (2,22-6*(i//2)),(-4,22-6*(i//2)) if i%2==0 else (28,22-6*(i//2))) for i,s in enumerate(L)],[])
T['corners']=sum([poly(s,*[(x+a,y+b) for a,b in((0,0),(6,4),(12,0),(18,4))]) for s,x,y in((203,-32,18),(204,-10,18),(205,12,18),(206,-32,10),(207,-10,10),(208,12,10),(209,-32,2),(210,-10,2),(211,12,2),(212,-32,-6),(213,-10,-6),(214,12,-6),(215,-32,-14),(201,-10,-14),(202,12,-14))],[])
T['crossing']=poly(205,(-20,0),(20,0))+poly(205,(0,-16),(0,16))+poly(205,(-20,-16),(-4,-8),(-4,20))
T['roads']=poly(205,(-28,10),(-4,10))+poly(214,(-16,20),(-16,0))+poly(214,(4,10),(28,10))+poly(205,(16,20),(16,0))+poly(214,(-28,-10),(-4,-10))+poly(214,(-16,-2),(-16,-20))+poly(207,(4,-10),(28,-10))+poly(205,(16,-2),(16,-20))
T['areas']=sum([sq(301+i,-30+20*(i%3),6-20*(i//3),14,14) for i in range(6)],[])
T['order']=sq(301,-20,0,12,12)+sq(302,-14,-6,12,12)+sq(302,6,-6,12,12)+sq(301,12,0,12,12)+poly(202,(-24,16),(24,16))+poly(213,(0,20),(0,-20))+at(101,0,16)
T['curves']=(seg(201,'curve',((-30,16),(-26,22)),((-18,18),(-14,14)),((-6,18),(-2,22)))
 +seg(205,'curve',((4,16),(8,22)),((16,18),(20,14)),((28,18),(30,22)))
 +tool('ellipse')+sy(201)+['G:-30,6:-18,6','G:-24,6:-24,9',END,'w:.2']
 +tool('circle')+sy(202)+['G:-12,6:-4,6',END,'w:.2','kd:shift','G:6,6:10,6','ku:shift',END,'w:.2']
 +tool('right')+sy(302)+['G:16,2:28,6','G:28,6:26,12','G:26.3,11.1:20,9',END,'w:.2']
 +seg(203,'curve',((-30,-10),(-30,-4)),((-20,-10),(-20,-16)),((-20,-10),(-14,-4)),((-8,-10),(-8,-16)))
 +seg(301,'curve',((2,-14),(2,-8)),((12,-6),(16,-6)),((18,-14),(18,-18)),((10,-20),(6,-20)))
 +hold(201,'free',((22,-8),(24,-4),(26,-8),(28,-4),(30,-8)))+hold(303,'free',((22,-14),(30,-12),(30,-20),(22,-22),(22.4,-14.4))))
CUT='484,81'
def sel(x,y): return tool('obj')+[f'g:{x},{y}','w:.2']
def D(a,b): return ['D:'+pts([a,b]),'w:.3']
T['cutting']=(poly(205,(-28,16),(-4,16))+sel(-24,16)+[CUT]+D((-20,16.88),(-12,16.88))
 +poly(205,(4,16),(28,16))+sel(8,16)+[CUT]+D((12,15.12),(20,15.12))
 +poly(205,(-28,8),(-4,8))+sel(-24,8)+[CUT]+D((-20,8),(-12,8))
 +poly(201,(4,8),(28,8))+sel(8,8)+[CUT]+D((12,8),(20,8))
 +poly(203,(-28,0),(-4,0))+sel(-24,0)+[CUT,'g:-16,0','w:.3']
 +poly(205,(4,0),(16,4),(28,0))+sel(4.96,.32)+[CUT]+D((10,2.9),(22,2.9)))
HOLE='459,81'
T['holes']=(sq(301,-30,4,16,16)+sel(-29,5)+tool('straight')+[HOLE,'G:-26,8:-18,8:-18,16:-26,16',END,'w:.3']
 +sq(303,-8,4,16,16)+tool('obj')+['g:-7.92,4','w:.2']+tool('circle')+[HOLE,'G:-4,12:0,12',END,'w:.3']+tool('obj')+['g:-8,4','w:.2']+tool('straight')+[HOLE,'G:2,6:6,6:6,10',END,'w:.3']
 +sq(306,14,4,16,16)+sel(15,5)+tool('curve')+[HOLE,'G:18,12:18,16','G:26,12:26,8',END,'w:.3']
 +sq(302,-30,-20,16,16)+sq(302,-26,-16,8,8)
 +tool('circle')+sy(304)+['G:-6,-12:6,-12',END,'w:.2']+sel(-5,-12)+[HOLE,'G:-3,-12:3,-12',END,'w:.3'])
TB="kd:shift ku:shift".split()
def tx(s,x,y,t): return tool('straight')+sy(s)+[f'g:{x},{y}','w:.3','t:'+t,'w:.2']+tool('obj')+['w:.2']
def box(s,a,b,t):
    w=tool('straight')+sy(s)+['G:'+pts([a,b]),'w:.3']
    for i,l in enumerate(t.split('\n')): w+=(['k:Return'] if i else [])+['t:'+l]
    return w+['w:.2']+tool('obj')+['w:.2']
T['texts']=(tx(401,-30,18,'Plain text')+tx(402,0,14,'Middle')+tx(405,14,18,'Second font')
 +box(403,(-30,8),(-4,-4),'One paragraph in a box.\nThe second one.')
 +box(401,(2,8),(28,0),'Two lines\nin a box')
 +tx(401,-30,-14,'Two lines')[:-3]+['k:Return','t:and no box']+tool('obj')
 +tx(404,-2,-14,'One')[:-3]+['k:Tab','t:ten','k:Tab','t:end','k:Return','t:Two','k:Tab','t:20']+tool('obj'))
def fr(s,a,b): return tool('straight')+sy(s)+D(a,b)
T['frames']=fr(501,(-30,4),(-10,18))+fr(502,(-6,-6),(24,18))+fr(501,(-10,-6),(-30,-20))+fr(501,(-6,-20),(24,-10))+tool('obj')+['g:0,-20','w:.2','433,81','g:-6,-20','w:.2']+D((8,-20),(8,-19.04))
def lt(s,t,txt,*p):
    return tool(t)+sy(s)+['G:'+pts(q) for q in p]+['g:34,-25','win:Edit Line Text','w:.2','t:'+txt,'k:Return','w:.3']
T['linetexts']=lt(406,'straight','On a line',((-30,14),(-4,14)))+lt(407,'straight','All of it',((2,14),(28,14)))+lt(406,'curve','Round a bend',((-30,-4),(-26,4)),((-4,-4),(0,-12)))+lt(407,'curve','Bend',((2,-4),(6,4)),((28,-4),(32,-12)))+lt(406,'straight','Corner',((-30,-20),(-20,-14)),((-20,-14),(-4,-14)))
def scales(m,e,n,ang,g): return ['k:alt+o','k:s','win:Scales','w:.3','F:'+f'{m},{m},{m},10,{e},{n},{ang},{g}','1706-1030,306' if 0 else '676,306','w:.6']
MAP=tool('straight')+at(101,0,0)+at(101,20,0)+at(101,0,20)+drag(103,(-20,-10),(-10,-10))+poly(205,(-30,-16),(10,-16))+sq(301,-30,4,16,16)+tx(401,6,6,'North')
T['scale']=scales(5000,1000,2000,0,50)+MAP
T['scale-turned']=scales(5000,1000,2000,30,50)+MAP
T['edits']=(poly(201,(-30,20),(-18,20))+sel(-24,20)+['201,81','w:.3']+D((-30,20),(-30,16))
 +poly(201,(-12,20),(-4,20))+poly(201,(-4,20),(-4,12))+sel(-8,20)+['kd:shift','g:-4,16','ku:shift','w:.2','k:alt+e','k:m','w:.4']
 +poly(208,(2,20),(14,20))+poly(208,(2,14),(14,14))+sel(6,14)+['276,81','w:.3']
 +sq(301,18,10,10,10)+sel(19,11)+sy(202)+['251,81','w:.4']
 +poly(201,(-30,10),(-18,10))+sel(-24,10)+sy(205)+['226,81','w:.4']
 +sq(303,-30,-6,10,10)+tool('obj')+['g:-30,-6','w:.2','408,81']+D((-26,-2),(-26,8))+['w:.3']
 +sq(303,-14,-6,10,10)
 +poly(201,(2,4),(12,4))+sel(7,4)+['433,81','g:2,4','w:.3']+D((12,4),(8,12))
 +poly(205,(18,4),(28,4))+sel(23,4)+['k:Delete','w:.3']
 +poly(203,(-30,-12),(-18,-12))+sel(-24,-12)+['383,81','g:-26,-12','w:.2','358,81','g:-22,-12','w:.2']+tool('point')+D((-22,-12),(-22,-16))+['w:.2']
 +sq(302,2,-16,8,8)+tool('obj')+['g:2.4,-15.6','w:.2']+D((2,-16),(14,-18))
 +poly(201,(-14,-12),(-4,-12),(-4,-18))+sel(-9,-12)+['484,81','g:-9,-12','w:.3'])
if __name__=='__main__':
    w=T[sys.argv[1]]; print('\n'.join(w))
