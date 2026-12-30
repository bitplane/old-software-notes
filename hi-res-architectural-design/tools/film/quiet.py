import wave
for take in ('t1','t2'):
    ev=[l.rstrip('\n').split('\t') for l in open(take+'/events.log')]
    c=[(p[2],float(p[0])) for p in ev if p[1]=='cue']+[('END',float(ev[-1][0]))]
    sk=[]; on=None
    for p in ev:
        if p[1]=='skip':
            if p[2]=='1': on=float(p[0])
            elif on is not None: sk.append((on,float(p[0]))); on=None
    for (i,a),(j,b) in zip(c,c[1:]):
        s=sum(max(0,min(y,b)-max(x,a)) for x,y in sk)
        w=wave.open('voice/%s.wav'%i); v=w.getnframes()/w.getframerate()
        print(i,round(b-a-s,1),'q',round(b-a-s-v,1),end='; ')
    if take=='t2': print([round(float(p[0]),1) for p in ev if p[1]=='key'], sk)
