import re,sys
ch='';prev='';n=None
L=open('ref.txt').read().split('\n')
for i,l in enumerate(L):
    s=l.strip()
    if s.startswith('=== '): ch=s.split('/')[1]
    elif s.startswith('## '): print(f'[{ch}] # {s[3:]}')
    elif s.startswith('Function'):
        j=i-1
        while not L[j].strip(): j-=1
        f=s[8:].strip() or L[i+1].strip()
        print(f'[{ch}]  - {L[j].strip().lstrip("#").strip()}: {f[:70]}')
