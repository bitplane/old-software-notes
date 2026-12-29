import re,sys
N={0:'DEL',1:'RETURN',2:'CRSR-RIGHT',3:'F7',4:'F1',5:'F3',6:'F5',7:'CRSR-DOWN',40:'+',43:'-',44:'.',45:':',46:'@',47:',',48:'POUND',49:'*',50:';',51:'HOME',53:'=',54:'UPARROW',55:'/',57:'LEFTARROW',60:'SPACE',63:'RUN/STOP',64:'none'}
for t,c in {8:'3',9:'W',10:'A',11:'4',12:'Z',13:'S',14:'E',16:'5',17:'R',18:'D',19:'6',20:'C',21:'F',22:'T',23:'X',24:'7',25:'Y',26:'G',27:'8',28:'B',29:'H',30:'U',31:'V',32:'9',33:'I',34:'J',35:'0',36:'M',37:'K',38:'O',39:'N',41:'P',42:'L',56:'1',59:'2',62:'Q'}.items(): N[t]=c
def key(s,t): return ('SHIFT+' if s&1 else '')+('C=+' if s&2 else '')+('CTRL+' if s&4 else '')+N.get(t,'?%d'%t)
txt=open('ex/a/menuemaker.bas').read()
d=[]
for l in txt.splitlines():
    m=re.match(r'\s*(\d+)\s*data(.*)',l)
    if m and int(m[1])>=5050: d+=[int(x) for x in m[2].split(',')]
ent=[tuple(d[i:i+3]) for i in range(0,210,3)]
print(len(d),d[210:])
for s,t,k in ent: print('%s(%d)'%(key(s,t),k),end=' | ')
print()
m=open('ex/a/menue','rb').read()[2:]
tab=m[0x1e00:0x1e00+480]
dig={0:'',56:'1',59:'2',8:'3',11:'4',16:'5',19:'6'}
for r in range(12):
    out=[]
    for c in range(20):
        b1,b2=tab[2*(r*20+c)],tab[2*(r*20+c)+1]
        if b1==64: out.append('-')
        elif b2 in(38,23,30): out.append(N[b2]+dig.get(b1,'?%d'%b1))
        elif b1&128: out.append('%s%s%d'%('SH-' if b1&1 else '',N[b2],(b1>>2)&15))
        else: out.append(key(b1,b2))
    print('row%d:'%r,' '.join('%d=%s'%(c,x) for c,x in enumerate(out)))
