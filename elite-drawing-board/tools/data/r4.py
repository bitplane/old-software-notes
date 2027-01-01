exec(open('r3.py').read())
def text(s, size='200', *steps, width="15'"):
    def f():
        font(); field(468 if False else 468, size) if False else None
        c(200,468); ty(size); key('Return',.5)
        tool('text'); c(X(5),Y(12)); 
        for i,line_ in enumerate(s.split('\n')):
            if i: key('ctrl+Return')
            ty(line_)
        key('Return',.8); arrow(); c(X(5)+8,Y(12))
        setstd(Width=width); font()
        for st in steps: st()
    return f
def fv(row, v): return lambda: (c(200,row), key('Home',.1), key('shift+End',.1), ty(v), key('Return',.6))
def fd(row, opty): return lambda: drop(row, opty, x=200)
def dimv(x0,y0,x1,y1): return lambda: draw('dim',x0,y0,x1,y1)
R = {
 'text-base': text('Hello 123'),
 'text-size-400': text('Hello 123','400'),
 'text-bold': text('Hello 123','200', fv(501,'True')),
 'text-italic': text('Hello 123','200', fv(518,'True')),
 'text-strikethrough': text('Hello 123','200', fv(535,'True')),
 'text-underline': text('Hello 123','200', fv(552,'True')),
 'text-courier': text('Hello 123','200', fv(485,'Courier New')),
 'text-red': text('Hello 123','200', lambda: color(621,'red',x=200)),
 'text-rotation-45': text('Hello 123','200', fv(638,'45')),
 'text-rotate-right': text('Hello 123','200', lambda: fmt('rright')),
 'text-align-right': text('Hello 123','200', fd(570,547)),
 'text-valign-top': text('Hello 123','200', fd(587,507)),
 'text-style-standard': text('Hello 123','200', fd(604,524)),
 'text-style-boxed': text('Hello 123','200', fd(604,581)),
 'text-two-lines': text('First line\nSecond line'),
 'text-accents': text('ærø café 20° ±½ Ñ µ'),
 'text-long': text('The quick brown fox jumps over the lazy dog. '*6, '100', width="25'"),
 'dim-vertical': dimv(8,10,8,25),
 'dim-diagonal': dimv(5,10,20,30),
 'dim-reversed': dimv(15,10,5,10),
}
