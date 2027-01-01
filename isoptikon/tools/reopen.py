#!/usr/bin/python3 -I
# reopen.py NAME... - open each NAME.iso again, check the title, take the drawing area as shots/re-NAME.png
import sys,os,time,importlib.util as u,importlib.machinery as m
W=os.path.expanduser('~/work/isoptikon')
l=m.SourceFileLoader('iso',W+'/tools/iso'); s=u.spec_from_loader('iso',l); iso=u.module_from_spec(s); l.exec_module(iso)
for n in sys.argv[1:]:
    try:
        for i in range(3):
            if iso.title().startswith(n+'.iso '): break
            iso.x('key','Escape'); iso.word('open:%s.iso'%n); time.sleep(.5)
        if not iso.title().startswith(n+'.iso '): print('FAIL',n,iso.title(),flush=True); continue
        time.sleep(.4); iso.word('view:re-'+n); print('ok',n,flush=True)
    except (Exception,SystemExit) as e: print('FAIL',n,e,flush=True)
