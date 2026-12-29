import struct,sys
t=open(sys.argv[1],'rb').read()
if len(t)&1: t+=b'\0'
open(sys.argv[2],'wb').write(struct.pack('>HIIIIIIH',0x601a,len(t),0,0,0,0,0,0)+t+b'\0\0\0\0')
