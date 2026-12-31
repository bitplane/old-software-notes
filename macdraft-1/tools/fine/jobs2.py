from jobs import *
J.clear()
Rr=lambda: rect(1,1,3,2)
Ln=L('line',1,1,3,1)
# line looks
for n in ('dash','w2','w3','w4','w5','w6','w7','w8'): j('rect-'+n,f(line,n),R)
j('rect-w6-inside',f(line,'inside'),f(line,'w6'),R); j('rect-w6-outside',f(line,'outside'),f(line,'w6'),R)
j('line-w4',f(line,'w4'),L('line',1,1,3,2)); j('line-dash',f(line,'dash'),L('line',1,1,3,2))
for n,k in dict(end='right',start='left',both='both').items(): j('line-arrow-'+n,f(line,k),L('line',1,1,3,2))
j('dim-level',f(line,'dim'),L('line',1,1,3,1)); j('dim-upright',f(line,'dim'),L('line',1,1,1,3)); j('dim-slant',f(line,'dim'),L('line',1,1,4,3)); j('dim-odd',f(line,'dim'),L('line',1,1,3.3125,1))
j('dim-to-line',f(line,'dim'),L('line',1,1,3,1),f(line,'plain'))
# fills: column, row of the Fill menu
for n,c,r in (('white',0,1),('gray-light',0,3),('gray',0,5),('black',0,8),('slant',2,1),('level',2,7),('brick',2,9),('last',3,15)): j('rect-fill-'+n,f(fill,c,r),R)
def allfills():
    tool('rect')
    for r in range(16):
        for c in range(4):
            if r or c: desel(7.75,.12); fill(c,r)
            tool('rect'); D(.25+.4375*r,1+c,.5625+.4375*r,1.5+c)
j('fills-all',allfills)
j('oval-black',f(fill,0,8),L('oval',1,1,3,2)); j('circle-black',f(fill,0,8),L('circle',1,2,3,2)); j('triangle-black',f(fill,0,8),f(poly,[(1,1),(3,1),(2,2),(1,1)])); j('polygon-open-black',f(fill,0,8),f(poly,[(1,1),(2,2),(3,1),(4,2)]))
j('arc-black',f(fill,0,8),arc(*E,*ring(0,90)))
# text
T=lambda t,*pre: [*pre, lambda:text(1,2,t)]
j('text',*T('Sample')); j('text-moved',lambda:text(3,4,'Sample')); j('text-long',*T('The quick brown fox jumps over the lazy dog, 0123456789, and then the fox goes home to bed.'))
j('text-1-letter',*T('S')); j('text-signs',*T('!"#$%&()*+,-./:;<=>?@[]^_{|}~'))
def lines():
    tool('text'); C(1,2)
    for i,t in enumerate(('one','two','three')): i and key('Return'); typ(t)
    tool('arrow')
def acc():
    tool('text'); C(1,2)
    for a,b in (('e','e'),('u','u'),('n','n'),('grave','a')): opt(a); typ(b)
    opt('o'); opt('c'); opt('g'); opt('2'); tool('arrow')
j('text-lines',lines); j('text-accents',acc)
for n in ('9','10','14','18','24','36','48','72'): j('text-size-'+n,*T('Sample',f(font,n)))
for n in ('Chicago','Courier','Helvetica','Monaco','New York','Palatino','Symbol','Times','Zapf'): j('text-'+n.lower().replace(' ','-'),*T('Sample',f(font,n)))
for n in ('bold','italic','underline','hollow','shadow'): j('text-'+n,*T('Sample',f(style,n)))
j('text-bold-italic',*T('Sample',f(style,'bold'),f(style,'italic')))
for n in ('center','right','half','double'): j('text-lines-'+n,f(style,n),lines)
for n in ('upper','lower','title'): j('text-'+n,*T('saMPle teXt',f(style,n)))
j('text-mixed-case',*T('saMPle teXt'))
j('text-restyled',*T('Sample'),f(tool,'arrow'),f(cmd,'a'),f(font,'24'),f(style,'bold'))
