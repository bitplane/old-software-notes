import sys,re,glob
for f in sorted(glob.glob('st/zpcad/zpcad.zbs/*.zbs')):
    t=open(f,'rb').read().decode('cp437').replace('\r','')
    open('doc/'+f.split('/')[-1]+'.txt','w').write(re.sub(r'[\x00-\x08\x0b-\x1f]','\n',t).replace('₧','ß'))
    names=re.findall(r'\\\\{20,} *\n\\ +\\\n\\ +([A-Z][A-Z0-9_]+) *\\',t)
    print(f.split('/')[-1],len(names),' '.join(names))
