import sys; sys.path.insert(0,'s'); from lib import *
from spec import S
def step(s):
    op=s[0]
    if op=='shape': shape(s[1],s[2] if len(s)>2 else True); view('i')
    elif op=='all': selall()
    elif op=='sel': sel(s[1])
    elif op=='prop': prop(s[1])
    elif op in('move','rot','scale'): xform(op,*s[1:])
    elif op=='key': reminder(); k(*s[1:],t=1.5)
    elif op=='view': view(s[1])
    elif op=='save': save(s[1])
    elif op=='py': s[1]()
    elif op=='keyclick': reminder(); k(s[1],t=.7); k(s[2],t=1); c(*s[3],t=2)
    elif op=='extrude': extrude(**s[1])
    elif op=='smooth': reminder(); k('alt+t',t=.5); k('m',t=.8); c(277,281,.5); w(3); shot('sm_a',crop='900x610+0+0'); c(200,76,.5); k(*(['Right']*9),t=1); shot('sm_b',crop='900x610+0+0'); c(385,76,8); c(564,40,3); reminder(); shot('sm_c',crop='900x610+0+0')
    elif op=='unit': unit(*s[1:])
    elif op=='front': reminder(); k('alt+v',t=.6); k('v',t=.8); k('f',t=2)
    elif op=='shot': shot(s[1],crop='900x610+0+0')
    else: raise ValueError(op)
resume()
for name in sys.argv[1:]:
    print('--',name,flush=True)
    spec=S[name]
    try:
        t0=time.time(); ensure(); clear(); aside(name); new()
        if title()!='unnamed - Inquire Design': clear(); new()
        if title()!='unnamed - Inquire Design': raise RuntimeError('not new: '+title())
        for s in spec['steps']: step(s)
        if spec.get('final')=='ctrl+s': reminder(); k('ctrl+s',t=3); t=title()
        else: t=save(name)
        t=title()
        ok=t.startswith('C:\\d\\%s.ipf'%name)
        for x in spec.get('exports',['wrl1','dxf']): export(x,name)
        print(int(time.time()-t0),'s',name,'saved' if ok else 'TITLE '+t)
        report(name)
        shot('m_'+name,crop='760x520+146+60',scale='50%')
    except Exception as e:
        print(name,'FAIL',e); shot('fail_'+name); k('Escape','Escape',t=1)
pause()
