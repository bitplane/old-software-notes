import os,re,sys,glob,html
for d in sys.argv[1:]:
    for f in sorted(f for f in glob.glob(d+'/**/*',recursive=True) if 'HTM' in f.upper() and os.path.isfile(f)):
        t=open(f,encoding='latin-1').read()
        t=re.sub(r'(?is)<(h\d)[^>]*>',lambda m:'\n## ',t); t=re.sub(r'(?i)<(p|br|li|tr)[^>]*>','\n',t); t=html.unescape(re.sub(r'<[^>]+>','',t))
        print('\n=== '+f.split('/',1)[1]); print(re.sub(r'\n\s*\n+','\n',re.sub(r'[ \t\r]+',' ',t)).strip())
