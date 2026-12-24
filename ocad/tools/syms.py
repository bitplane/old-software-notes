#!/usr/bin/env python3
# syms.py NAME... - print the mouse and key words that make our own symbols, one word per line
import sys,shlex
def st(p,v): return f'set:{p}:{v}'
def open_(kind): return ['k:alt+s','k:n','win:New Symbol','w:.2',f'400,{dict(point=349,line=369,area=389,text=409,ltext=429,rect=449)[kind]}','414,505','win:'+dict(point='Point Symbol',line='Line Symbol',area='Area Symbol',text='Text Symbol',ltext='Line Text Symbol',rect='Rectangle symbol')[kind],'w:.3']
ED=['668,81','z:100:0.27,0.135']   # symbol editor: straight mode
DONE=['252,111','w:.6','settle','z:12.5:0,0']
def dot(c,d,at='0,0'): return ['531,110',f'col:{c}',f'dia:{d}',f'g:{at}']
def ring(c,w,d,at='0,0'): return ['506,110',f'col:{c}',f'lw:{w}',f'dia:{d}',f'g:{at}']
def line(c,w,*p): return ['456,110',f'col:{c}',f'lw:{w}','G:'+':'.join(p),'g:2.5,-2.5']
def area(c,*p): return ['481,110',f'col:{c}','G:'+':'.join(p),'g:2.5,-2.5']
def icon(btn,*w): return [btn,'win:Edit Icon','w:.2']+['ic:'+x for x in w]+['415,508','w:.4','settle']
def point(no,name,parts,ic): return open_('point')+[f'F:{no},{name}','edit:463,461']+ED+parts+DONE+icon('669,431',*ic)+['669,371','w:.4','settle']
def lin(no,name,ic,colour=0,width=0,round_=0,start=0,end=0,pointed=0,a=0,b=0,min2=0,C=0,D=0,E=0,n=0,nd=0,A=0,B=0,K=0,S=0,T=0,mode=0,dw=0,fill=None,lc=0,lw=0,rc=0,rw=0,da=0,dg=0,dec=0,last=0):
    w=open_('line')+[st('455,296',no),st('505,328',name)]
    if colour: w+=[f'cb:505,361:{colour}']
    if width: w+=[st('435,392',width)]
    if round_: w+=['416,418']
    if start: w+=[st('515,477',start)]
    if end: w+=[st('515,505',end)]
    if pointed: w+=['496,530']
    if a or b or C or D or E:
        w+=['383,253','settle']
        for v,y in((a,378),(b,406),(C,488),(D,516),(E,544)):
            if v: w+=[st(f'490,{y}',v)]
        if min2: w+=['348,432']
    if A or B or K or S or T:
        w+=icon('664,358',*ic)+['664,301','w:.5','settle','k:alt+s','k:e','win:Line Symbol','w:.3','438,253','settle']; ic=None
        for q,p in((A,'533,423'),(B,'566,459'),(K,'566,487'),(S,'566,514'),(T,'566,542')):
            if q: w+=['edit:'+p]+ED+q+DONE
        if n: w+=[st('517,368',n)]
        if nd: w+=[st('517,396',nd)]
    if mode:
        w+=['498,253','settle',f'cb:505,332:{mode}',st('450,357',dw)]
        if fill is not None: w+=['424,378',f'cb:505,402:{fill}']
        w+=[f'cb:505,449:{lc}',st('650,448',lw),f'cb:505,502:{rc}',st('650,501',rw)]
        if da: w+=[st('450,547',da),st('650,547',dg)]
    if dec: w+=['562,253','settle',f'332,{308+34*dec}',st('481,434',last)]
    return w+(icon('664,358',*ic) if ic else [])+['664,301','w:.4','settle']
def are(no,name,ic,fill=None,hatch=0,hc=0,hw=0,hd=0,a1=0,a2=0,struct=0,sw=0,sh=0,sa=0,parts=()):
    w=open_('area')+[st('470,320',no),st('520,352',name)]
    if fill is not None: w+=['439,382',f'cb:520,417:{fill}']
    if hatch: w+=['356,275','settle',f'{427+104*(hatch-1)},345',f'cb:500,415:{hc}',st('450,443',hw),st('450,471',hd),st('450,499',a1)]+([st('450,527',a2)] if a2 else [])
    if struct: w+=icon('674,384',*ic)+['673,320','w:.5','settle','k:alt+s','k:e','win:Area Symbol','w:.3','405,275','settle',f'{431+104*(struct-1)},351',st('440,410',sw),st('440,442',sh)]+([st('440,474',sa)] if sa else [])+['edit:453,512']+ED+list(parts)+DONE; ic=None
    return w+(icon('674,384',*ic) if ic else [])+['673,320','w:.4','settle']
# text: general page at y+... (dialog 262..762)
def txt(no,name,ic,font=None,colour=0,size=None,bold=0,ital=0,cs=0,ws=0,align=0,ls=0,ps=0,i1=0,i2=0,tabs=(),below=None,second=None):
    w=open_('text')+[st('460,282',no),st('520,306',name)]
    if font: w+=['520,330','w:.3','t:'+font,'k:Tab','w:.2']
    if colour: w+=[f'cb:520,354:{colour}']
    if size: w+=[st('450,378',size)]
    if bold: w+=['555,379']
    if ital: w+=['555,407']
    if cs: w+=[st('440,434',cs)]
    if ws: w+=[st('440,462',ws)]
    if align or ls or ps or i1 or i2:
        w+=['346,247','settle',f'cb:510,302:{align}']
        for v,y in((ls,328),(ps,361),(i1,393),(i2,425)):
            if v: w+=[st(f'478,{y}',v)]
    if tabs:
        w+=['406,247','settle']
        for t in tabs: w+=[st('440,294',t),'330,344','w:.2']
    if below: w+=['466,247','settle','427,309',f'cb:530,340:{below[0]}',st('440,372',below[1]),st('440,404',below[2])]
    if second: w+=['534,247','settle','433,291','520,321','w:.3','t:'+second[0],'k:Tab','w:.2',f'cb:520,353:{second[1]}',st('450,384',second[2])]+(['557,384'] if second[3] else [])+([st('450,414',second[4])] if second[4] else [])+([st('450,446',second[5])] if second[5] else [])
    return w+icon('694,360',*ic)+['693,296','w:.4','settle']
def ltx(no,name,ic,font=None,colour=0,size=None,bold=0,ital=0,cs=0,ws=0,align=0):
    w=open_('ltext')+[st('460,275',no),st('520,299',name)]
    if font: w+=['520,323','w:.3','t:'+font,'k:Tab','w:.2']
    if colour: w+=[f'cb:520,347:{colour}']
    if size: w+=[st('445,371',size)]
    if bold: w+=['549,372']
    if ital: w+=['549,400']
    if cs: w+=[st('435,427',cs)]
    if ws: w+=[st('435,455',ws)]
    if align: w+=[f'cb:480,483:{align}']
    return w+icon('695,353',*ic)+['695,289','w:.4','settle']
def rec(no,name,ic,colour=0,width=0,radius=0,grid=None):
    w=open_('rect')+[st('460,293',no),st('500,321',name)]
    if colour: w+=[f'cb:500,349:{colour}']
    w+=[st('440,377',width)]
    if radius: w+=[st('440,404',radius)]
    if grid:
        w+=['421,443',st('440,470',grid[0]),st('440,498',grid[1]),st('650,470',grid[2]),st('660,498',grid[3])]+(['421,535'] if grid[4] else [])
    return w+icon('674,356',*ic)+['675,291','w:.4','settle']
S={
'p1':lambda:point('101.0','Dot and ring',dot(3,1)+ring(0,.1,2),['disc:9:7,7:14,14','circle:0:3,3:18,18']),
'p2':lambda:point('102.0','Tree',area(6,'-1,-0.5','1,-0.5','0,1.5')+line(4,.2,'0,-1.5','0,-0.5'),['line:1:10,14:10,19','line:2:10,2:4,14','line:2:10,2:16,14','line:2:4,14:16,14']),
'p3':lambda:point('103.0','Arrow',line(5,.2,'-1.5,0','1.5,0')+line(5,.2,'1,0.5','1.5,0')+line(5,.2,'1,-0.5','1.5,0'),['line:4:3,10:18,10','line:4:14,6:18,10','line:4:14,14:18,10']),
'l1':lambda:lin('201.0','Plain line',['line:0:2,10:19,10'],width=.3),
'l2':lambda:lin('202.0','Round ends',['box:4:3,8:18,12'],colour=5,width=.8,round_=1),
'l3':lambda:lin('203.0','Dashed',['line:0:2,10:8,10','line:0:12,10:19,10'],width=.25,a=2,b=2,C=.7),
'l4':lambda:lin('204.0','Dotted',['box:0:3,9:5,11','box:0:9,9:11,11','box:0:15,9:17,11'],a=1.5,A=dot(0,.5)),
'l5':lambda:lin('205.0','Road',['box:11:0,7:21,14','line:0:0,6:21,6','line:0:0,15:21,15'],mode=1,dw=1.5,fill=1,lc=2,lw=.2,rc=2,rw=.2),
'l6':lambda:lin('206.0','Road with left side dashed',['line:0:0,15:21,15','line:0:1,6:8,6','line:0:12,6:19,6'],mode=2,dw=1.5,fill=1,lc=2,lw=.2,rc=2,rw=.2,da=2,dg=.8),
'l7':lambda:lin('207.0','Road with both sides dashed',['line:0:1,15:8,15','line:0:12,15:19,15','line:0:1,6:8,6','line:0:12,6:19,6'],mode=3,dw=1,lc=3,lw=.1,rc=5,rw=.3,da=1.5,dg=.5),
'l8':lambda:lin('208.0','Fence',['line:0:0,14:21,14','line:0:5,14:5,6','line:0:15,14:15,6'],width=.15,a=2,b=1,A=line(0,.15,'0,0','0,1')),
'l9':lambda:lin('209.0','All five symbols',['line:4:0,10:21,10','disc:9:0,7:6,13','disc:2:15,7:21,13'],colour=5,width=.2,a=6,b=3,A=dot(3,.6),B=ring(4,.1,.8),K=area(0,'-0.4,-0.4','0.4,-0.4','0.4,0.4','-0.4,0.4'),S=dot(6,1.4),T=line(0,.2,'-1,0.6','0,0')+line(0,.2,'-1,-0.6','0,0')),
'l10':lambda:lin('210.0','Gaps C D E',['line:1:0,10:7,10','line:1:10,10:13,10','line:1:16,10:21,10'],colour=4,width=.4,a=5,b=3,min2=1,C=1.5,D=.5,E=.3),
'l11':lambda:lin('211.0','Dots that shrink one way',['disc:9:1,6:8,13','disc:9:10,8:14,12','box:9:17,9:18,10'],a=2.5,A=dot(3,1),dec=1,last=40),
'l12':lambda:lin('212.0','Dots that shrink both ways',['disc:9:7,6:14,13','box:9:3,9:4,10','box:9:17,9:18,10'],a=2.5,A=dot(3,1),dec=2,last=40),
'l13':lambda:lin('213.0','Pointed ends',['line:9:0,10:21,10','box:9:5,9:16,11'],colour=3,width=1,start=3,end=3,pointed=1),
'l14':lambda:lin('214.0','Road with middle line',['box:11:0,5:21,16','line:0:0,4:21,4','line:0:0,17:21,17','line:0:2,10:9,10','line:0:13,10:19,10'],width=.15,start=1,end=1,a=2,b=2,C=1,mode=1,dw=2,fill=1,lc=2,lw=.25,rc=2,rw=.25),
'l15':lambda:lin('215.0','Two symbols in each gap',['line:0:0,10:4,10','box:0:7,9:9,11','box:0:12,9:14,11','line:0:17,10:21,10'],width=.25,a=4,b=2,C=2,n=2,nd=.8,A=dot(0,.4)),
'a1':lambda:are('301.0','Light green',['box:10:0,0:21,21'],fill=7),
'a2':lambda:are('302.0','Grey',['box:7:0,0:21,21'],fill=8),
'a3':lambda:are('303.0','Hatched',['line:4:0,10:10,0','line:4:0,21:21,0','line:4:10,21:21,10'],hatch=1,hc=5,hw=.15,hd=.85,a1=45),
'a4':lambda:are('304.0','Crossed on light blue',['box:14:0,0:21,21','line:1:0,7:21,7','line:1:0,15:21,15','line:1:7,0:7,21','line:1:15,0:15,21'],fill=9,hatch=2,hc=4,hw=.1,hd=1.4,a1=30,a2=120),
'a5':lambda:are('305.0','Dots in rows',['box:2:3,3:5,5','box:2:14,3:16,5','box:2:3,14:5,16','box:2:14,14:16,16'],struct=1,sw=2,sh=2,parts=dot(6,.6)),
'a6':lambda:are('306.0','Tufts in shifted rows',['line:2:3,3:5,7','line:2:7,3:5,7','line:2:13,13:15,17','line:2:17,13:15,17'],fill=7,struct=2,sw=3,sh=2,sa=20,parts=line(6,.15,'-0.4,0.4','0,-0.3')+line(6,.15,'0.4,0.4','0,-0.3')),
't1':lambda:txt('401.0','Plain text',['line:0:4,17:10,3','line:0:16,17:10,3','line:0:7,11:13,11'],font='Arial',size=12),
't2':lambda:txt('402.0','Bold italic in the middle',['line:9:4,17:12,3','line:9:14,17:12,3','line:9:7,11:13,11'],font='Arial',colour=3,size=16,bold=1,ital=1,align=1,cs=20,ws=150),
't3':lambda:txt('403.0','Paragraphs',['line:0:3,4:18,4','line:0:1,8:18,8','line:0:1,12:18,12','line:0:1,16:10,16'],font='Arial',size=8,align=3,ls=150,ps=1,i1=3,i2=1),
't4':lambda:txt('404.0','Tabs and a line below',['line:0:1,8:18,8','line:9:1,14:18,14'],font='Arial',size=10,tabs=(10,25),below=(3,.2,1)),
't5':lambda:txt('405.0','With a second font',['line:0:4,17:10,3','line:0:16,17:10,3','rect:11:1,1:20,20'],font='Arial',size=14,second=('Arial',1,14,1,.2,-.2)),
'x1':lambda:ltx('406.0','Text on a line',['line:4:2,16:10,6','line:4:10,6:19,16'],colour=5,size=10,cs=10),
'x2':lambda:ltx('407.0','Text over all of a line',['line:4:2,16:10,6','line:4:10,6:19,16','line:4:2,19:19,19'],colour=5,size=10,bold=1,align=3),
'r1':lambda:rec('501.0','Frame',['rect:0:2,4:19,17'],width=.3,radius=2),
'r2':lambda:rec('502.0','Grid with numbers',['rect:9:2,4:19,17','line:9:2,10:19,10','line:9:10,4:10,17'],colour=3,width=.2,grid=(10,8,2,'R',0)),
}
if __name__=='__main__':
    w=[]
    for n in sys.argv[1:]: w+=S[n]()
    print('\n'.join(w))
