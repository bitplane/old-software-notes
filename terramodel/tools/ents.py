import sys,collections
for f in sys.argv[1:]:
    L=open(f,'rb').read().decode('latin1').replace('\r','').split('\n')
    p=list(zip((x.strip() for x in L[0::2]),L[1::2]))
    sec=None; c=collections.Counter(); ver=''
    for i,(k,v) in enumerate(p):
        if v=='$ACADVER': ver=p[i+1][1]
        if k=='0' and v=='SECTION': sec=p[i+1][1]
        elif k=='0' and sec=='ENTITIES' and v!='ENDSEC': c[v]+=1
    print(f.split('/')[-1],ver,dict(c))
