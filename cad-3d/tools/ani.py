"""ani.py FILE - writes out an animation from CAD-3D 1.0"""
import sys,struct
d=open(sys.argv[1],'rb').read(); print(len(d),'bytes; first two words',struct.unpack('>2H',d[:4]),'palette',d[4:36].hex(' ',2)); o=36; fr=0; n=0; v='-v' in sys.argv; run=[]
while o<len(d):
    c=d[o]
    if c==3 and o+22<=len(d):
        s=d[o+1]; w=struct.unpack('>10h',d[o+2:o+22]); run.append((s>>4,s&15,w)); o+=22
    else:
        print(f'  at {o}: byte {c:02x} after {len(run)} triangles'); 
        if v: [print('   ',*r) for r in run]
        run=[]; o+=1
print(f'  end after {len(run)} triangles')
if v: [print('   ',*r) for r in run]
