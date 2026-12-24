# flip.py IN OUT PLACE MASK - our own test file with some bits of the flag word behind one trimming curve changed
import sys,struct,os,importlib.util
sp=importlib.util.spec_from_file_location('rd',os.path.join(os.path.dirname(os.path.abspath(__file__)),'rd.py')); rd=importlib.util.module_from_spec(sp); sp.loader.exec_module(rd)
d=bytearray(open(sys.argv[1],'rb').read())
for a in sys.argv[3].split(','):
    for p,k,fl,la,co,b,t in rd.recs(bytes(d)):
        if p==int(a): q=p+len(b)+26; v=struct.unpack_from('<H',d,q)[0]^int(sys.argv[4],0); struct.pack_into('<H',d,q,v); print(p,hex(v))
open(sys.argv[2],'wb').write(d)
