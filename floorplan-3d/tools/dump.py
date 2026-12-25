import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(sys.argv[0])))
import fp
d, i, b, u = fp.body(sys.argv[1]); print(len(d), 'packed at', i, 'body', len(b), 'after', len(u))
print(d[i-12:i].hex(' ',4))
fp.dump(b, *[int(x, 0) for x in sys.argv[2:4]])
