import sys
def ents(f):
    L=[l.strip() for l in open(f,encoding='cp437').read().split('\n')]; P=list(zip(L[0::2],L[1::2])); out=[];cur=None
    for a,b in P:
        if a=='0':
            cur=[b,{}]; out.append(cur)
        elif cur: cur[1][a]=b
    return out
if __name__=='__main__':
    for k,d in ents(sys.argv[1]):
        if len(sys.argv)<3 or sys.argv[2] in d.get('8','') or sys.argv[2]==k: print(k,' '.join(f'{a}={b}' for a,b in d.items()))
