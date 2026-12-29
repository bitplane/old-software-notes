import os,subprocess,sys
W=os.path.expanduser('~/work/draw4d-pro'); J=W+'/amiga'
sys.path.insert(0,W)
def d(*a): subprocess.run(['python3',J+'/d3.py','161',*a],check=True)
BS=['BackSpace']*16+['Delete']*16
def load(n): subprocess.run(['python3',W+'/load.py',n],check=True,capture_output=True); d('sleep:2')
def save(n):
    d('drag:3:150,48:130,108','sleep:2','160,130,1','sleep:1','330,268,1',*BS,'@'+n,'365,286,1','sleep:3','135,112,1','sleep:3')
def pts(n):
    r=subprocess.run(['python3','-I',W+'/pt.py',J+'/results/'+n],capture_output=True,text=True); return (r.stdout+r.stderr).strip()
ICON={'1R':(921,170),'2L':(867,206),'4L':(867,265),'4R':(921,265),'5R':(921,294),'6R':(921,323),'7R':(921,352),'8L':(867,382),'8R':(921,382),'9L':(867,411),'9R':(921,411),'12R':(921,499),'13L':(867,528)}
ref=pts('two.4d'); print('two:',ref)
for t in sys.argv[1:]:
    load('two.4d'); x,y=ICON[t]
    d('%d,%d,1'%(x,y),'sleep:3','shot:t%s-a'%t,'516,318,1','sleep:3','shot:t%s-b'%t,'drag:1:516,318:570,350','sleep:2','shot:t%s-c'%t,'570,350,3','sleep:3','shot:t%s-d'%t)
    subprocess.run(['python3',W+'/dismiss.py'])
    save('x%s.4d'%t); p=pts('x%s.4d'%t) if os.path.exists(J+'/results/x%s.4d'%t) else 'NOT SAVED'
    print(t,'UNCHANGED' if p==ref else p)
f=[]
for t in sys.argv[1:]:
    for k in 'abcd': f+=['-label',t+k,W+'/amiga/shots/t%s-%s.png[920x580+50+40]'%(t,k)]
subprocess.run(['montage',*f,'-tile','4x','-geometry','380x240+3+3',W+'/pics/t.png'],check=True)
