import struct,sys
def w(d,o,e,dp,out):
    while o+8<=e:
        c=d[o:o+4];n=struct.unpack('>I',d[o+4:o+8])[0]
        if c in (b'FORM',): out.append('  '*dp+f'FORM {n} {d[o+8:o+12].decode("latin1")}'); w(d,o+12,o+8+n,dp+1,out)
        elif c in (b'OBJ ',b'DESC'): out.append('  '*dp+f'{c.decode()} {n}'); w(d,o+8,o+8+n,dp+1,out)
        else: out.append('  '*dp+f'{c.decode("latin1")} {n}'+(f' {d[o+8:o+8+n].hex()}' if 0<n<=12 else ''))
        o+=8+n+(n&1)
for f in sys.argv[1:]:
    d=open(f,'rb').read();out=[];w(d,0,len(d),0,out)
    print('==',f.split('/')[-1],len(d),'|',', '.join(x.strip() for x in out))
