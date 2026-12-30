# speaks lines.txt into v*.wav and writes len.json; run on the host
import subprocess,wave,json,os,sys,concurrent.futures as c
d=os.path.expanduser('~/work/design-your-own-home-architecture/film/')
L=[l.rstrip('\n').split('|') for l in open(d+'lines.txt') if '|' in l]
only=sys.argv[1:]
T=json.load(open(d+'len.json')) if only else {}
def f(l):
    o=d+'v%s.wav'%l[0]; subprocess.run(['~/oldcad-data/shared/voice/speak',o,l[1]],capture_output=True,check=True)
    w=wave.open(o); return l[0],w.getnframes()/w.getframerate()
with c.ThreadPoolExecutor(4) as e: T.update(e.map(f,[l for l in L if not only or l[0] in only]))
json.dump(T,open(d+'len.json','w')); print(T, sum(T.values()))
