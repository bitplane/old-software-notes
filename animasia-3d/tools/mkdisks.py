# two bootable-stub 5.25in ProDOS data disks; the first also holds TRI.DXF (our own, two triangles as 3DFACE)
import subprocess, struct, sys, os
W = sys.argv[1]
def face(p): 
    s = '0\n3DFACE\n8\n0\n'
    for i, (x, y, z) in enumerate(p): s += f'{10+i}\n{x}\n{20+i}\n{y}\n{30+i}\n{z}\n'
    return s
dxf = '0\nSECTION\n2\nENTITIES\n' + face([(0,0,0),(20,0,0),(10,20,0),(10,20,0)]) + face([(30,0,0),(50,0,0),(40,30,0),(40,30,0)]) + '0\nENDSEC\n0\nEOF\n'
dxf = dxf.replace('\n', '\r').encode()
for n, extra in (('a', True), ('b', False)):
    p = f'{W}/run/test{n}.po'
    subprocess.run([sys.executable, '-I', f'{W}/scripts/blankpro.py', p, '280', 'DATA'], check=True, stdout=subprocess.DEVNULL)
    d = bytearray(open(p, 'rb').read())
    d[0:7] = bytes.fromhex('01ADE8C04C00C5')
    if extra:
        assert len(dxf) <= 512
        bm = struct.unpack_from('<H', d, 2*512+4+0x23)[0]
        for b in range(7, 280):
            if d[bm*512 + b//8] & (0x80 >> b % 8): break
        d[bm*512 + b//8] &= ~(0x80 >> b % 8) & 255
        d[b*512:b*512+len(dxf)] = dxf
        e = 2*512 + 4 + 39          # second entry of the volume directory
        ent = bytearray(39); name = b'TRI.DXF'
        ent[0] = 0x10 | len(name); ent[1:1+len(name)] = name; ent[16] = 0x04
        struct.pack_into('<HH', ent, 17, b, 1); ent[21:24] = len(dxf).to_bytes(3, 'little'); ent[30] = 0xE3
        struct.pack_into('<H', ent, 37, 2)
        d[e:e+39] = ent
        struct.pack_into('<H', d, 2*512+4+0x21, 1)
    open(p, 'wb').write(d)
print('dxf bytes', len(dxf))
