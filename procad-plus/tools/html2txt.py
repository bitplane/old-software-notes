import sys,re,html,glob,os
for f in sorted(sys.argv[1:]):
    s=open(f,encoding='latin-1').read()
    s=re.sub(r'(?is)<(script|style).*?</\1>','',s)
    s=re.sub(r'(?i)<(br|/p|p|/h\d|li|/tr|h\d)[^>]*>','\n',s); s=re.sub(r'<[^>]+>','',s)
    s=html.unescape(s.replace('\r',' ')); s=re.sub(r'[ \t]+',' ',s); s=re.sub(r'\n\s*\n+','\n',s)
    print('=====',os.path.basename(f)); print(s.strip())
