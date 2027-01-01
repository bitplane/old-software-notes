import os
D=os.path.expanduser('~/work/t-square/c/TSQUARE/USERS/OURS/FINE/')
def index():
    d=open(D+'DIRECT.DAT','rb').read(); return {d[i:i+30].decode().strip():k+2 for k,i in enumerate(range(78,len(d),78))}
if __name__=='__main__': print(index())
