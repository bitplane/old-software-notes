import re,sys,subprocess
import os
W=os.environ['W']
pages={};p=None
for l in open(W+'/C/LANDSCAP/LANDSCAP.MNU','rb').read().decode('cp437').split('\r\n'):
    if l.startswith('* '): p=l[2:].strip();pages[p]=[];continue
    if p: pages[p].append(l)
y=lambda i:7+16*(i+1)
items=lambda page:[(re.search(r',CP,([A-Z0-9]+)',l).group(1),y(i),'Pick Wall' in l or 'Pick Floor' in l) for i,l in enumerate(pages[page]) if re.search(r',CP,([A-Z0-9]+)',l) and 'CP,MARKER' not in l]
cat=dict([('SWING DOOR',39),('SLIDING',55),('GARAGE',71),('WINDOWS',103),('DECIDUOUS',135),('EVERGREEN',151),('SHRUBS',167),('IRRIGATE',199),('YARD',215),('GAMES',231),('SHEDS',247),('MISC',263)])
def back(page): return [y(i) for i,l in enumerate(pages[page]) if 'SYMBOLS,**' in l][0]
def draw(name,cats,positions,zoom,walls):
    a=['menu:%d'%327]  # main -> SYMBOLS
    a+=['k:72']*zoom
    a+=['s:2','k:Escape','s:1']
    # wall lines (free points draw lines)
    for wy in walls: a+=['pt:25,%d'%wy,'pt:520,%d'%wy,'k:Escape']
    n=0;log=[]
    for c in cats:
        a+=['menu:%d'%cat[c]]
        for cmp,row,wall in items(c):
            x,yy=positions[n];n+=1
            a+=['menu:%d'%row]
            if wall: a+=['pt:%d,%d'%(x,yy)]
            a+=['pt:%d,%d'%(x,yy),'s:1']
            log.append((cmp,c,x,yy))
        a+=['menu:%d'%back(c)]
    a+=['menu:327','shot:%s_a'%name,'menu:119','menu:39','s:1','kc:%s'%name.lower(),'k:Return','s:3','menu:135','s:2','kc:%s'%name.lower(),'k:Return','s:3','menu:343','k:73','s:3','shot:%s'%name]
    a+=['menu:119','menu:263','kc:y','k:Return','s:1','menu:343']
    return a,log
def grid(cols,rows,x0,y0,dx,dy): return [(x0+dx*c,y0+dy*r) for r in range(rows) for c in range(cols)]
job=sys.argv[1]
if job=='sym01': a,log=draw('SYM01',['SWING DOOR','SLIDING','GARAGE','WINDOWS'],[(x,wy) for wy in (60,120,180,240,300,360,415) for x in (100,195,290,385,480)],1,[60,120,180,240,300,360,415])
if job=='sym02': a,log=draw('SYM02',['DECIDUOUS','EVERGREEN'],grid(6,4,50,60,85,100),0,[])
if job=='sym03': a,log=draw('SYM03',['SHRUBS'],grid(4,3,90,90,115,120),0,[])
if job=='sym04': a,log=draw('SYM04',['IRRIGATE'],grid(5,2,80,120,100,180),1,[])
if job=='sym05': a,log=draw('SYM05',['MISC'],grid(5,3,70,80,95,130),1,[])
if job=='sym06': a,log=draw('SYM06',['YARD'],grid(4,3,90,90,125,130),1,[])
if job=='sym07': a,log=draw('SYM07',['GAMES'],grid(4,3,70,90,120,130),2,[])
if job=='sym08': a,log=draw('SYM08',['SHEDS'],grid(3,3,120,120,150,130),1,[])
open(W+'/%s.log.txt'%job,'w').write('\n'.join('%s %s at %d,%d'%l for l in log)+'\n')
r=subprocess.run([W+'/run.sh','x']+a,env=dict(os.environ,T='560'))
print(len(log),r.returncode)
