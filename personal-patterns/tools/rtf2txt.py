import re,sys
s=open(sys.argv[1],encoding='cp1252',errors='replace').read()
titles=[]
pages=re.split(r'\\page\b',s)
for n,p in enumerate(pages):
    t=re.findall(r'\$\{\\footnote\s*([^}]*)\}',p)
    t=t or re.findall(r'\$\\footnote\s*([^}]*)\}',p)
    q=re.sub(r'\{\\footnote[^}]*\}|[#$K+]\{\\footnote[^}]*\}|[#$K+>]\\footnote[^}]*\}','',p)
    q=re.sub(r'\{\\fonttbl(\{[^}]*\})*\}|\{\\colortbl[^}]*\}','',q)
    q=re.sub(r'\\\'([0-9a-f]{2})',lambda m:bytes.fromhex(m.group(1)).decode('cp1252','replace'),q)
    q=re.sub(r'\{\\v ([^}]*)\}',r' [->\1]',q)
    q=re.sub(r'\\(par|line)\b ?','\n',q)
    q=re.sub(r'\\tab\b ?','\t',q)
    q=re.sub(r'\\bm[clr]\{([^}]*)\}|\\\{bm[clr] ([^}]*)\\\}',lambda m:'[picture %s]'%(m.group(1) or m.group(2)),q)
    q=q.replace('\\{','\x01').replace('\\}','\x02')
    q=re.sub(r'\\[a-z]+-?\d* ?','',q)
    q=q.replace('{','').replace('}','').replace('\x01','{').replace('\x02','}')
    q=re.sub(r'\n\s*\n+','\n\n',q).strip()
    if q or t:
        print('== topic %d: %s\n%s\n'%(n+1,' / '.join(x.strip() for x in t),q))
