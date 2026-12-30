# makes the step files of the film; usage: steps.py snap|film
import json,sys,os
D=os.path.expanduser('~/work/design-your-own-home-architecture/film/')
if not os.path.isdir(D): D=D.replace('/tmp/oc-','/work/oc-')
box=os.path.expanduser('~/work/design-your-own-home-architecture/film/')   # as seen in the box
T=json.load(open(D+'len.json')); film=sys.argv[1]=='film'
def P(x,y): return (round(135+20*x), round(157+18.2*y))
def d(a,b,s=1.1,then=.4): x1,y1=P(*a); x2,y2=P(*b); return [f'd {x1} {y1} {x2} {y2} {s}',f'w {then}']
def c(x,y,then=.4): return [f'c {x} {y}',f'w {then}']
def menu(mx,iy,then=1.0): return [f'p {mx} 51','w .5',f'r {mx} {iy} .8',f'w {then}']
def drag(a,b,then=.8,s=1.2): return [f'd {a[0]} {a[1]} {b[0]} {b[1]} {s}',f'w {then}']
T_={'arrow':93,'wall':147,'rect':175,'oval':229,'dim':367,'text':394}
def tool(n): return c(63,T_[n])
def col(n): return c({'black':322,'gray':340,'brown':358,'cyan':520,'white':590}[n],442)
empty=(600,370)
def text(x,y,s): X,Y=P(x,y); return tool('text')+c(X,Y,.6)+['t '+s,'w .3']+tool('arrow')+c(*empty)
A={}
A['03']=['w .6','m 195 335 1.6','w 1.2','m 515 335 1.6','w .6','m 515 175 1.4','w .5','m 560 300 1.5']
A['04']=['m 300 150 1.2','w 1.4']+menu(600,271,1.8)+c(208,188,.7)+c(256,335,.7)+c(216,395,1)+['oa m','w 1','m 195 175 1.2']
A['05']=['w .8']+tool('wall')+['w .8']+c(60,464)
A['06']=d((3,1),(19,1),1.4,.5)+d((19,1),(19,11))+d((19,11),(3,11),1.4)+d((3,11),(3,1))
A['07']=d((12,1),(12,7),1.3,.6)+d((12,7),(19,7),1.3,.6)
A['08']=['w .6']+menu(468,106,3)+['m 122 318 1.2']
A['09']=c(122,318,4)+drag((397,280),(245,331),.6,1.8)
A['10']=menu(468,106,3)+c(122,318,4)+drag((397,280),(415,258),.6,1.5)
A['11']=menu(468,134,3)+c(236,319,4)+drag((397,280),(285,175),.6,1.5)
A['12']=menu(468,134,3)+c(236,319,4)+menu(297,163,2.5)+drag((388,276),(196,248),.6,1.5)
A['13']=c(*empty)+tool('rect')+c(60,433)+c(376,468,.6)+d((12,1),(19,7),1.6,.8)+tool('arrow')+c(452,235,.6)+menu(297,106,1.5)+c(*empty)+col('white')
A['14']=menu(468,79,3)+c(584,158,4)+drag((397,280),(477,213))
A['15']=menu(468,79,3)+c(583,235,4)+drag((390,265),(405,201))
A['16']=menu(468,79,3)+c(352,318,4)+drag((397,280),(497,272))
A['17']=['w .5']+c(*empty)+c(60,433,.8)+tool('rect')+['w .8']+col('cyan')
A['18']=d((3.5,2.5),(8,9.5),2.2,1.4)+col('white')+d((4,3),(5.5,4),.9)+d((6,3),(7.5,4),.9)
A['19']=['w 1']+tool('arrow')+c(268,338,.6)+['oa t','w 1.5','m 300 305 1','w .5','m 272 325 1']
A['20']=['w .5']+drag((245,333),(345,333),.8,2)+c(*empty)
A['21']=c(232,260,.6)+['oa i','w 4','s info','m 532 344 1.4','w .6']+c(532,344,.8)+c(*empty)
A['22']=col('gray')+tool('rect')+d((16,8.5),(18,10.5),.9)+col('white')+tool('oval')+d((16.5,9),(17.5,10),.7)+col('brown')+tool('oval')+d((12.5,8.5),(15.5,10.5),1.2)
A['23']=tool('arrow')+c(*empty)+col('black')+text(4.8,6.2,'BED')+text(5,1.1,'HIRED MAN')
A['24']=['w .4']+tool('dim')+d((3,12),(19,12),2,.8)
A['25']=d((1.5,1),(1.5,11),1.5,1)+d((12,8),(19,8),1.2,.6)+d((20,1),(20,7),1.2,.4)
A['26']=tool('arrow')+c(*empty)+col('white')+['oa s','w 2.5','t HIREDMAN','w .6','k Return','w 7']
A['27']=['w .8']+menu(125,437,2)+['s quitbox','c 248 309','w 6']
A['28']=['w .6','oa o','w 3','t h','w 1.2','s openbox','c 505 273','w 9']
A['29']=['m 640 420 2','w 2','m 600 375 2','w 3']
order=sorted(A); GAP=.45
def part(name,ls,pre=(),post=()):
    o=list(pre)
    if film: o.append('rec '+box+name+'.avi')
    for l in ls:
        o+=['mark '+l]+A[l]+['until %.2f'%(T[l]+GAP),'s L'+l]
    if film: o+=['w 1','stop']
    o+=list(post)
    open(D+name+'.steps','w').write('\n'.join(o)+'\n')
part('p1',[x for x in order if x<'14'],['load fresh','w 1','m 560 300 .5','w .5'])
part('p2',[x for x in order if '14'<=x<'23'])
part('p3',[x for x in order if '23'<=x<'28'],post=['w 25','s finder2'])
o=(['rec '+box+'p3b.avi'] if film else [])+['mark 27b','w .4','m 118 165 1.2','w .3','dc 118 165','w 5']+(['stop'] if film else [])+['w 40','s title','w 7','s title2','w 55','s again']
open(D+'p3b.steps','w').write('\n'.join(o)+'\n')
part('p4',[x for x in order if x>='28'])
