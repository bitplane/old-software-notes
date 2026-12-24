# n3dlist.py FILE... - lists what is in NorthCAD-3D .N3D drawings
import sys,struct,collections
def load(p):
    b=open(p,'rb').read(); o=0
    def u(f):
        nonlocal o
        v=struct.unpack_from('<'+f,b,o); o+=struct.calcsize('<'+f); return v
    def st():
        n,=u('h'); return bytes(u('%ds'%n)[0])
    d={'ver':st(),'win':u('4f'),'h1':u('3h'),'f':u('f')[0],'h2':u('2h'),'pal':u('15h'),'cur':u('3h'),'last':u('3h'),'h3':u('9h'),'f2':u('f')[0],'h4':u('8h')}
    n,=u('h'); d['lines']=[u('7h') for _ in range(n)]
    n,=u('h'); d['points']=[u('3h') for _ in range(n)]
    n,=u('h'); d['nsurf']=n; d['rest']=o; d['b']=b; return d
if __name__=='__main__':
    for p in sys.argv[1:]:
        d=load(p); print('==',p,len(d['b'])); [print(' ',k,d[k]) for k in d if k not in('b','lines','points','rest')]
        print('  lines',len(d['lines']),d['lines'][:6],'...',d['lines'][-2:],'points',len(d['points']),d['points'][:4]); r=d['b'][d['rest']:]; print('  rest',len(r),r[:80].hex(' ',2),r[-24:])
        for c in range(2,7): print('   col',c,collections.Counter(l[c] for l in d['lines']).most_common(12))
