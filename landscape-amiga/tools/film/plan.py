import sys; sys.path.insert(0,sys.argv[1]); import g, take
g.POS[:]=[320,128]
take.menu('project',36); g.settle(hold=2.5); g.click(200,114); g.typ('Drawings:'); g.key('Return'); g.settle(hold=2.5); g.click(200,127); g.typ('dooryard.dat'); g.click(67,142); g.settle(hold=3,limit=20); g.view('reopened-final',g.settle(hold=1))
g.Image.fromarray(g.settle(hold=1)).resize((640,512),0).save(g.W+'/shots/dooryard-reopened.png')
take.menu('project',46,(124,45)); g.settle(hold=2); g.click(200,127)
for i in range(4): g.key('BackSpace')
g.typ('-plan.iff'); g.view('planask',g.settle(hold=1)); g.click(67,142); g.settle(hold=3,limit=20)
