#!/usr/bin/python3 -I
# mk.py NAME... - make the drawings of that name: new, draw, save NAME.iso, export NAME.emf
import sys,os,time,shutil,importlib.util as u,importlib.machinery as m
W=os.path.expanduser('~/work/isoptikon')
l=m.SourceFileLoader('iso',W+'/tools/iso'); s=u.spec_from_loader('iso',l); iso=u.module_from_spec(s); l.exec_module(iso)
sys.path.insert(0,W+'/tools'); from specs import S
def run(words):
    for w in words: iso.word(w)
for n in sys.argv[1:]:
    setup,draw,reset,opt=S[n]
    run(['new']+setup+draw+([] if 'active' in opt else ['off'])+['save:'+n,'w:.3','view:'+n,'Emf',opt.split('frame=')[1] if 'frame=' in opt else 'D:-7.2,5.6:7.4,-5.9','w:.7','ex:%s.emf'%n])
    if not os.path.exists(W+'/box/pfx/drive_c/work/%s.emf'%n): print('NO EMF',n)
    run(['new']+reset)
