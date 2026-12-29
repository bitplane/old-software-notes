import glob,os,sys
t=sys.argv[1]
ev=[l.rstrip('\n').split('\t',1) for l in open(t+'/events.log') if '\t' in l]
fr=sorted(int(os.path.basename(p)[:6]) for p in glob.glob(t+'/f/*.png'))
prev=''
for i,(f,s) in enumerate(ev):
    f=int(f)
    if s=='K ret':
        j=i+1
        while j<len(ev) and ev[j][1].startswith('W'): j+=1
        n=int(ev[j][0]) if j<len(ev) else f+500
        g=[]
        for x in [round((x-f)/50,2) for x in fr if f<x<n]:
            if not g or x-g[-1][1]>.25: g.append([x,x])
            else: g[-1][1]=x
        print(f,prev,'->',ev[j][1] if j<len(ev) else '',g,'win',round((n-f)/50,1))
    if not s.startswith('W'): prev=s
