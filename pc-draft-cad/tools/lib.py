# lib.py FILE - lists a PC-Draft-CAD library (.LIB). Run it with python3 -I from any folder
import os,struct,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from dwg import objects
b=open(sys.argv[1],'rb').read(); n=struct.unpack_from('<H',b)[0]; print(n,'objects'); p=objects(b,2,n,print); print('end',p,'of',len(b))
