import sys
B='/home/user/tmp/oc-try-hires-arch'
o=[]
def p(*a): o.extend(a)
def pt(x,y,key): p('at %d %d'%(x,y), 'k space' if key==' ' else 't '+key)
def draw(): p('t 1','w 2')
def save(name): p('k Return','w 2','t 6','w 2','t '+name,'k Return','fast','w 3','slow','w 2')
def erase(): p('t 8','w 2','t Y','k Return','w 3','k space','w 2')
def shape(n,x,y): p('at %d %d'%(x,y),'k Escape','w .6','t %d'%n,'k Return','w .6','k space','w .5')
def key(x,y,k): p('at %d %d'%(x,y),'t '+k,'w .4','k space','w .5')
def label(t,x,y,hv='H'):
    p('t 5','w 2','t '+hv,'w 2','t '+t,'k Return','w 2','k space','w 1','at %d %d'%(x,y),'w %.0f'%(2+len(t)/4),'k space','w %.0f'%(3+len(t)/5),'k space','w 2')
def line(k,y=56): pt(42,y,'.'); pt(182,y,k)
def box(k): pt(42,28,'.'); [pt(x,y,k) for x,y in ((126,28),(126,98),(42,98),(42,28))]
part=sys.argv[1]
if part=='1':
    p('disk 1 %s/disks/td.do'%B,'w 2')
    ids=list(range(1,17))+list(range(49,77))
    draw()
    for i,n in enumerate(ids): shape(n,(i%8)*35+14,(i//8)*31+24)
    save('SHAPES-A'); erase(); draw()
    for i,n in enumerate(range(17,49)): shape(n,(i%8)*35,(i//8)*40+36)
    save('SHAPES-B'); erase()
if part=='2':
    for name,k in (('LINE','-'),('LINE-DOTTED',';'),('LINE-THICK',',')):
        draw(); line(k); save(name); erase()
    draw(); p('t /','w 2','t 1','w 2'); line('-'); p('t /','w 2','t 3','w 2'); save('LINE-GREEN'); erase()
    for name,k in (('BOX-THICK',','),('BOX-CORNERS','<')):
        draw(); box(k); save(name); erase()
    draw(); key(140,84,'D'); save('DOOR-UP'); erase()
    label('HI RES 123',42,42); label("12'6\" 90@ 3]",42,63); label('SIDE',231,42,'V'); p('t 6','w 2','t TEXT','k Return','fast','w 3','slow','w 2'); erase()
if part=='3':
    draw()
    # outer walls
    pt(42,28,'.'); [pt(x,y,'<') for x,y in ((210,28),(210,140),(42,140),(42,28))]
    # inner walls: between the two main rooms, and the bathroom
    pt(126,28,'.'); pt(126,140,','); pt(175,28,'.'); pt(175,77,','); pt(210,77,',')
    # openings, cut with black thick lines
    p('t /','w 2','t 0','w 2')
    for a,b in (((63,28),(91,28)),((147,140),(175,140)),((126,105),(126,119)),((175,49),(175,63)),((42,70),(42,98))):
        pt(a[0],a[1],'.'); pt(b[0],b[1],',')
    p('t /','w 2','t 3','w 2')
    pt(63,28,'.'); pt(91,28,'-'); pt(42,70,'.'); pt(42,98,'-')
    key(148,140,'O'); key(126,119,'D'); key(203,49,'B'); key(182,42,'T'); key(189,70,'W')
    shape(8,77,105); shape(5,63,100); shape(5,91,100); key(147,49,'R'); key(133,70,'J')
    p('at 176 62','t D','w .4','t R','w .4','k space','w .5')
    p('k Return','w 2')
    label('LIVING',56,112); label('KITCHEN',133,84); label('BATH',180,84)
    label("60' X 40'",91,150)
    p('t 6','w 2','t PLAN','k Return','fast','w 3','slow','w 2','t 9','w 2','s plan','k space','w 2'); erase()
    draw(); p('at 140 84','t D','w .4','k space','w .5'); save('DOOR-TURNED')
    p('t 4','fast','w 2','slow','w 2','s cat','k space','w 2')
open(B+'/run/td%s.txt'%part,'w').write('\n'.join(o)+'\n')
