import os,sys
exec(open(os.path.expanduser('~/work/3d-zeichnen-atari-data/s2/lib.py')).read())
exec(open(W+'/s2/recipes.py').read())
def make(name):
    short,steps=RECIPES[name]
    load('EMPTY.CRD')
    for s in steps:
        if s=='*': star()
        elif s=='-': minus()
        elif s[0]=='h': H(s[1],s[2])
        elif s[0]=='load': load(s[1]+'.CRD')
        elif s[0]=='merge': load(s[1]+'.CRD',True)
        else: pt(*s)
    got=save(short+'.CRD')
    print(name,got[0],' '.join(got[1:])[:400],flush=True)
T0=time.time()
for n in sys.argv[1:]:
    if time.time()-T0>float(os.environ.get('LIMIT','430')): print('time: stopped before',n); break
    make(n)
