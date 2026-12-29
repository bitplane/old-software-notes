import struct,sys
def pts(f):
    d=open(f,'rb').read(); i=d.find(b'Coordinate3'); j=d.find(b'point',i)+8
    n=struct.unpack('>i',d[j:j+4])[0]; j+=4
    return [tuple(round(v,3) for v in struct.unpack('>3f',d[j+12*k:j+12*k+12])) for k in range(n)]
for f in sys.argv[1:]:
    p=pts(f); print(f[-30:], len(p), "mean %.3f %.3f %.3f"%tuple(sum(c)/len(p) for c in zip(*p)), "set", hash(tuple(sorted(p)))%100000)
