#!/usr/bin/python3 -I
# bmp.py NAME... - open NAME.iso again and export the same frame as NAME.bmp
import sys,os,time,importlib.util as u,importlib.machinery as m
W=os.path.expanduser('~/work/isoptikon')
l=m.SourceFileLoader('iso',W+'/tools/iso'); s=u.spec_from_loader('iso',l); iso=u.module_from_spec(s); l.exec_module(iso)
for n in sys.argv[1:]:
    for w in ['open:%s.iso'%n,'Bmp','D:-7.2,5.6:7.4,-5.9','w:.7','ex:%s.bmp'%n]: iso.word(w)
    print(n,os.path.getsize(W+'/box/pfx/drive_c/work/%s.bmp'%n))
