# makes the step files of the take (run in the box). Coordinates are snapshot pixels (704x231); conv.py maps them.
import json,sys,os
W=os.path.expanduser('~/work/animasia-3d'); D=W+'/film/'; sys.path.insert(0,W+'/scripts'); from conv import conv
T=json.load(open(D+'len.json')); GAP=.5
def c(x,y,then=.4): return [f'c {x} {y}',f'w {then}']
def menu(x,ix,iy,then=1.5): return [f'p {x} 22','w .7',f'r {ix} {iy}',f'w {then}']
def P(*pts,then=.35): 
    o=[]
    for h,v in pts: o+=[f'P {h} {v}',f'w {then}']
    return o
def turn(a,b): return ['kd Control','w .5',f'p {a} 130','w .8',f'm {b} 130 1.6','w 2.5',f'r {b} 130','w .8','ku Control','w 3']
def settime(sec): return menu(604,660,34,3)+['dc 402 40','w .8',f't {sec}','w 1']+c(496,40,4)
pointer,polygon,box,extrude,lathe,link,rotate=(80,46),(80,94),(80,106),(80,118),(80,130),(80,70),(80,58)
white,green,red=(65,209),(85,193),(65,185)
A={}
A['04']=['m 372 120 1.2','w .5','oa n','w 55']+c(*polygon,1)
A['05']=P((-21,118),(-13,118),(-13,-12),(9,-22),(21,-45),(9,-68),(-13,-80),(-21,-80),then=.55)+['k Return','w 3']
A['06']=c(*pointer,.8)+['kd Option / Solid Apple','w .5']+P((-21,118),then=1.2)+['kd Shift','w .3']+P((-21,-80),then=1)+['ku Shift','ku Option / Solid Apple','w .5']
A['07']=['w 1.5']+c(*lathe,8)+['m 450 150 1']
A['08']=c(*white,5)
A['09']=c(*box,.6)+['d 360 69 384 83','w 2.5']+c(*extrude,4)+c(*green,4)
A['10']=c(*polygon,1)+P((-130,-130),(-130,160),(130,160),(130,-130),(110,-130),(110,138),(-110,138),(-110,-130),then=.6)+['k Return','w 4']
A['11']=c(*extrude,5)+c(*red,5)
A['12']=['w 1.2']+c(*link,2)+['m 394 150 1','w .8','d 394 150 372 71','w 4']
A['13']=c(*pointer,.6)+c(150,100,1.5)+c(372,71,2)+c(*rotate,1)+turn(440,420)
A['14']=settime('01')+turn(420,460)
A['15']=settime('02')+turn(460,420)
A['16']=['w .8']+c(442,46,7)+c(442,46,7)
A['17']=c(114,46,7)+['p 300 91','w .7','r 300 102','w 4','m 262 194 1','w .8','m 316 194 1','w .6','m 396 194 1','w 1','p 460 91','w .7','r 460 114','w 3']+c(57,76,14)
A['18']=menu(534,560,46,40)+['m 460 150 1.2']
A['19']=menu(604,660,68,14)+c(274,96,2.5)+['m 610 112 1.2','w 1','m 535 127 1','w 1']
A['20']=c(126,171,6)+c(444,76,5)+['dc 287 97','w 22','s dlg']+c(444,149,2)
A['21']=['m 150 215 1','w 22']
A['22']=['w 1','m 440 69 1','w .8','m 585 70 1.2','w 1']+c(585,70,.2)
A['23']=['m 690 222 1','w 10']
A['24']=['w 6']
A['25']=c(400,150,8)+['s stopped']+c(345,44,16)+['s closed','oa s','w 10','s savebox','t Clock','w 3','s typed','k Return','w 40','s saved']
A['26']=['w .5','oa q','w 25','s finder']
A['27']=['m 215 72 1.2','w .5','dc 215 72','w 3']
A['28']=['oa o','w 12','s open1']+c(476,87,6)+['dc 287 97','w 22','s open2','m 250 98 1.2','w .5','dc 250 98','w 75','s opened']
A['29']=['oa o','w 14','s open3','dc 250 85','w 30','s animwin']+c(585,70,.2)
A['30']=['m 690 222 1','w 8','s end']
def part(name,ls,pre=(),post=(),rec=True):
    o=list(pre)
    if rec: o.append('rec '+D+name+'.avi')
    for l in ls:
        o+=['mark '+l]+A[l]+(['until %.2f'%(T[l]+GAP)])+['s L'+l]
    if rec: o+=['w .5','stop']
    o+=list(post)
    open(D+name+'.steps','w').write('\n'.join(map(conv,o))+'\n')
L=lambda a,b:['%02d'%i for i in range(a,b+1)]
open(D+'start.steps','w').write('\n'.join(map(conv,['dc 601 84','w 8','dc 215 72','w 125','s desk']))+'\n')
part('p1',L(4,21))
open(D+'render.steps','w').write('w 1500\ns rendered\n')
part('p2',L(22,26))
part('p3',['27'],post=['w 25','s splash','w 15','s splash2','w 20','s splash3','w 80','s again'])
part('p4',L(28,30))
