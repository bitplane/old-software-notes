import sys,re,html,glob,subprocess,os,urllib.parse
os.chdir(sys.argv[1])
want=sys.argv[2:]
for f in sorted(glob.glob('l*.html')):
    for href,name in re.findall(r'<a href="([^"]*)">([^<]*)</a>',open(f,encoding='utf-8',errors='replace').read()):
        n=html.unescape(name).split('/')[-1]
        if n in want:
            out=re.sub(r'[^A-Za-z0-9._-]+','_',n)
            url='https:'+html.unescape(href) if href.startswith('//') else html.unescape(href)
            r=subprocess.run(['curl','-sSL','-m','90','-o',out,'-w','%{http_code} %{size_download}',url],capture_output=True,text=True)
            print(out,r.stdout,r.stderr); print('  ',url); want.remove(n)
