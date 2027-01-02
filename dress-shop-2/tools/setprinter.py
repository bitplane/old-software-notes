# setprinter.py LSSYSTEM.DBF PRTLIST.DBF "BRAND" "MODEL" : puts a printer from the list into Printer 1,
# the same fields that SETUP writes. Use only while MEASDRAF is not running.
import sys,struct
sys.path.append(__import__('os').path.dirname(__file__)); from rd import rd
sysf,lst,name,model=sys.argv[1:5]
x=[r for r in rd(lst)[1] if r['NAME']==name and r['MODEL']==model][0]
b=bytearray(open(sysf,'rb').read()); h,r=struct.unpack('<HH',b[8:12]); o=32; off=1; pos={}
while b[o]!=13:
    n=b[o:o+11].split(b'\0')[0].decode(); pos[n]=(off,b[o+16],chr(b[o+11]),b[o+17]); off+=b[o+16]; o+=32
def put(f,v):
    p,l,t,d=pos[f]
    if t=='N': v=('%*.*f'%(l,d,float(v or 0)))
    b[h+p:h+p+l]=v[:l].rjust(l).encode() if t=='N' else v[:l].ljust(l).encode()
for f,k in [('NAME','NAME'),('MODEL','MODEL'),('CLASS','CLASS'),('SIMLR','SIMILAR'),('PTYPE','TYPE'),('GWIDN','G_NARROW'),('GWIDW','G_WIDE'),('TWIDN','T_NARROW'),('TWIDW','T_WIDE'),('LEN','LEN')]:
    put('F_P1_'+f,x[k])
open(sysf,'wb').write(b)
print('printer 1 =',name,'/',model,x['CLASS'],x['G_NARROW'],x['LEN'])
