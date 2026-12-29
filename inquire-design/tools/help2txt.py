import re,html,os,sys
toc=open(sys.argv[1]+'/inquiredesign.hhc',encoding='latin-1').read()
out=[];depth=0;seen=set()
for m in re.finditer(r'<(/?)UL>|<param name="Name" value="([^"]*)">\s*<param name="Local" value="([^"]*)">|<param name="Name" value="([^"]*)">',toc,re.I):
    if m.group(1) is not None: depth+=-1 if m.group(1) else 1; continue
    name=m.group(2) or m.group(4); loc=m.group(3)
    out.append('\n'+'#'*max(1,depth)+' '+name+(f'  [{loc}]' if loc else ''))
    if loc:
        f=sys.argv[1]+'/'+loc.split('#')[0]
        if os.path.exists(f) and f not in seen:
            seen.add(f); t=open(f,encoding='latin-1').read()
            t=re.sub(r'(?is)<(script|style|head).*?</\1>','',t); t=re.sub(r'(?i)<img[^>]*src="([^"]*)"[^>]*>',r' {\1} ',t)
            t=re.sub(r'(?i)</(p|h\d|li|tr|div)>|<br>','\n',t); t=html.unescape(re.sub(r'<[^>]+>','',t))
            out.append('\n'.join(' '.join(l.split()) for l in t.split('\n') if l.strip()))
print('\n'.join(out))
