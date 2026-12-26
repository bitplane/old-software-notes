#!/usr/bin/env python3
"""mktries.py FOLDER - makes the hand-made files that test what ST CAD 1.2 accepts when loading"""
import sys
D=sys.argv[1]
def rec(k,x,y,t,x2,y2,e='\r\n'): return e.join(map(str,(k,x,y,t,x2,y2)))+e
Z=rec('\0',0,0,'',0,0)
def w(n,s): open(f'{D}/{n}.CAD','wb').write(s.encode('latin1'))
L=rec('L',500,350,'',600,380)   # a plain line as the last object: shows that loading went on to the end
# every printable character as a key, each a box-shaped pair of points on its own place
s=''; i=0
for c in range(33,127):
    x=20+(i%16)*38; y=30+(i//16)*60; s+=rec(chr(c),x,y,'t',x+25,y+30); i+=1
w('KEYS',s+Z)
w('LOWER',rec('l',50,50,'',150,80)+rec('c',250,100,'',40,0)+L+Z)
w('LF',(rec('L',50,50,'',150,80)+rec('F',200,50,'',300,90)+L+Z).replace('\r\n','\n'))
w('NOEND',rec('L',50,50,'',150,80)+L)
w('CUT',rec('L',50,50,'',150,80)+'F\r\n200\r\n50\r\n')
w('NUMS',rec('L',' 50','60 ','',' 150 ','90')+rec('L','+200',50,'',300,80)+rec('L',-50,200,'',100,250)+rec('L',300,200,'',900,250)+L+Z)
w('DEC',rec('L','50.7','50.2','','150.9','80')+L+Z)
w('EMPTYN',rec('L','',50,'',150,80)+L+Z)
w('BIG',rec('L',40000,50,'',150,80)+L+Z)
w('WORD',rec('LINE',50,50,'',150,80)+rec('FRAME',200,50,'',300,90)+L+Z)
w('MIDNUL',rec('L',50,50,'',150,80)+Z+L+Z)
w('LONGT',rec('X',50,60,'Ten chars.',0,0)+rec('X',50,90,'Twenty characters ok',0,0)+rec('X',50,120,'  two spaces',0,0)+rec('X',50,150,'\x84\x94\x81 \xf8',0,0)+rec('L',50,180,'word',150,190)+L+Z)
w('ROUND',rec('C',100,100,'',150,0)+rec('C',250,100,'',220,300)+rec('O',400,100,'',450,120)+rec('A',550,100,'',500,60)+rec('K',300,250,'',100,300)+rec('P',50,250,'',0,0)+rec('F',450,300,'',350,200)+L+Z)
w('BLANK','')
w('CTRLZ',rec('L',50,50,'',150,80)+L+Z+'\x1a')
w('SPACEK',rec(' ',50,50,'',150,80)+L+Z)
w('NLEAD',rec('L','  50','50','','150','80')+L+Z)
w('NTRAIL',rec('L','50 ','50','','150','80')+L+Z)
w('NPLUS',rec('L','+50','50','','150','80')+L+Z)
w('NNEG',rec('L','-50','50','','150','80')+rec('L',300,200,'',900,250)+L+Z)
w('N32767',rec('L','32767','50','','150','80')+L+Z)
w('MANY',''.join(rec('P',10+i%600,30+i//600*10,'',0,0) for i in range(4990))+L+Z)
w('MANY2',''.join(rec('P',10+i%600,30+i//600*10,'',0,0) for i in range(5010))+L+Z)
for n in (798,799,800,801,710,730,743,746,779,782,818,819,820,821,700,900,998,999,150,300,490,510,1000,2490,2510,4000): w('M%d'%n,''.join(rec('P',10+i%600,30+i//600*10,'',0,0) for i in range(n-1))+Z)
