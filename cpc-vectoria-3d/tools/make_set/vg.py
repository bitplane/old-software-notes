"""Step lists for cap32film driving Vectoria 3D 1.2. A drawing is a Python list of steps; positions are in the program's units."""
import os
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class S:
    def __init__(s): s.o=[]
    def w(s,t): s.o.append('W %g'%t)
    def k(s,key,n=1,gap=.2):
        for i in range(n): s.o.append('K '+key); s.w(gap)
    def ret(s,t=3): s.k('ret'); s.w(t)
    def menu(s,n,t=3): s.k(str(n)); s.ret(t)          # menu row by its digit, then Return
    def text(s,t): s.o.append('T '+t); s.w(1)
    def snap(s,name): s.w(.5); s.o.append('S '+name)
    def move(s,dx,dy):                                  # dx, dy in units, dy upwards on screen
        h='right' if dx>0 else 'left'; v='up' if dy>0 else 'down'; X,Y=abs(dx),abs(dy)
        s.k(h,X//10); s.k(v,Y//10)
        if X%10 or Y%10:                                # step 1 for the rest, then back to 10
            s.k('-',9); s.k(h,X%10); s.k(v,Y%10); s.k('+',9)
    def front(s,x,z): s.k('i'); s.move(x,z)
    def top(s,x,y): s.k('k'); s.move(x,-y)
    def side(s,y,z): s.k('o'); s.move(y,z)
    def arrow(s,n):                                     # press -> n times (or <- if n<0)
        s.k('9'); s.k('down',2)
        s.k('right' if n>0 else 'left')
        
        for i in range(abs(n)): s.k('ret'); s.w(.3)
        s.w(2.5)
    def box(s,t=5): s.k('0'); s.k('up',4); s.ret(t)     # Return on the number / OK box
    def boot(s):
        s.w(3); s.text('|cpm'); s.k('ret'); s.w(25); s.o.append('DISK vec.dsk'); s.w(2)
        s.text('vectoria'); s.k('ret'); s.w(20); s.k('space'); s.w(25)
    def save(s,name): s.menu(8); s.menu(3); s.text(name); s.ret(8); s.menu(0)
    def load(s,name): s.menu(8); s.menu(2); s.text(name); s.ret(10); s.menu(0)
    def write(s,take):
        d=W+'/out/'+take; os.makedirs(d,exist_ok=True); open(d+'/steps.txt','w').write('\n'.join(s.o)+'\n')

    # shapes (start and end in the main menu)
    def rect(s,x0,z0,x1,z1,third=0,plane='xz',eleva=None,joint=None,annul=False):
        v={'xz':s.front,'xy':s.top,'yz':s.side}[plane]
        def depth(t):
            if plane=='xz': s.top(0,t)
            elif plane=='xy': s.front(0,t)
            else: s.front(t,0)
        s.menu(1); s.menu(3); v(x0,z0); s.ret(); v(x1,z1); s.ret(); depth(third); s.ret(5)
        if joint:
            a,b,c,d,t=joint; s.menu(2); v(a,b); s.ret(); v(c,d); s.ret(); depth(t); s.ret(5)
        if eleva is not None: s.menu(3); depth(eleva); s.ret(5)
        if annul: s.menu(4,5)
        s.menu(0); s.menu(0)
    def point(s,x,y,z):
        s.menu(1); s.menu(2); s.front(x,z); s.ret(); s.top(x,y); s.ret(5); s.menu(0); s.menu(0)
    def polyg(s,pts,third=0,plane='xz',eleva=None):
        v={'xz':s.front,'xy':s.top,'yz':s.side}[plane]
        def depth(t):
            if plane=='xz': s.top(0,t)
            elif plane=='xy': s.front(0,t)
            else: s.front(t,0)
        s.menu(1); s.menu(5)
        for a,b in pts: v(a,b); s.ret()
        s.box(); depth(third); s.ret(5)
        if eleva is not None: s.menu(1) if False else None; s.menu(2); depth(eleva); s.ret(5)
        s.menu(0); s.menu(0)
    def ellip(s,cx,cz,rx,rz,third=0,plane='xz',eleva=None):
        v={'xz':s.front,'xy':s.top,'yz':s.side}[plane]
        def depth(t):
            if plane=='xz': s.top(0,t)
            elif plane=='xy': s.front(0,t)
            else: s.front(t,0)
        s.menu(1); s.menu(4); v(cx,cz); s.ret(); v(cx+rx,cz); s.ret(); v(cx,cz+rz); s.ret(); depth(third); s.ret(6)
        if eleva is not None: s.menu(3); depth(eleva); s.ret(6)
        s.menu(0); s.menu(0)
    def revol(s,prof,steps,angle):
        s.menu(1); s.menu(6)
        for x,z in prof: s.front(x,z); s.ret()
        s.box(); s.arrow(steps-2); s.box(); s.arrow(angle//5); s.box(12 if len(prof)*steps<80 else 90); s.menu(0,8); s.menu(0,8)
    def axis(s,cmd,ax,n):                               # cmd 3 trans, 4 rotat, 5 elast; ax 'x','y','z'; n arrow presses
        s.menu(cmd); s.menu({'x':2,'y':3,'z':4}[ax]); s.arrow(n); s.box(8); s.menu(0); s.menu(0)
    def flip(s,which): s.menu(2); s.menu(6); s.menu({'X':2,'Y':3,'Z':4,'XY':5,'XZ':6,'YZ':7}[which],8); s.menu(0); s.menu(0)
    def obser(s,row,n=None):                            # 2 horiz 3 verti 4 paral 5 persp
        s.menu(2); s.menu(5); s.menu(row,6)
        if n is not None: s.arrow(n); s.box(8); s.menu(0)
        s.menu(0); s.menu(0)
    def zoom(s,n): s.menu(6); s.arrow(n); s.box(8); s.menu(0)
    def optim(s): s.menu(2); s.menu(7,10); s.menu(0)
    def destr(s): s.menu(2); s.menu(4); s.text('o'); s.w(5); s.menu(0)

    def copy(s,dst):                                    # copy object 1 to object dst
        s.menu(2); s.menu(3); s.menu(3,6); s.box(); s.arrow(dst-1); s.box(8); s.menu(0); s.menu(0)
    def nuobj(s,n,cur=1):                               # choose the current object
        s.menu(2); s.menu(3); s.menu(2,6); s.arrow(n-cur); s.box(8); s.menu(0); s.menu(0); s.menu(0)

    def scene(s,x,y):                                   # affic > scene > place at screen offset (x right, y up)
        s.menu(7); s.menu(4,6); s.menu(3,6); s.k('i'); s.move(x,y); s.ret(8); s.snap('scene'); s.menu(0); s.menu(0); s.menu(0)
    def printscr(s): s.menu(9,5); s.text('o'); s.w(420); s.snap("printed")

    def objeffac(s):                                    # objet > effac the object number shown in the box (1)
        s.menu(2); s.menu(3); s.menu(4,6); s.snap('eff1'); s.box(10); s.snap('eff2')
