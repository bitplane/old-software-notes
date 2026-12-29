#!/usr/bin/env python3
"""drawtext.py FILE - print the text of a RISC OS Draw file (type aff), line by line, top to bottom, with its x."""
import struct,sys
d=open(sys.argv[1],'rb').read(); out=[]
def walk(p,end):
    while p+8<=end:
        t,n=struct.unpack_from('<II',d,p)
        if n<8: break
        if t==6: walk(p+36,p+n)                      # group
        elif t==1:                                   # text
            x,y=struct.unpack_from('<ii',d,p+44)
            out.append((y,x,d[p+52:p+n].split(b'\0')[0].decode('latin-1')))
        elif t==9:                                   # text area
            out.append((0,0,d[p+24:p+n].decode('latin-1','replace')))
        elif t==12:                                  # transformed text
            x,y=struct.unpack_from('<ii',d,p+24+24+4+16) ; out.append((y,x,d[p+80:p+n].split(b'\0')[0].decode('latin-1')))
        p+=n
walk(40,len(d))
rows={}
for y,x,s in sorted(out,key=lambda o:(-o[0],o[1])): 
    k=round(y/1500); rows.setdefault(k,[]).append((x,s))
for k in sorted(rows,reverse=True): print(' | '.join(s for x,s in sorted(rows[k])))
