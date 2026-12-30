"""after.py NAME...: steps that read ASCII files back from the disk in BASIC into memory at &4000 and dump them (dN), for getting them out"""
import sys
o=[]
def L(s,w=.4): o.extend(['N '+s,'K Return',f'W {w}'])
for l in ['10 memory &3fff:a=&4000:openin n$','20 while not eof:line input#9,a$:for i=1 to len(a$):poke a,asc(mid$(a$,i,1)):a=a+1:next','30 poke a,13:poke a+1,10:a=a+2:wend:closein:poke a,26:print "ok"']: L(l)
for i,n in enumerate(sys.argv[1:]): L(f'n$="{n}.3d":goto 10',45); o+= [f'DUMP d{n}', f'S r_{n}']
print('\n'.join(o))
