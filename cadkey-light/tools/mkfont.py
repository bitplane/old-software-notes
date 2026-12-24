# learns the letters of CADKEY's 10x16 screen font: types them at the Save prompt and photographs them. Run at the prompt "Enter part file name to save"
import json; from ck import *
awake(1); s=Hand(4); F={}
def row(): a=np.asarray(grab().crop((132,744,1024,767))).astype(int); return (a[...,0]>200)
b=row(); x0=np.argwhere(b.any(0))[0][0]; print('x0',x0,'rows',np.argwhere(b.any(1)).ravel())
def learn(t):
    for _ in range(100): s.key('BackSpace')
    time.sleep(.3); s.type(t); time.sleep(.4); r=row(); n=41
    for i,c in enumerate(t):
        q=r[4:20,10*(n+i):10*(n+i)+10]; F[c]=''.join('%03x'%int(''.join('1' if v else '0' for v in l),2) for l in q)
learn('ABCDEFGHIJKLMNOPQRSTUVWXYZ'); learn('abcdefghijklmnopqrstuvwxyz'); learn(r'''!"#$%&'()*+,-./0123456789:;<=>?@[\]^_`{|}~''')
for c in 'Ag_|': print(c,*[format(int(F[c][i*3:i*3+3],16),'010b').replace('0','.') for i in range(16)],sep='\n')
json.dump(F,open(D+'/font.json','w')); s.key('Escape'); awake(0)
