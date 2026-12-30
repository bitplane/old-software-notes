import subprocess,os,wave,concurrent.futures as c
W=os.path.expanduser('~/work/home-plan-dos')
L=[l.rstrip('\n').split('|') for l in open(W+'/scr/script.txt')]
def f(l):
    p=f'{W}/wav/{l[0]}.wav'; t=p+'.txt'
    if not(os.path.exists(t) and open(t).read()==l[1]):
        subprocess.run(['~/oldcad-data/shared/voice/speak',p,l[1]],check=True,capture_output=True); open(t,'w').write(l[1])
    w=wave.open(p); return l[0],w.getnframes()/w.getframerate()
with c.ThreadPoolExecutor(3) as x: r=list(x.map(f,L))
print(r,sum(d for _,d in r))
