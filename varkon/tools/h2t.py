#!/usr/bin/env python3
# h2t.py FILE... - web pages as plain text
import sys,re,html
for f in sys.argv[1:]:
    t=open(f,encoding='latin1').read(); t=re.sub(r'(?is)<(script|style).*?</\1>','',t); t=re.sub(r'(?i)<(br|p|tr|h\d|li|pre|/pre|div)[^>]*>','\n',t)
    t=html.unescape(re.sub('<[^>]+>',' ',t)); t=re.sub(r'[ \t]+',' ',t); t=re.sub(r'\s*\n\s*','\n',t); print('=====',f.split('/')[-1]); print(t.strip())
