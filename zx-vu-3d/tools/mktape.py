import sys
# mktape.py OUT PROGRAM.tzx DATA.tzx... : one tape holding the program and data files
out=open(sys.argv[2],'rb').read()
for f in sys.argv[3:]: out+=open(f,'rb').read()[10:]
open(sys.argv[1],'wb').write(out)
