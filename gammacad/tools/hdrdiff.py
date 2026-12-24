# hdrdiff.py A B - compare the headers of two GammaCAD drawings, as bytes, doubles and words
import sys,struct,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from gc1dump import load
a,b=[load(p)[0] for p in sys.argv[1:3]]; n=32+struct.unpack_from('<H',a,30)[0]
i=0
while i<n:
    if a[i:i+1]!=b[i:i+1]:
        j=i
        while j<n and a[j:j+4]!=b[j:j+4]: j+=1
        print(hex(i),j-i,a[i:j].hex(' '),'->',b[i:j].hex(' '),'| doubles near:',[(hex(k),struct.unpack_from('<d',b,k)[0]) for k in range(i-7,i+1) if 1e-6<abs(struct.unpack_from('<d',b,k)[0])<1e6])
        i=j
    i+=1
