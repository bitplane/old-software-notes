# the test from the bench, the lumber, the views, saving. Follows s2 at once; the list of phases is one row down
exec(open(D+'/scenes/inc.py').read()); record('s3'); wait(.3); W_,R_=400,472
def sit(): mark('('); tool(*ARROW); look((48,600,96)); tool(*ARROW); mark(')'); 
mark('h1'); wait(.4); sit(); eye((48,42,96)); tool(*ARROW); move(420,600,.4); mark('h2'); wait(1.0); shot('s_h2')
mark('h3'); mark('('); main(); none(); mark(')'); wait(.4); click(*P3((60,66,90)),after=.5); shot('s_h3a'); mark('h3.1'); a=P3((48,66,90)); b=P3((48,66,96)); move(*a); x('mousedown 1'); time.sleep(.25); move((a[0]+b[0])/2,(a[1]+b[1])/2,.4); move(*b,.4); wait(.5); x('mouseup 1'); wait(.9); shot('s_h3'); none()
mark('h4'); sit(); eye((48,42,96)); tool(*ARROW); move(420,600,.4); wait(1.0); shot('s_h4')
mark('i1'); mark('('); main(); none(); mark(')'); wait(.4); mark('i1.1'); click(915,R_,after=.4); click(915,W_,after=.4); click(990,527,after=1.0); shot('s_i1'); none()
def show(p,n,t=1.2): click(*P3(p),after=t); shot('s_'+n.replace('.','')); none()
mark('i2'); show((96,72,100),'i2'); mark('i2.1'); show((60,66,38),'i2.1'); mark('i2.2'); show((36,66,43),'i2.2')
mark('i2b'); show((141,25,8),'i2b'); mark('i2b.1'); show((128,42,17),'i2b.1'); mark('i2b.2'); show((121,46,62),'i2b.2')
mark('i3'); show((60,74,28.5),'i3',1.6); mark('i3b'); show((40,46,66),'i3b',1.6); mark('i4'); show((60,74,28.5),'i4',1.6); mark('i5'); show((36,66,43),'i5',1.6)
mark('j1'); click(932,506,after=.4); click(990,527,after=.9); none(); wait(.6); shot('s_j1')
end('s3')
