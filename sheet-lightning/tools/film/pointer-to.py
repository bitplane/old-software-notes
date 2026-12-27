def to(X,Y,tol=3):
    for i in range(20):
        p = find()
        if p is None:
            raise SystemExit("no arrow on the screen")
        dx, dy = X-p[0], Y-p[1]
        if abs(dx) <= tol and abs(dy) <= tol:
            return
        if i == 0 and p[0]>=103 and X<103:
            rel(-760,0,40,.01)
        else:
            gain = 1.3 if i < 5 else 2.1
            a = 0 if abs(dx) <= tol else round(dx/gain)
            b = 0 if abs(dy) <= tol else round(dy/gain)
            rel(a,b,30,.01)
        time.sleep(.12)
    raise SystemExit(f"pointer did not reach {X},{Y}; last position {p}")
