# layflag.py IN OUT LAYER=FLAG ... - our own test file with another flag byte in some layer records
import sys,os,importlib.util
sp=importlib.util.spec_from_file_location('rd',os.path.join(os.path.dirname(os.path.abspath(__file__)),'rd.py')); rd=importlib.util.module_from_spec(sp); sp.loader.exec_module(rd)
d=bytearray(open(sys.argv[1],'rb').read()); w=dict(tuple(map(int,a.split('='))) for a in sys.argv[3:])
for p,k,fl,la,*_ in list(rd.recs(bytes(d))):
    if k==6 and la in w: d[p+1]=w[la]; print(p,'layer',la,'flag',w[la])
open(sys.argv[2],'wb').write(d)
