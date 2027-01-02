#!/usr/bin/env python3
"""readv.py PICTURE.png - reads the nine values from a 640x400 picture (needs glyphs.json beside it).
readv.py --learn PICTURE.png v1,v2,... adds the digit shapes from a picture with known values ('' = not shown)."""
import json,os,subprocess,sys
G=os.path.join(os.path.dirname(os.path.abspath(__file__)),'glyphs.json')
NAMES=['GX','GY','GZ','MX','MY','MZ','A1','A2','A3']
def cells(png):
    d=subprocess.run(['convert',png,'-crop','48x280+150+30','+repage','-colorspace','gray','-depth','8','gray:-'],capture_output=True,check=True).stdout
    out=[]
    for i in range(9):
        out.append([''.join('1' if d[(30*i+2+y)*48+8*k+x]<128 else '0' for y in range(0,16,2) for x in range(8)) for k in range(6)])
    return out
def load(): return json.load(open(G)) if os.path.exists(G) else {}
def read(png):
    g=load(); r={}
    for n,row in zip(NAMES,cells(png)):
        # right aligned: take the known shapes from the right; the pointer sometimes leaves rubbish further left
        s=''
        for c in reversed(row):
            ch=g.get(c)
            if '1' not in c or ch is None: break
            s=ch+s
            if ch=='-': break
        if s: r[n]=int(s) if s!='-' else None
        elif all('1' in c and g.get(c) is None for c in row): r[n]=0     # never changed: only the desktop pattern there
        else: r[n]=None                                                   # something in the way (the pointer?)
    return r
if __name__=='__main__':
    if sys.argv[1]=='--learn':
        g=load()
        for v,row in zip(sys.argv[3].split(','),cells(sys.argv[2])):
            if v:
                for ch,c in zip(v.rjust(6),row):
                    if ch!=' ': g[c]=ch
        json.dump(g,open(G,'w'))
        print(len(g),sorted(g.values()))
    else: print(read(sys.argv[1]))
