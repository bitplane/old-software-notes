from vice import *
v=Vice(); v.start(); v.undump('farbe'); v.start(); v.tick(2)
def buf(ch,n=60): v.put(0x277,ord(ch)); v.put(0xc6,1); v.tick(n); 
v.shot('q0')
buf('J'); v.shot('q1'); buf('J'); buf('J',30); v.shot('q2')
v.cmd(0x15,struct.pack('<IB',1,0)) if 0 else None
# free run while the tablet loads
for i in range(12):
    v.tick(175)
v.shot('q3'); print(v.get(0x21,16).hex(),v.xy()); v.dump('ready')
