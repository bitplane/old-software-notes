# font.py FILE - lists the letters of a PC-Draft-CAD font (.FON). Run it with python3 -I
import struct,sys
def font(b):
    n=struct.unpack_from('<H',b)[0]; p=6; G=[]
    for i in range(n):
        h=b[p:p+2]; p+=2; q=[]
        while True:
            x,y=struct.unpack_from('<bb',b,p); p+=2
            if (x,y)==(0,0): break
            q.append(None if (x,y)==(0,64) else (x,y))
        G.append((chr(32+i),h,q))
    return G,p
if __name__=='__main__':
    b=open(sys.argv[1],'rb').read(); G,p=font(b); print(len(G),'letters, end',p,'of',len(b))
    for c,h,q in G: print(c,h.hex(),h[0],q)
