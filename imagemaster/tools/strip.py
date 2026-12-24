import re,sys
for f in sys.argv[1:]:
    t=open(f,encoding='latin-1').read()
    t=re.sub(r'\\image\s+"[^"]*"(\s+[clr])?(\s+\d+)?','',t); t=re.sub(r'\\link\s+"\s*([^"]*?)\s*"\s+"[^"]*"',r'<\1>',t)
    t=re.sub(r'\\(node|title)\s+"([^"]*)"',lambda m:('\n## ' if m[1]=='node' else '# ')+m[2],t)
    t=re.sub(r'\\(next|prev|toc|index|help|dd)\s+"[^"]*"?','',t); t=re.sub(r'\\(ts|tc)\s+\w+','',t)
    t=re.sub(r'\\(endnode|flushimage|cap|ra|nw|center|wr|lj|ApAssist)\b','',t); t=re.sub(r'\\[{}]|\\ts','',t); t=re.sub(r'\\:.*','',t); t=re.sub(r'\n\s*\n+','\n\n',t); t=re.sub(r'  +',' ',t)
    print(f'===== {f}'); print(t)
