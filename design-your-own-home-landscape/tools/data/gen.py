import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
import draw, mk
args=sys.argv[1:]; repl=args[:1]==['-r']; args=args[repl:]
out=[]
for n in args:
    s=mk.save(n)
    if repl: s=s[:-2]+['c 283 132','w 12']+s[-1:]
    out+=draw.D[n]+s
print('\n'.join(out))
