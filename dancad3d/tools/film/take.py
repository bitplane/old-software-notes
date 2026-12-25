# filming: take(NAME, steps...) records them, with the time of every key in rec/NAME.json
import subprocess,json
os.chdir(D); os.makedirs('rec',exist_ok=True); EV=[]; _kk,_aa=s.k,s.ask
def mark(n): EV.append((time.time(),'>'+str(n)))
def k3(keys,wait=.45):
    for q in keys.split(): EV.append((time.time(),q)); _kk(q,wait)
def ask3(t,wait=.6): EV.append((time.time(),'='+str(t))); _aa(t,wait)
s.k=k3; s.ask=ask3
def take(n,*F,hold=1.5):
    if os.path.exists('rec/stop'): os.remove('rec/stop')
    EV.clear(); p=subprocess.Popen(['nice','-n','5','python3','recorder.py',n]); time.sleep(1.5)
    for f in F:
        mark(f.__name__); f(); still(); time.sleep(hold)
    mark('end'); time.sleep(.5); open('rec/stop','w').close(); p.wait(); t0=float(open(f'rec/{n}.t0').read())
    json.dump([(round(t-t0,2),e) for t,e in EV],open(f'rec/{n}.json','w')); shot(n); print(n,' '.join(f'{t-t0:.1f}{e}' for t,e in EV if e[0]=='>'),flush=True)
