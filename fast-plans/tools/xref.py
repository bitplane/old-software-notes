import struct,sys,re,bisect
d=open(sys.argv[1],'rb').read()
pe=struct.unpack_from('<I',d,0x3c)[0]; n=struct.unpack_from('<H',d,pe+6)[0]; opt=struct.unpack_from('<H',d,pe+20)[0]
base=struct.unpack_from('<I',d,pe+24+28)[0]
S=[struct.unpack_from('<8sIIII',d,pe+24+opt+40*i) for i in range(n)]
def va(o):
    for nm,vs,v,rs,rp in S:
        if rp<=o<rp+rs: return base+v+o-rp
text=S[0]; t0=base+text[2]; t1=t0+text[1]
# Borland OWL response table: command id, dispatcher address 0x5424c0, handler
h={}
for o in range(S[1][4],S[1][4]+S[1][3]-12,4):
    i,disp,fn=struct.unpack_from('<3I',d,o)
    if disp==0x5424c0 and t0<=fn<t1: h.setdefault(fn,[]).append(i)
starts=sorted(h)
for m in re.finditer(rb'(This is an evaluation|This function is not available on the demo|this DEMO restricts|This demo allow|Not available [a-z ]+|Centre is not available|Select VIEW then|Only for use in|You need to install|Pick FILE/NEW)[^\0]*',d):
    a=va(m.start())
    if a is None: continue
    for r in re.finditer(re.escape(struct.pack('<I',a)),d):
        x=va(r.start())
        if x and t0<=x<t1:
            k=bisect.bisect_right(starts,x)-1
            print(hex(x), m[0].decode('latin1')[:60], '| handler', hex(starts[k]), h[starts[k]], '+',x-starts[k])
