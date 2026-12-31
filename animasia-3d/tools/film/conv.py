"""steps in snapshot pixels (704x231) -> engine's 704x528 space.  P h v / W h v: click / move at world h,v"""
def Y(y): return round((y-16)*2.276+38)
def wx(h): return round(372+float(h))
def wy(v): return 128.5-float(v)/2.35
def conv(s):
    a=s.split(' ')
    if a[0] in ('P','W'): return '%s %d %d'%('c' if a[0]=='P' else 'm',wx(a[1]),Y(wy(a[2])))+(' '+' '.join(a[3:]) if a[3:] else '')
    if a[0] in ('m','c','dc','p','r'): a[2]=str(Y(float(a[2])))
    elif a[0]=='d': a[2]=str(Y(float(a[2]))); a[4]=str(Y(float(a[4])))
    return ' '.join(a)
