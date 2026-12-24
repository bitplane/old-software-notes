# dump.py FILE.. : lists the 11-byte records after the header
import sys,struct
for f in sys.argv[1:]:
    b=open(f,'rb').read(); i=b.find(b'\x09EndOfHead')+10; print(f'== {f} version {b[7]} header {i} records {(len(b)-i)/11}')
    for k in range(i,len(b),11):
        r=b[k:k+11]
        if len(r)<11: print('  rest',r.hex(' ')); break
        x,y=struct.unpack('<ii',r[3:]); d=struct.unpack('<d',r[3:])[0]
        print('  %02x %02x %02x | %s | %9.3f %9.3f mm | %.6g'%(r[0],r[1],r[2],r[3:].hex(' '),x*.00254,y*.00254,d),''.join(chr(c) if 32<=c<127 else '.' for c in r[3:]))
