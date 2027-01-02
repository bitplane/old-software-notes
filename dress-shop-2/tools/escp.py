# escp.py IN.prn OUT.pbm : renders ESC/P 8-pin graphics (ESC K/L/Y/Z/*, ESC J/3/A line feeds), pages on form feed stacked.
import sys
d=open(sys.argv[1],'rb').read(); i=0; x=y=0; sp=36; dots=set(); used={}
while i<len(d):
    c=d[i]
    if c==27:
        e=chr(d[i+1]); i+=2
        if e in 'KLYZ*':
            if e=='*': m=d[i]; i+=1
            else: m={'K':0,'L':1,'Y':2,'Z':3}[e]
            n=d[i]+256*d[i+1]; i+=2
            dpi={0:60,1:120,2:120,3:240,4:80,5:72,6:90}[m]; used[m]=used.get(m,0)+1
            for k,b in enumerate(d[i:i+n]):
                for bit in range(8):
                    if b&(128>>bit): dots.add((int(x+k*240/dpi)//2, y+bit*3))
            x+=n*240/dpi; i+=n
        elif e=='J': y+=d[i]; i+=1
        elif e=='3': sp=d[i]; i+=1
        elif e=='A': sp=d[i]*3; i+=1
        elif e in 'UlQxkPpWRSt!-': i+=1
        elif e in '0': sp=27
        elif e=='2': sp=36
        elif e=='1': sp=21
        continue
    if c==10: y+=sp
    elif c==13: x=0
    elif c==12: y+=120
    i+=1
W=max(p[0] for p in dots)+1; H=max(p[1] for p in dots)+1
rows=[bytearray((W+7)//8) for _ in range(H)]
for a,b in dots: rows[b][a//8]|=128>>(a%8)
open(sys.argv[2],'wb').write(b'P4\n%d %d\n'%(W,H)+b''.join(rows)); print(W,H,used)
