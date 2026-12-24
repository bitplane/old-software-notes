# the needle, the pin and the chain
exec(open(D+'/scenes/common.py').read()); import math
view(.3,729,6.81); record('f3'); K=(110,42)
mark('f1'); color('linecolor',*RED); val('linewidth',.9); cmd('l'); mark('f1.2')
for b in (108.4,109.2,110,110.8,111.6): at(110,66,after=.18); at(b,42,after=.18)
wait(.4); shot('f1')
mark('f2'); pick((107,68),(113,40)); cmd('c'); at(*K); edit('rotate'); at(*K,after=.35); sel(180); wait(.2); key('Return',after=.25); cmd('v'); at(*K); wait(.4); shot('f2')
mark('f3'); wait(.1); mark('f3.2'); edit('change'); click(*CH['linecolor']); wait(.3); click(174,339,after=.5); click(73+26*4,118+23.2*3); click(101,371,after=.3); mark('f3.3'); edit('clear'); wait(.5); shot('f3')
mark('f4'); wait(.1); mark('f4.2'); pick((106,68),(114,15)); edit('rotate'); at(*K,after=.4); mark('f4.3'); sel(-24); wait(.3); key('Return',after=.5); shot('f4')
mark('f5'); edit('cut'); wait(.2); at(*K); wait(.4); mark('f5.2'); cmd('v'); at(*C); wait(.3); shot('f5')
mark('f6'); color('linecolor',*ORANGE); val('linewidth',2.4); cmd('i'); at(*C); at(51.2,42); wait(.4)
mark('f7'); wait(.1); mark('f7.2'); ptype(1); val('pointsize',1.6); cmd('p'); at(*C); wait(.3); move(420,560); shot('f7')
P=[]; q=[53.6,92.3]; a=12
while q[1]>34:
    q[0]+=2.9*math.cos(math.radians(a)); q[1]+=2.9*math.sin(math.radians(a)); a-=4.2 if a>-82 else 0; P.append(tuple(q))
M=P.pop(9)
mark('g1'); val('linewidth',.8); cmd('i'); at(*M); at(M[0]+1.7,M[1]); wait(.2); mark('g1.2'); pick((M[0]-3,M[1]+3),(M[0]+3,M[1]-3)); cmd('c'); at(*M); shot('g1')
mark('g2')
for p in P: cmd('v'); at(*p,after=.05)
edit('clear'); wait(.2); shot('g2')
mark('g3'); redraw(); wait(.4); mark('g3.2'); key('ctrl+s'); wait(1); move(1012,640); wait(.5); shot('g3'); wait(1.5)
end('f3')
