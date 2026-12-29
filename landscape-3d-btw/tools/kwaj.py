import ctypes as C, sys
L=C.CDLL('libmspack.so.0'); L.mspack_create_kwaj_decompressor.restype=C.c_void_p
p=L.mspack_create_kwaj_decompressor(None)
tab=C.cast(p,C.POINTER(C.c_void_p*5)).contents
dec=C.CFUNCTYPE(C.c_int,C.c_void_p,C.c_char_p,C.c_char_p)(tab[3])
print(sys.argv[2], dec(p,sys.argv[1].encode(),sys.argv[2].encode()))
