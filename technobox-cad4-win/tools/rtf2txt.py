import re,sys
s=open(sys.argv[1],encoding='cp1252',errors='replace').read()
out=[];skip=0;depth=0;stack=[]
tok=re.compile(r"\\([a-z]+)(-?\d+)? ?|\\'([0-9a-f]{2})|\\(.)|([{}])|([^\\{}]+)",re.S)
foot=False
for m in tok.finditer(s):
    w,n,h,sym,br,txt=m.groups()
    if br=='{': stack.append(skip)
    elif br=='}': skip=stack.pop() if stack else 0
    elif w in('fonttbl','colortbl','stylesheet','info'): skip=1
    elif skip: continue
    elif w=='par' or w=='line' or w=='row': out.append('\n')
    elif w=='page': out.append('\n=====\n')
    elif w in('tab','cell'): out.append(' | ')
    elif w=='v': out.append('[>' if n!='0' else ']')
    elif w=='footnote': out.append('^')
    elif h: out.append(bytes([int(h,16)]).decode('cp1252'))
    elif sym: out.append(sym if sym in '{}\\' else '')
    elif txt: out.append(txt.replace('\r','').replace('\n',''))
t=''.join(out)
t=re.sub(r'\n{3,}','\n\n',t)
sys.stdout.write(t)
