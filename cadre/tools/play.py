#!/usr/bin/python3 -I
# play.py SCENES.txt NAME [NAME...] - (EMU_HOST) play named scenes in CADRE at hand speed, note when each line of the script starts
# A scene starts with "== NAME". Words: id=a1 (a line of the script starts), "(" and ")" (cut out of the film), x,y click, r:x,y right click, d:x,y double click, m:x,y move,
# drag:x,y:x,y, hold:x,y:SECONDS, t:text (with _ for a space), k:key, wipe (empty a field), w:seconds, settle, shot:name
import sys,subprocess,os,time,json
H=os.path.expanduser('~/tmp/cadre-learn/tools/'); F=os.path.expanduser('~/tmp/cadre-film/'); E={**os.environ,'DISPLAY':':401','PATH':H+':'+os.environ['PATH']}; T0=time.time(); marks=[]; pos=[700,600]
def x(*a): subprocess.run(['xdotool',*map(str,a)],env=E,check=True)
def glide(X,Y,sec=None):
    d=((X-pos[0])**2+(Y-pos[1])**2)**.5; sec=sec or min(.75,.18+d/1100); n=max(2,int(sec*40)); a=[]
    for i in range(1,n+1):
        q=i/n; q=q*q*(3-2*q); a+=['mousemove',round(pos[0]+(X-pos[0])*q),round(pos[1]+(Y-pos[1])*q),'sleep','%.3f'%(sec/n*.8)]
    x(*a); pos[:]=[X,Y]
def P(s): return [int(q) for q in s.split(',')]
FILM='film' in sys.argv; NAMES=[n for n in sys.argv[2:] if n!='film']; rec=None
def record(n):          # 'film' among the names: record each scene to rec/NAME.mkv, only the program's window, with its own marks
    global rec,T0; log=F+'rec/'+n+'.log'
    rec=subprocess.Popen(['ffmpeg','-y','-thread_queue_size','512','-f','x11grab','-framerate','30','-video_size','1024x768','-i',':401+1,22','-c:v','libx264','-preset','ultrafast','-threads','4','-crf','4','-pix_fmt','yuv444p',F+'rec/'+n+'.mkv'],stdin=subprocess.DEVNULL,stderr=open(log,'w')); t=time.time()
    while time.time()-t<10 and 'Output #0' not in open(log).read(): time.sleep(.02)
    T0=time.time(); marks.clear()
def finish(n):
    if rec: time.sleep(.6); rec.send_signal(2); rec.wait(); json.dump(marks,open(F+'rec/'+n+'.json','w'))
S={}; k=None
for l in open(sys.argv[1]):
    l=l.split(' #')[0].strip()
    if l.startswith('== '): k=l[3:]; S[k]=[]
    elif l and k: S[k]+=l.split()
for name in NAMES:
    if FILM: record(name); time.sleep(.5)
    for a in S[name]:
        c,_,v=a.partition(':')
        if a.startswith('id=') or a in '()': marks.append([a.replace('id=',''),round(time.time()-T0,2)]); continue
        if a=='settle': subprocess.run([H+'settle','20'],env=E)
        elif a=='wipe': x('key','--repeat','14','--delay','15','BackSpace','key','--repeat','14','--delay','15','Delete'); time.sleep(.1)
        elif c=='shot': subprocess.run([H+'shot',v],env=E)
        elif c=='w': time.sleep(float(v))
        elif c=='t': x('type','--delay','105','--',v.replace('_',' ')); time.sleep(.1)
        elif c=='k': x('key',v); time.sleep(.22)
        elif c=='m': glide(*P(v))
        elif c=='drag': p,q=v.split(':'); glide(*P(p)); time.sleep(.15); x('mousedown',1); time.sleep(.2); glide(*P(q),1.1); time.sleep(.2); x('mouseup',1); time.sleep(.2)
        elif c=='hold': p,q=v.split(':'); glide(*P(p)); x('mousedown',1); time.sleep(float(q)); x('mouseup',1); time.sleep(.15)
        elif c=='r': glide(*P(v)); time.sleep(.12); x('click',3); time.sleep(.25)
        elif c=='d': glide(*P(v)); time.sleep(.12); x('click','--repeat',2,'--delay',90,1); time.sleep(.25)
        elif ',' in a: glide(*P(a)); time.sleep(.12); x('click',1); time.sleep(.22)
        else: sys.exit('what is '+a)
        if subprocess.run([H+'crashed'],env=E).returncode==0: marks.append(['CRASH',round(time.time()-T0,2)]); print('CRASH at',name,a); json.dump(marks,open(F+'marks-'+'-'.join(NAMES)+'.json','w')); finish(name); sys.exit(1)
    marks.append(['end',round(time.time()-T0,2)]); finish(name) if FILM else None
json.dump(marks,open(F+'marks-'+'-'.join(NAMES)+'.json','w')); print(json.dumps(marks))
