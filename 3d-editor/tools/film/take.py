"""take.py NAME STEP... - records those steps of film.py ('start' first: off camera), with the time of every click in rec/NAME.json"""
import sys,os,time,json,subprocess; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import f,ed,film
R=os.path.expanduser('~/tmp/3d-editor-film/rec'); os.makedirs(R,exist_ok=True); EV=[]; _do=ed.do
def do(c):
    if c[:2]=='s:': return                       # no pictures while recording
    EV.append((time.time(),c)); _do(c)
ed.do=do
n=sys.argv[1]; S=sys.argv[2:]
if S[0]=='start': film.start(); f.go('m:300,300','w:1'); S=S[1:]
if os.path.exists(R+'/stop'): os.remove(R+'/stop')
EV.clear(); p=subprocess.Popen(['nice','-n','2','python3',os.path.dirname(os.path.abspath(__file__))+'/recorder.py',n]); time.sleep(2.5)
try:
    for x in S: EV.append((time.time(),'>'+x)); getattr(film,x)(); time.sleep(1.2); print(x,round(time.time()-EV[0][0],1),flush=True)
    EV.append((time.time(),'>end')); time.sleep(1)
finally: open(R+'/stop','w').close(); p.wait(timeout=60); os.remove(R+'/stop')
t0=float(open(f'{R}/{n}.t0').read()); json.dump([(round(t-t0,2),e) for t,e in EV],open(f'{R}/{n}.json','w'))
