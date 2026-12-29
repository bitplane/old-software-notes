"""htmltext.py SRC OUT: plain text of every .htm in SRC (scripts left out), one .txt each."""
import os, sys, glob, re
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.out=[]; s.skip=0
    def handle_starttag(s,t,a):
        a=dict(a)
        if t in ('script','style'): s.skip+=1
        if t in ('p','br','tr','h1','h2','h3','h4','li','table','div'): s.out.append('\n')
        if t=='img' and a.get('src'): s.out.append('[img %s %s]'%(os.path.basename(a['src']),a.get('alt') or ''))
        if t=='input': s.out.append('[%s %s]'%(a.get('type','input'),a.get('value') or a.get('name') or ''))
    def handle_endtag(s,t):
        if t in ('script','style'): s.skip=max(0,s.skip-1)
    def handle_data(s,d):
        if not s.skip: s.out.append(re.sub(r'\s+',' ',d))
src,out=sys.argv[1],sys.argv[2]
os.makedirs(out,exist_ok=True)
for f in glob.glob(os.path.join(src,'*.htm')):
    p=P(); p.feed(open(f,encoding='cp1252',errors='replace').read())
    t=re.sub(r'\n\s*\n\s*','\n\n',''.join(p.out))
    open(os.path.join(out,os.path.basename(f)[:-4]+'.txt'),'w').write(t)
