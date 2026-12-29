exec(open(__file__.replace('b.py','k.py')).read())
def rot(n,axis,a):
    base(); s.turn(axis,(150,160),(150,160),a); done(n)
def f():
    base(); s.scale('Uniform',(150,160),(250,270)); done('scu')
    base(); s.scale('Differential',(150,160),(250,280)); done('scd')
    rot('rz90','Z',90); rot('rzm90','Z',-90); rot('rz360','Z',360); rot('rx60','X',60); rot('ry60','Y',60)
    s.clear(); s.circle(2,(200,200),40); done('cir')
    s.clear(); s.circle(2,(200,200),40,(300,200)); done('cirfin')
run(f)
