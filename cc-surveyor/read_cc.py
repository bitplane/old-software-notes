#!/usr/bin/env python3
"""read_cc.py FILE... - reads the files of CC-SURVeyor 4 (.ccc .lay .set .ccx .dxf) and prints what is in them as JSON. Layout: format.md"""
import json,re,sys,os

def _lines(path):
    return [l for l in open(path,'rb').read().decode('cp437').replace('\x1a','').split('\r\n')]

def ccc(path):
    L=_lines(path); i=1
    out={'version':L[0],'points':{},'attrs':{},'lines':[],'curves':[]}
    while L[i]!='0 0 0':                              # point, north, east
        n,no,ea=L[i].split(); out['points'][int(n)]=(float(no),float(ea)); i+=1
    i+=1
    while L[i]!='0 -1 0':                             # point, height, description; only points that have one
        m=re.match(r'\s*(\d+)\s+(-?[\d.]+) (.*)$',L[i],re.S); out['attrs'][int(m[1])]=(float(m[2]),m[3]); i+=1
    i+=1
    pairs=[]
    while L[i] and not L[i].startswith('-999'):       # lines: first, second, -1
        pairs.append(int(L[i])); i+=1
    k=0
    while k<len(pairs):
        assert pairs[k+2]==-1,pairs; out['lines'].append((pairs[k],pairs[k+1])); k+=3
    for l in L[i+1:]:                                 # curves: start, centre, end
        v=[int(x) for x in l.replace(',',' ').split()]
        if v: out['curves'].append(tuple(v))
    return out

def lay(path):
    L=[l for l in _lines(path) if l.strip()]; out={'head':{},'layers':[],'ranges':[]}
    for l in L:
        f=[x.strip() for x in l.split(',')]
        if f[0] in('NET','CONTOUR'): out['head'][f[0]]=int(f[1])
        elif len(f)==2: out['layers'].append((f[0],int(f[1])))                                   # name, line type; layer 1 to 7 in order
        elif len(f)==3: out['ranges'].append(tuple(int(x) for x in f))                             # first point, last point, layer
        else: out.setdefault('other',[]).append(l)
    return out

def settings(path):
    out={}
    for l in _lines(path):
        if not l.strip(): continue
        f=[x.strip() for x in l.split(',')]; out[f[0]]=f[1] if len(f)==2 else f[1:]
    return out

def _num(t):
    """a number, or the text as it stands where the program marked it as too big for its field (C%...)"""
    return t if '%' in t else float(t)

def ccx(path):
    out={}
    for l in _lines(path):
        if not l.strip(): continue
        n,no,ea,el,desc=l.split(',',4); out[int(n)]=(_num(no),_num(ea),_num(el),desc)
    return out

def dxf(path):
    L=[l.strip() for l in _lines(path)]; out=[]; e=None
    for c,v in zip(L[0::2],L[1::2]):
        if c=='0':
            e={'type':v}; out.append(e)
        elif e is not None: e[int(c)]=v
    return [e for e in out if e['type'] not in('SECTION','ENDSEC','EOF')]

READ={'.ccc':ccc,'.lay':lay,'.set':settings,'.ccx':ccx,'.dxf':dxf}

if __name__=='__main__':
    for p in sys.argv[1:]:
        print(p,json.dumps(READ[os.path.splitext(p)[1].lower()](p)))
