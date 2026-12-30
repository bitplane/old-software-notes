import sys,re
b=open(sys.argv[1],'rb').read()
n=int(sys.argv[2]) if len(sys.argv)>2 else 4
def c(x):
    if 65<=x<=90: return chr(x+32)
    if 193<=x<=218: return chr(x-128)
    if 32<=x<=64 or x in (91,93): return chr(x)
    return None
cur='';out=[]
for x in b:
    ch=c(x&0xff)
    if ch: cur+=ch
    else:
        if len(cur)>=n and re.search('[a-z]{3}',cur,re.I): out.append(cur)
        cur=''
print(' | '.join(out))
