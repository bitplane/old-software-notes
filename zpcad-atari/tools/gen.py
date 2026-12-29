# gen.py SPEC OUT : SPEC is a python file that appends to S using c(cmd), sel((x,y)...), b(x,y), shot(n)  (world coords for sel)
import sys,shlex
S=[]
def c(*cmds):
    for k in cmds: S.extend(['t:'+k,'k:Return','w:.8'])
def px(X,Y): return f'{round(287.5+X/2.727)},{round(200-Y/2.727)}'
def sel(*p):
    for X,Y in p: S.extend([px(X,Y),'w:.6'])
def b(x,y,w=1.5): S.extend([f'{x},{y}',f'w:{w}'])
def rb(x,y,w=1.5): S.extend([f'r{x},{y}',f'w:{w}'])
def k(*keys): S.extend(['k:'+i for i in keys]+['w:.5'])
def shot(n): S.append('s:'+n)
def new(): c('ALLDELETE()','NORTHSEA()'); k('Return')
def save(n):
    b(616,136,2); b(150,112,1); b(468,216,3); k("Escape"); S.extend(["t:"+n,"k:Return","w:2","k:Return","w:2","k:Return","w:2"])
exec(open(sys.argv[1]).read())
open(sys.argv[2],'w').write('cd $HOME/work/zpcad-atari; bash scripts/g2.sh '+' '.join(shlex.quote(a) for a in S)+" 2>&1 | grep -v '^at' | tail -5\n")
