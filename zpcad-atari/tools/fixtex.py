import sys,re
for n in ['zp','cr','menu','index']:
    t=open(f'doc/raw-{n}.txt',encoding='utf-8').read()
    t=re.sub(r'\[U\+([0-9A-F]{4})\]',lambda m:chr(int(m.group(1),16)),t)
    um=dict(zip('aouAOUeiı','äöüÄÖÜëïï'))
    t=re.sub('¨\\s?([aouAOUeiı])',lambda m:um[m.group(1)],t)
    open(f'doc/manual-{n}.txt','w',encoding='utf-8').write(t)
