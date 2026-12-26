"""hx.py FILE - header words of an .IDS or .CLB"""
import sys,struct
for f in sys.argv[1:]:
    d=open(f,'rb').read(); print(f.split('/')[-1],len(d)); print(' ',[hex(x) for x in struct.unpack('<18I',d[:72])]); print(' ',[hex(x) for x in struct.unpack('<30I',d[72:192])])
