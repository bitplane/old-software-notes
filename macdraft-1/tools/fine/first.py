from mac import *
R=open(W+'/unpack/._MacDraft','rb').read()
import glob
b=open(glob.glob(W+'/bin/*.bin')[0],'rb').read(); n=int.from_bytes(b[83:87],'big'); r=int.from_bytes(b[87:91],'big')
o=128+(n+127)//128*128
for d in '.rsrc','.finf': os.makedirs(f'{W}/xfer/{d}',exist_ok=True)
open(W+'/xfer/MacDraft','wb').write(b[128:128+n]); open(W+'/xfer/.rsrc/MacDraft','wb').write(b[o:o+r]); open(W+'/xfer/.finf/MacDraft','wb').write(b[65:73]+bytes(24))
click(20,33,1); click(10,37,1); click(145,468,.6)
click(600,118,.4); cmd('o',2.5); shot('a'); typ('MacDraft'); cmd('o',8); shot('b')
