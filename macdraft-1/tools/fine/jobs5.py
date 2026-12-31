from jobs import *
from jobs3 import SC,two,A,B,sel,c,mv,slide,fl
J.clear()
for n,k in {9:'1to1',**SC}.items() if 0 else {6:'1to1',**SC}.items():
    j('decimal-in-'+k,lambda n=n:(view(10),dlg(274,11)),f(scale,n),two)
    j('decimal-ft-'+k,lambda n=n:(view(10),dlg(274,13)),f(scale,n),two)
def many():
    tool('rect'); D(.25,.25,.5,.5); s(.2)
    # doubling: copy everything, put the copy beside it; 8 times makes 256
    for i,(dx,dy) in enumerate(((.4375,0),(.875,0),(1.75,0),(3.5,0),(0,.375),(0,.75),(0,1.5),(0,3))):
        cmd('a',.5+.1*i); cmd('d',.6+.2*i); tool('arrow'); s(.2*i)
        # the copies sit 1/16 inch down and right of the originals; the top left one is in front
        D(.4375,.3125,.4375+dx-.0625,.3125+dy-.0625); s(.3+.2*i); shot('many%d'%i)
def everything():
    fl(); desel(); fill(2,1); rect(6.5,1,7.5,2); desel(); fill(0,1); line('w5'); rect(6.5,3,7.5,4); desel(); line('w1'); line('dim'); tool('line'); D(1,2.5,3,2.5); desel(); line('plain')
    arc(*E,*ring(0,90)); tool('arc'); D(4,2.5,5,2.5); move(*P(4.7,1.8)); move(*P(4,1.5001),.2); down(); up(); desel()
    line('dash'); tool('line'); D(1,4.75,6,4.75); desel(); line('w1'); font('24'); style('bold'); text(3,5.5,'Everything')
j('everything',everything); j('many-256',many)
j('edit-copy-over',A,c('c'),desel,c('v'),c('v'))
j('text-turned-group',lambda:text(3,3,'Ab'),A,sel,c('g'),slide(1,2,45))
j('group-mirrored',lambda:rect(1,1,2,2),lambda:poly([(3,1),(5,1),(3,2),(3,1)]),sel,c('g'),f(arrange,10))
j('group-moved',A,B,sel,c('g'),mv(1.5,1,2.5,3))
j('group-loose-group',A,B,sel,c('g'),desel,f(rect,1,3,2,4),desel,f(rect,3,3,4,4),f(rect,5,3,6,4))
def many():
    rect(.25,.25,.5,.5); tool('arrow'); cmd('d',.6); D(.4375,.3125,.8125,.25)
    for i in range(14): cmd('d',.4)
    shot('many1'); cmd('a',.5); cmd('d',1); D(.4375,.3125,.375,.625); s(.5)
    for i in range(14): cmd('d',.9)
    shot('many2')
j('many-256',many)
j('edit-copy-over',A,c('c'),lambda:s(.5),c('v'),lambda:s(.5),c('v'))
def many():
    rect(.25,.25,.5625,.5625); tool('arrow'); cmd('d',.6); s(.3); D(.391,.3125,.766,.25); s(.3)
    for i in range(14): cmd('d',.4)
    shot('many1'); cmd('a',.5); cmd('d',1); D(.391,.3125,.3285,.625); s(.5)
    for i in range(14): cmd('d',.9)
    shot('many2')
j('many-256',many)
