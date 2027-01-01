# pars.py - writes par/NAME.par for every drawing. A list item is one line of the file
P={}
def d(n,s): P[n]=['START/3.1','LT1','LT9']+s.split(' | ')+['END']
L='LN2 | X=40,Y=40 | X=100,Y=0 | AC'; BOX='X=30,Y=30 | X=120,Y=20'
d('LINEPEN2','LT10 | '+L); d('LINEDASH','LT2 | '+L); d('LINEV0','VS1 | T=/0,1/ | '+L+' | VS1 | T=/1,0/'); d('LINEDEL',L+' | DE2 | X=90,Y=40 | AC')
d('LINEMOV',L+f' | DR1 | {BOX} | T=/1//1/ | X=40,Y=40 | X=0,Y=30 | AC'); d('LINEROT',L+f' | DR4 | {BOX} | X=40,Y=40 | N=30 | AC')
d('LINEMIR',L+f' | LT3 | LN2 | X=30,Y=60 | X=130,Y=0 | AC | LT1 | DR3 | {BOX} | X=90,Y=60 | AC')
d('LINEPCH',L+' | LT10 | LT20 | X=90,Y=40 | AC'); d('LINEORIG','FA2 | X=20,Y=20 | LN2 | X=20,Y=20 | X=100,Y=0 | AC')
A='LN2 | X=40,Y=40 | X=100,Y=60 | AC'; B='LN2 | X=40,Y=100 | X=100,Y=-60 | AC'
d('ORDAB',A+' | LT10 | '+B); d('ORDBA','LT10 | '+B+' | LT9 | '+A)
d('RECT','LN1 | X=40,Y=40 | X=100,Y=0 | X=0,Y=60 | X=-100,Y=0 | X=0,Y=-60 | AC'); d('POLYOPEN','LN1 | X=40,Y=40 | X=100,Y=0 | X=0,Y=60 | X=-100,Y=0 | AC')
d('CIRCLE','LN5 | X=100,Y=100 | X=30,Y=0 | A=360,L=30 | AC'); d('ARCACW','LN5 | X=100,Y=100 | X=30,Y=0 | A=90,L=30 | AC'); d('ARCCW','LN4 | X=100,Y=100 | X=30,Y=0 | A=90,L=30 | AC')
d('ARCZERO','LN5 | X=100,Y=100 | X=30,Y=-30 | A=90,L=42.4264 | AC')
d('PERPANG',L+' | LN9 | X=60,Y=100 | X=60,Y=40 | X=0,Y=-60 | LN10 | N=30 | X=100,Y=40 | X=90,Y=40 | X=60,Y=35 | AC')
d('TANGENT','LN5 | X=60,Y=100 | X=20,Y=0 | A=360,L=20 | X=160,Y=100 | X=30,Y=0 | A=360,L=30 | AC | LN11 | X=60,Y=120 | X=160,Y=130 | AC')
d('PARALLEL',L+' | LN14 | X=90,Y=40 | N=10 | N=3 | AC')
d('FIXARC','LN28 | N=25 | X=80,Y=100 | X=30,Y=0 | X=95,Y=125 | AC'); d('FIXFULL','LN27 | LN28 | N=25 | X=80,Y=100 | X=30,Y=0 | X=95,Y=125 | AC')
def t(n,pre='',txt='ABC 123',post=''): d(n,'TE3 | TE9 | TE29 | '+pre+f'TE17 | X=40,Y=40 | T=/{txt}/ | AC'+post)
t('TXT'); t('TXTBIG','TE5 | '); t('TXTANG','TE21 | N=45 | '); t('TXTSLNT','TE10 | '); t('TXTUND','TE16 | '); t('TXTMID','TE30 | ')
t('TXTRESIZ',post=' | TE5 | TE23 | X=41,Y=41'); t('TXTLONG',txt='THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG 0123456789 TWICE OVER'); t('TXTACC',txt='é ü ñ Å ° ± µ £')
DL='LN2 | X=40,Y=40 | X=100.25,Y=0 | AC | TE3'; DP='X=40,Y=40 | X=140.25,Y=40 | X=90,Y=70 | AC'
d('DIM',DL+' | DI2 | '+DP); d('DIMBRK',DL+' | DI3 | '+DP); d('DIMOUT',DL+' | DI4 | '+DP); d('DIMDEC',DL+' | DI13 | N=2 | DI2 | '+DP)
d('DIMTOL',DL+' | DI14 | N=0.5 | DI2 | '+DP); d('DIMOWN',DL+' | DI26 | DI2 | '+DP[:-5]+' | T=/ABOUT A HUNDRED/ | AC')
CPY=' | CP1 | X=30,Y=30 | X=130,Y=50 | T=/1//2/ | X=40,Y=40 | X=20,Y=100 | AC'
d('DIMCOPY',DL+' | DI2 | '+DP+CPY); d('DIMCPOFF',DL+' | DI2 | '+DP+' | DI34'+CPY)
d('DIMARROW','LN2 | X=40,Y=40 | X=100,Y=60 | AC | TE3 | DI11 | N=0 | DI2 | X=40,Y=40 | X=140,Y=100 | X=90,Y=130 | AC')
HB='LN1 | X=40,Y=40 | X=80,Y=0 | X=0,Y=60 | X=-80,Y=0 | X=0,Y=-60 | AC'; HP=' | T=/A/ | X=80,Y=40 | AC'
d('HATBOX',HB+' | HA2'+HP); d('HATSPACE',HB+' | HA12 | N=10 | HA2'+HP); d('HATANG',HB+' | HA16 | N=30'+HP)
d('NUMFRAC','LN2 | X=10.01,Y=20.002 | X=123.456,Y=0.789 | X=50,Y=50 | X=0.001,Y=0 | AC')
d('NUMNEG','FA2 | X=200,Y=150 | LN2 | X=-160,Y=-110 | X=100,Y=0 | AC')
d('NUMEDGE','LN2 | X=-20,Y=50 | X=60,Y=0 | AC | LN2 | X=400,Y=100 | X=60,Y=0 | AC | LN2 | X=40,Y=200 | X=-60,Y=0 | AC')
d('NUMBIG','FA14 | VS28 | T=/1//1000/ | LN2 | X=20,Y=30 | X=150,Y=0 | AC | TE3 | DI2 | X=20,Y=30 | X=170,Y=30 | X=90,Y=60 | AC')
d('SCALE21','VS28 | T=/2//1/ | LN2 | X=10,Y=20 | X=50,Y=0 | AC')
d('SYMTURN','SY2 | T=/FLAG/ | X=100,Y=100 | X=-40,Y=0 | AC'); d('SYMDEL','SY2 | T=/FLAG/ | X=40,Y=40 | AC | DE6 | X=40,Y=60 | AC')
d('COPYROT',L+f' | CP5 | N=3 | CP4 | {BOX} | X=40,Y=40 | N=30 | AC')
d('SHEETA0',L+' | TE3 | TE17 | X=1000,Y=700 | T=/A0/ | AC')
d('ALL','LN1 | X=40,Y=40 | X=120,Y=0 | X=0,Y=80 | X=-120,Y=0 | X=0,Y=-80 | AC | LN5 | X=100,Y=80 | X=20,Y=0 | A=360,L=20 | AC | HA12 | N=6 | HA2 | T=/A/ | X=100,Y=40 | X=120,Y=80 | AC | TE3 | DI2 | X=40,Y=40 | X=160,Y=40 | X=100,Y=20 | AC | LN4 | X=220,Y=80 | X=30,Y=0 | A=90,L=30 | AC | LT3 | LN2 | X=200,Y=40 | X=80,Y=0 | AC | LT10 | LT2 | LN2 | X=200,Y=30 | X=80,Y=0 | AC | LT1 | LT9 | TE5 | TE17 | X=40,Y=140 | T=/ALL SORTS/ | AC | SY2 | T=/FLAG/ | X=300,Y=100 | AC | CN1 | X=350,Y=50 | AC | VS1 | T=/0,1/ | LN2 | X=40,Y=180 | X=100,Y=0 | AC | VS1 | T=/1,0/')
for n,l in P.items():
    assert len(n)<=8 and max(map(len,l))<=79,(n,max(l,key=len))
    open(f'par/{n}.par','w').write('\n'.join(l)+'\n')
print(len(P),' '.join(P))
