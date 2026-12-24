"""act.py DISPLAY OUT action... - click:X,Y (picture pixels) type:text key:Name wait:S; then takes a picture"""
import subprocess,sys,time,os
d,out=sys.argv[1:3]; e=dict(os.environ,DISPLAY=':'+d)
def x(*c): subprocess.run(['xte'],input='\n'.join(c)+'\n',text=True,env=e)
def go(dx,dy):
    while dx or dy:
        a=max(-20,min(20,dx)); b=max(-20,min(20,dy)); x(f'mousermove {a} {b}','usleep 15000'); dx-=a; dy-=b
for a in sys.argv[3:]:
    k,_,v=a.partition(':')
    if k=='click':
        X,Y=map(float,v.split(',')); 
        for _ in range(3): x(*['mousermove -90 -90','usleep 15000']*12)
        go(round((X-38)/1.395),round((Y-20)/1.395)); time.sleep(.2); x('mousedown 1','usleep 120000','mouseup 1'); time.sleep(.6)
    elif k=='type': x(*[z for c in v for z in ('str '+c,'usleep 60000')])
    elif k=='key': x('key '+v,'usleep 100000')
    elif k=='wait': time.sleep(float(v))
subprocess.run(['import','-window','root','-crop','960x748+160+138','+repage',out],env=e)
