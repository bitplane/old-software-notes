import sys, zlib, os, zipfile
dl, out = sys.argv[1], sys.argv[2]
os.makedirs(out+'/ti99_4a', exist_ok=True); os.makedirs(out+'/ti99_cart', exist_ok=True)
def put(path, b): open(path,'wb').write(b); print(path, len(b), '%08x' % zlib.crc32(b))
rom = open(dl+'/994AROM.BIN','rb').read()
put(out+'/ti99_4a/994a_rom_hb.u610', rom[0::2]); put(out+'/ti99_4a/994a_rom_lb.u611', rom[1::2])
g = open(dl+'/994AGROM.BIN','rb').read()
for i in range(3): put(out+'/ti99_4a/994a_grom%d.u50%d' % (i,i), g[i*8192:i*8192+6144])
z = zipfile.ZipFile(dl+'/cm/Editor-Assembler (1981)(Texas Instruments)(Part 1 of 2)[PHM 3055].zip')
b = z.read(z.namelist()[0]); put(dl+'/phm3055g3.bin', b[:6144])
with zipfile.ZipFile(out+'/ti99_cart/editass.zip','w') as o: o.writestr('phm3055g3.bin', b[:6144])
