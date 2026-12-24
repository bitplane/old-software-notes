# samp.py - on EMU_HOST: prints chosen details and parts of the maker's samples, to compare
import sys,glob,os; sys.path.insert(0,__import__('os').path.expanduser('~/tmp/pv-elite-learn')); from pvi import *
for p in sorted(glob.glob('SAMPLES/*.PVI')):
    d,R=load(p); np,nd,a=[struct.unpack_from('<I',d,o)[0] for o in (14,18,30)]; first=22 if a==26 else 12
    print('##',os.path.basename(p),'parts',np,'details',nd,'b30',a, 'b22',struct.unpack_from('<I',d,22)[0], 'recs',len(R), 'units',d[0x358:0x368])
    for i in range(first,first+2*np,2):
        a,b=[clean(t) for t in texts(R[i])],[clean(t) for t in texts(R[i+1])]
        print('  P',a[:9],a[12:14],'|',[f'{j+1}={x}' for j,x in enumerate(b) if x][:15])
    for i in range(first+2*np,min(len(R),first+2*np+nd)):
        a=[clean(t) for t in texts(R[i])]
        if a[1] in sys.argv[1]: print('  D',[x for x in a[:14]])
