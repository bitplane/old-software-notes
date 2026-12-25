"""pad.py - lengthens the gaps between spoken keys in the chosen takes. For each gap a window: the quietest 30 ms in it is made at least so long. Writes takes/LINE-p.wav and where each gap ended up"""
import wave,json
import numpy as np
G=.34
W={'c4-12':[(5.05,5.45),(5.9,6.1),(6.5,6.7),(7.0,7.2)],'d2-10':[(1.95,2.15),(2.76,2.86),(3.17,3.23),(3.6,3.8)],'e1-7':[(2.6,3.0),(3.36,3.46),(3.8,4.05)],'f1-10':[(4.2,4.32),(4.9,5.15),(5.55,5.75)],'g1-13':[(8.16,8.24),(8.5,8.6)],'j1-12':[(.45,.68),(1.1,1.5),(2.92,3.03),(3.3,3.6),(3.9,4.1)]}
out={}
for t,ws in W.items():
    w=wave.open(f'takes/{t}.wav'); r=w.getframerate(); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float); h=int(.015*r); e=np.sqrt(np.convolve(a*a,np.ones(2*h)/(2*h),'same')); parts=[]; k0=0; add=0; ends=[]
    for x,y in ws:
        i,j=int(x*r),int(y*r); m=i+int(e[i:j].argmin()); th=max(260,e[m]*1.3); p=q=m
        while e[p-1]<th: p-=1
        while e[q+1]<th: q+=1
        have=(q-p)/r; need=max(0,G-have); n=int(need*r); f=int(.008*r); g=a[k0:m].copy(); g[-f:]*=np.linspace(1,0,f) if n else 1; parts.append(g); 
        if n: parts.append(np.zeros(n)); a[m:m+f]*=np.linspace(0,1,f)
        k0=m; add+=n; ends.append(round((q+add)/r,2)); print(t,(x,y),'quietest %.0f at %.2f, gap %.2f, next key at %.2f'%(e[m],m/r,have,(q+add)/r))
    parts.append(a[k0:]); b=np.concatenate(parts); l=t.split('-')[0]
    with wave.open(f'takes/{l}-p.wav','w') as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(r); o.writeframes(b.clip(-32767,32767).astype(np.int16).tobytes())
    out[l]=ends
json.dump(out,open('work/keys.json','w'))
