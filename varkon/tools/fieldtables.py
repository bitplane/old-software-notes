"write the tables of field offsets for format.md from the record layouts in varkon.py"
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import varkon as v
def tab(r, skip=()):
    out=['| offset | field | type |','|---|---|---|']
    for n,o,k,c in r.f:
        if n in skip: continue
        ty={'h':'s2','i':'i4','I':'u4','d':'f8','b':'i1','B':'u1','s':'chars'}[c]; out.append(f'| {o} | `{n}` | {ty}{" × %d"%k if k>1 or c=="s" else ""} |')
    for n,o,x in getattr(r,'sub',[]): out.append(f'| {o} | `{n}` | {x.name}, {x.size} bytes |')
    return '\n'.join(out)+f'\n\n{r.size} bytes.\n'
HEADF={n for n,*_ in v.Rec('h',v.HED).f}
if __name__=='__main__':
    T={'SYS':tab(v.SYS),'META':tab(v.META),'HEAD':tab(v.Rec('head',v.HED),('_',)).rsplit('\n\n',1)[0]+'\n\n40 bytes.\n','SEG':tab(v.SEG),'PDAT':tab(v.PDAT),'PATCH':tab(v.PATCH),'CUB':tab(v.CUBP),'RAT':tab(v.RATP),'LFT':tab(v.LFTP),'FAC':tab(v.FACP),'ATTR':tab(v.ATTR),'VIEW':tab(v.VIEW),'MODN':tab(v.MODN)}
    e=''
    for t,r in v.ENT.items(): e+=f'| {t} | {r.name} | {r.size} | '+', '.join(f'{o} `{n}` '+{'h':'s2','i':'i4','d':'f8','b':'i1','s':'chars'}[c]+(f'×{k}' if k>1 or c=='s' else '') for n,o,k,c in r.f if n not in HEADF)+' |\n'
    T['ENTS']='| type | object | bytes | fields after the head |\n|---|---|---|---|\n'+e
    s=open(sys.argv[1]).read()
    for k,x in T.items(): s=s.replace('{{'+k+'}}',x.rstrip())
    s=s.replace('{{NAMES}}',', '.join(f'`{n}` {o}' for o,n in sorted(v.NAMES.items(),reverse=True)))
    open(sys.argv[2],'w').write(s)
