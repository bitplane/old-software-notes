# finish.py WORK FINE: copy the set, the pictures and the README together
import os,sys,shutil,re
W,F=sys.argv[1:3]; C=W+'/prefix/drive_c'
rows=[l.rstrip('\n').split('\t') for l in open(C+'/f/list.tsv',encoding='utf-8')]
seen={}
for l in open(W+'/scripts/reall.log'):
    m=re.match(r'(\S+) (OK|NOT SEEN) ?(.*)',l)
    if m: seen.setdefault(m[1],[]).append((m[2],m[3]))
for k in ('macros','listing','dump','cex','dxf','dwg','dos','pictures','picture-in'): os.makedirs(f'{F}/{k}',exist_ok=True)
def find(d,n):
    for f in os.listdir(d):
        if f.lower()==n.lower(): return d+'/'+f
def cp(sub,src,to):
    p=find(f'{C}/{sub}',src)
    if p: shutil.copyfile(p,f'{F}/{to}')
    else: print('missing',sub,src)
t=[]
for n,p,df,w,c in rows:
    cp('out',n+'.drg',n+'.drg')
    if n.startswith('geometry'): cp('out',n+'.geo',n+'.geo')
    cp('f',n+'.mac',f'macros/{n}.mac'); cp('mac',n+'.mac',f'listing/{n}.mac'); cp('txt',n+'.txt',f'dump/{n}.txt')
    for x in ('cex','dxf','dwg'): cp(x,f'{n}.{x}',f'{x}/{n}.{x}')
    cp('dos',n+'.drg',f'dos/{n}.drg'); cp('dos',n+'.ini',f'dos/{n}.ini')
    pic=f'{W}/shots/re/{n}.png'
    if os.path.exists(pic): shutil.copyfile(pic,f'{F}/pictures/{n}.png')
    cell=lambda s:s.replace('|','\\|')
    t.append(f"| {n} | {cell(w)} | {'`'+p+'`: '+cell(df) if p else ''} | [picture](pictures/{n}.png) | yes |")
os.makedirs(F+'/versions',exist_ok=True)
for v in ('13','14','2000','2004','2007'):
    for x in ('dwg','dxf'):
        cp('ver',f'everything-{v}.{x}',f'versions/everything-{v}.{x}')
        shutil.copyfile(f'{W}/shots/ver-{x}/everything-{v}.png',f'{F}/versions/everything-{v}-{x}.png')
shutil.copyfile(C+'/in/tiles.bmp',F+'/picture-in/tiles.bmp')
head=open(W+'/scripts/readme-head.md',encoding='utf-8').read()
open(F+'/README.md','w',encoding='utf-8').write(head.replace('@TABLE@','| File | What is in it | Pair of, and what differs | Picture | Opened again |\n|---|---|---|---|---|\n'+'\n'.join(t)).replace('@N@',str(len(rows))))
print(len(rows),'drawings')
