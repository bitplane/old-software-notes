from he import *
import shutil
v=He(); v.start()
f=(W+'/disks/a.d64').encode(); v.cmd(0xdd,struct.pack('<BHB',1,0,len(f))+f)
v.tick(1700); v.shot('b1'); v.dump('b1')
def buf(ch,n=60): v.put(0x277,ord(ch)); v.put(0xc6,1); v.tick(n)
buf('J'); buf('J'); buf('J',30)
v.tick(1800); v.shot('q3'); v.dump('ready')
