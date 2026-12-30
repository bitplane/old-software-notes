import sys; from rec import *; import scenes
dry='-d' in sys.argv; a=[x for x in sys.argv[1:] if x!='-d']
for n in a[1:]:
    r=Rec(f'{W0}/{a[0]}/{n}',dry); getattr(scenes,n)(r); r.wait(.3); r.close(); xd.save(f'{W0}/../shots/{n}.png'); print(n,round(r.t,1),r.n)
