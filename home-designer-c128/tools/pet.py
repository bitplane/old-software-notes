import sys
def conv(b):
    o=[]
    for c in b:
        if c==13: o.append('\n')
        elif 65<=c<=90: o.append(chr(c+32))
        elif 193<=c<=218: o.append(chr(c-128))
        elif 97<=c<=122: o.append(chr(c-32))
        elif 32<=c<=64 or c in (91,93): o.append(chr(c))
        else: o.append('')
    return ''.join(o)
print(conv(open(sys.argv[1],'rb').read()))
