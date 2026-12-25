# flange.py - practice piece: a blank cover flange, front view and cut, at the speed of a person
import sys,os; sys.path.insert(0,os.path.expanduser('~/tmp/megacad-learn/tools')); from mc import *
import mc
new(); attr('#','#','#','#','#')
hand()
attr(S=4); line((14,90),(126,90)); line((70,34),(70,146)); line((144,90),(172,90)); line((144,129),(166,129)); line((144,51),(166,51)); pts(R[9],(70,90),(109,90)); lap('centre lines'); attr(S='#')
shot('f1')
pts(R[9],(70,90),(120,90)); lap('rim')
attr(S=2); pts(R[9],(70,90),(95,90)); attr(S='#'); pts(R[9],(70,129),(74.5,129)); lap('spigot and first hole')
edit(R[9]); picks((74.5,129)); kb(); xy(70,90); nap(.8); sel(60); key('Return'); nap(.9); sel(5); key('Return'); nap(.9)
for i in range(4):
    if i: sel(60)
    key('Return'); nap(.7); 
    shot('r%d'%i)
home(); lap('ring of holes'); shot('f2')
line((150,40),(160,40),(160,65),(166,65),(166,115),(160,115),(160,140),(150,140),(150,40))
for y in (46.5,55.5,124.5,133.5): line((150,y),(160,y))
lap('cut'); shot('f3')
hatch((155,43),col=0,row=0); hatch((155,90),col=0,row=0); hatch((155,137),col=0,row=0); lap('hatching'); shot('f4')
saveas('FLANGE1.PRT')
