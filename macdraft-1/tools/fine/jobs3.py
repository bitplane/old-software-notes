from jobs import *
J.clear()
A=lambda: rect(1,1,2,2)
def B(): rect(3,1,4,2)
sel=lambda: (tool('arrow'),cmd('a'))
c=lambda k: f(cmd,k)
def move_(): tool('arrow'); D(1,1.5,2,2.5)
def mv(x1,y1,x2,y2): return lambda:(tool('arrow'),D(x1,y1,x2,y2))
# done to an object
j('edit-moved',R,mv(1.5,1,2.5,3)); j('edit-stretched-handle',R,mv(3,2,4,3))
j('edit-deleted',A,B,c('e')); j('edit-all-deleted',A,B,sel,c('e')); j('edit-two',A,B)
j('edit-duplicate',A,c('d')); j('edit-duplicate-moved',A,c('d'),mv(1.5,1.125,4.5,1.125)); j('edit-pasted',A,c('c'),c('v')); j('edit-unselected',A,desel)
tri=f(poly,[(1,1),(3,1),(1,2),(1,1)])
j('flip-none',tri); j('flip-horizontal',tri,f(arrange,10)); j('flip-vertical',tri,f(arrange,11)); j('flip-text',*[lambda:text(1,2,'Sample'),sel,f(arrange,10)])
def over(): fill(0,8); rect(1,1,3,2); desel(); fill(0,1); rect(2,1.5,4,3)
j('order-white-front',over); j('order-white-back',over,c('b')); 
j('locked',R,c('l')); j('unlocked-again',R,c('l'),c('j'))
def rot(x1,y1,x2,y2):
    def g(): cmd('r'); D(x1,y1,x2,y2)
    return g
def slide(x1,y1,k):
    "turn k degrees clockwise: Cmd-R, press on a handle, slide k pixels sideways"
    def g():
        cmd('r'); a,b=P(x1,y1); move(a,b,.2); down()
        for i in range(1,11): move(a+k*i/10,b,.08)
        move(a+k+1,b,.3); move(a+k,b,.3); up(); s(.5)
    return g
Z=lambda: rect(3,2,5,3)
for k in (30,45,90,135,180,-30,5): j('turn-%s'%str(k).replace('-','minus-'),Z,slide(5,2,k))
j('turn-0',Z); j('turn-back',Z,slide(5,2,30),f(arrange,8)); j('turn-mirrored',lambda:poly([(3,2),(5,2),(3,3),(3,2)]),slide(5,2,30),f(arrange,10)); j('mirrored-turn',lambda:poly([(3,2),(5,2),(3,3),(3,2)]),f(arrange,10),slide(5,2,30))
j('turn-triangle',lambda:poly([(3,2),(5,2),(3,3),(3,2)]),slide(5,2,30)); j('turn-line',L('line',3,2,5,2),slide(5,2,30)); j('turn-dim',f(line,'dim'),L('line',3,2,5,2),slide(5,2,30)); j('turn-oval',L('oval',3,2,5,3),slide(5,2,30)); j('turn-rrect',L('rrect',3,2,5,3),slide(5,2,30)); j('turn-arc',arc(*E,*ring(0,90)),slide(3.5,2.5,30))
j('turn-text',lambda:text(3,3,'Sample'),sel,slide(3.667,2.94,90)); j('turn-text-30',lambda:text(3,3,'Sample'),sel,slide(3.667,2.94,-30))
# groups
j('group-2',A,B,sel,c('g')); j('group-2-and-loose',A,B,sel,c('g'),desel,f(rect,5,1,6,2)); j('group-loose-first',f(rect,5,1,6,2),A,B,sel,f(pick,5.5,1,True),c('g'))
j('group-3',A,B,f(rect,5,1,6,2),sel,c('g')); j('group-nested',A,B,sel,c('g'),desel,f(rect,5,1,6,2),sel,c('g')); j('group-of-1',A,c('g')); j('group-undone',A,B,sel,c('g'),c('u'))
j('group-rotated',A,B,sel,c('g'),slide(4,2,30)); j('group-mixed',A,L('circle',3,1.5,4,1.5),lambda:text(5,2,'Ab'),sel,c('g'))
# reshape
q=[(1,1),(2,3),(3,1),(4,3)]
j('smooth-open',f(poly,q),f(reshape,11)); j('smooth-closed',tri,f(reshape,11)); j('unsmooth',f(poly,q),f(reshape,11),f(reshape,12)); j('smooth-free',free,f(reshape,11))
j('reshape-round',R,f(reshape,7)); j('reshape-square',L('rrect',1,1,3,2),f(reshape,8)); j('reshape-arc-to-circle',arc(*E,*ring(0,90)),f(reshape,9)); j('reshape-circle-to-arc',L('circle',1,2,3,2),f(reshape,10))
j('stretched',A,lambda:(tool('stretch'),D(1.75,.75,2.25,2.25),D(2,2,3,2)))
# scales
SC={21:'10x',22:'4x',5:'2x',7:'half',8:'3in',9:'1-1-2in',10:'1in',11:'3-4in',12:'1-2in',13:'1-4in',14:'1-8in',15:'10ft',16:'20ft',17:'30ft',18:'40ft',19:'50ft',20:'100ft'}
def two(): rect(1,1,3,2); desel(); line('dim'); tool('line'); D(1,3,3,3); 
j('scale-1to1',two)
for n,k in SC.items(): j('scale-'+k,f(scale,n),two)
MS={17:'10to1',18:'4to1',5:'2to1',6:'1to1',7:'1to2',8:'1to5',9:'1to10',10:'1to20',11:'1to50',12:'1to100',13:'1to200',14:'1to500',15:'1to1000',16:'1to2000'}
for n,k in MS.items(): j('metric-'+k,f(metric,n),two)
def fl():
    tool('line'); D(1,1,3,2); poly([(4,1),(6,1),(5,2),(4,1)]); tool('circle'); D(1,3.5,2,3.5); tool('oval'); D(3,3,4,3.5); tool('rrect'); D(5,3,6,4); text(1,5,'Ab')
j('scale-1-4in-shapes',f(scale,13),fl); j('scale-1to1-shapes',fl); j('scale-changed',two,f(scale,7)); j('metric-converted',two,lambda:layout(2),sel,c('k'))
# units of dimensions
for n,k in {11:'inches',12:'feet-inches',13:'feet',14:'fraction-inches'}.items():
    j('units-decimal-'+k if n<14 else 'units-'+k,f(scale,13),lambda n=n:(view(10),dlg(274,n)),lambda:(line('dim'),tool('line'),D(1,1,3.3125,1)))
j('units-1-place',f(scale,13),lambda:(view(10),dlg(274,5,12)),lambda:(line('dim'),tool('line'),D(1,1,3.3125,1)))
for n,k in {9:'mm',10:'cm',11:'dm',12:'m'}.items(): j('units-'+k,f(metric,10),lambda n=n:(view(10),dlg(275,n)),lambda:(line('dim'),tool('line'),D(1,1,3.3125,1)))
# page settings
j('grid-off',lambda:layout(11),R); j('grid-lines-hidden',lambda:layout(12),R); j('grid-quarter',lambda:(layout(5),dlg(269,14)),R); j('grid-off-free',lambda:layout(11),lambda:(tool('line'),drag(108,113,250,183)))
j('rulers',lambda:layout(7),R); j('zoom-out',R,c('3')); j("zoom-in",R,c("2"),lambda:C(2,1.5,1))
j('text-scaled',f(scale,14),lambda:text(1,2,'Sample'),sel,lambda:edit(16)); j('text-unscaled',f(scale,14),lambda:text(1,2,'Sample'),sel,lambda:edit(15)); j('text-at-1-8in',f(scale,14),lambda:text(1,2,'Sample'))
def align(n): sel(); arrange(16); dlg(271,n)
j('align-none',A,f(rect,3,1.5,3.5,3)); j('align-tops',A,f(rect,3,1.5,3.5,3),f(align,9)); j('align-centres',A,f(rect,3,1.5,3.5,3),f(align,7))
j("rect-fill-none",f(fill,0,0),R); j("order-none-front",lambda:(fill(0,8),rect(1,1,3,2),desel(),fill(0,0),rect(2,1.5,4,3)))
