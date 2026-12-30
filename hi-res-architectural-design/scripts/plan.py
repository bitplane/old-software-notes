import sys
W=sys.argv[1]; B='/home/user/tmp/oc-try-hires-arch'
# (action, pixel or None)
S=[('.',(42,28)),('<',(210,28)),('<',(210,140)),('<',(42,140)),('<',(42,28)),
('.',(126,28)),(',',(126,140)),('.',(175,28)),(',',(175,77)),(',',(210,77)),
('col0',None),('.',(63,28)),(',',(91,28)),('.',(147,140)),(',',(175,140)),('.',(126,105)),(',',(126,119)),('.',(175,49)),(',',(175,63)),('.',(42,70)),(',',(42,98)),
('col3',None),('.',(63,28)),('-',(91,28)),('.',(42,70)),('-',(42,98)),
('O',(147,140)),('D',(126,119)),('B',(203,49)),('T',(182,42)),('W',(189,70)),('#8',(77,105)),('#5',(63,100)),('#5',(91,100)),('R',(147,49)),('J',(133,70)),('Dturn',(175,63))]
o=[]; rows=['| Step | Sideways | Up/down | Then press |','|---|---|---|---|']; last=(0,0)
def ft(d,a,b):
    return '—' if d==0 else '%g %s'%(round(abs(d)*100/280,1), a if d>0 else b)
for i,(k,pos) in enumerate(S,1):
    if pos is None:
        c=k[-1]; rows.append('| %d | | | `/` then `%s` (%s) |'%(i,c,'black: the next lines cut openings' if c=='0' else 'white again')); o+=['t /','w 2','t '+c,'w 2']; continue
    o.append('at %d %d'%pos)
    if k in '.<,-': text='`%s`'%k; o+=['t '+k]
    elif k.startswith('#'): text='`ESC`, `%s`, `RETURN`, then `SPACE`'%k[1:]; o+=['k Escape','w .6','t '+k[1:],'k Return','w .6','k space']
    elif k=='Dturn': text='`D`, then `R` once (turns the door), then `SPACE`'; o+=['t D','w .4','t R','w .4','k space']
    else: text='`%s` then `SPACE`'%k; o+=['t '+k,'w .4','k space']
    o.append('w .5')
    rows.append('| %d | %s | %s | %s |'%(i,ft(pos[0]-last[0],'right','left'),ft(pos[1]-last[1],'down','up'),text)); last=pos
o+=['k Return','w 2','s plan0']
for t,x,y in (('LIVING',56,112),('KITCHEN',133,84),('BATH',177,51),("60' X 40'",91,150)):
    o+=['t 5','w 2','t H','w 2','t '+t,'k Return','w 2','k space','w 1','at %d %d'%(x,y),'w %.0f'%(2+len(t)/4),'k space','w %.0f'%(3+len(t)/5),'k space','w 2']
o+=['disk 1 %s/disks/pics.do'%B,'w 2','t 6','w 2','t PLAN','k Return','fast','w 3','slow','w 2','t 9','w 2','s plan1','k space','w 2','cmd peek 2000 8192','w 1']
open(W+'/run/plan.txt','w').write('\n'.join(o)+'\n')
g=open(sys.argv[2]).read()
if '{STEPS}' in g: open(sys.argv[2],'w').write(g.replace('{STEPS}','\n'.join(rows)))
