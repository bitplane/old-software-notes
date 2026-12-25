#!/usr/bin/env python3
"""collect.py - puts the test scenes, exports and screen pictures into data/ with plain endings, and looks into each for things that don't belong"""
import os,shutil,re,glob,subprocess
B=os.path.expanduser('~/tmp/3d-editor-learn'); S=B+'/drawings'; D=B+'/data'
VIEWS={} 
names=sorted(f[:-4] for f in os.listdir(S) if f.endswith(',050') and not f.startswith('t-'))
words=open(B+'/private/words.txt').read().split()      # names and places that mustn't be in any file
bad=re.compile('|'.join(map(re.escape,words)).encode(),re.I)
for n in names:
    shutil.copy(f'{S}/{n},050',f'{D}/{n}.050')
    for k in('qrt','bau'):
        if os.path.exists(f'{S}/{n}-{k}'): shutil.copy(f'{S}/{n}-{k}',f'{D}/{n}.{k}')
    for f in glob.glob(f'{S}/{n}-*,aff'): shutil.copy(f,f'{D}/'+os.path.basename(f)[:-4]+'.draw')
for f in sorted(os.listdir(D)):
    if os.path.isfile(D+'/'+f) and not f.endswith('.md'):
        b=open(D+'/'+f,'rb').read(); m=bad.search(b)
        if m: print('LOOK',f,m.group())
import importlib.util
sp=importlib.util.spec_from_file_location('c',B+'/tools/compare.py'); c=importlib.util.module_from_spec(sp); sp.loader.exec_module(c)
for n in names:                                  # only the pictures that show the scene as it was saved
    s=c.r.Scene(open(f'{S}/{n},050','rb').read())
    for v in('xy','yz','xz','iso','persp'):
        f=f'{B}/shots/{n}-{v}.png'
        if os.path.exists(f):
            m,x=c.differ(s,v,f)[2:]
            if m+x<40 or n=='zoomed': shutil.copy(f,f'{D}/screen/{n}-{v}.png')
            else: print('old picture',n,v,m,x)
print(len(names),'scenes,',len(os.listdir(D)),'files')
