from d import *
S=D+'/c/S/'
fresh()
for n in sys.argv[1:]:
    s.esc(3); s.open(n)
    if n+'.CCC' not in '\n'.join(lines()[:3]): raise Problem('wrong file '+n)
    s.menu('f','Export'); s.say('',''); s.key('y'); s.quiet(.6); s.esc(3)
    if not os.path.exists(S+n+'.CCX'): sh('ccx'); raise Problem('no ccx '+n)
    print('ok',n,flush=True)
