import sys,importlib.util,os
s=importlib.util.spec_from_file_location('r',''+os.environ.get('WORKSHOP','.')+'/programs/input-cad-c64/new/notes/tools/inputcad.py'); R=importlib.util.module_from_spec(s); s.loader.exec_module(R)
F=os.environ.get('WORKSHOP','.')+'/programs/input-cad-c64/new/testdata/fine/'
def rd(n,kd='g'): return R.read(open(F+n+'.'+kd,'rb').read(),kd)
def L(p1,p2,t=0,th=False):
    "typed points in either order: the program puts the smaller x first (equal x: see README)"
    return (frozenset([p1,p2]),t,th)
def lines(r): return [(frozenset([l['p1'],l['p2']]),l['type'],l['thick']) for l in r['lines']]
def rect(a,b,c,d,t=0,th=False): return [L((a,d),(c,d),t,th),L((a,b),(a,d),t,th),L((a,b),(c,b),t,th),L((c,b),(c,d),t,th)]
def chain(*p): return [L(p[i],p[i+1]) for i in range(len(p)-1)]
def circ(r): return [(c['centre'],c['radius'],c['start'],c['end'],c['mark'],c['type'],c['thick']) for c in r['circles']]
def txt(r): return [(t['at'],t['text'],t['turn'],t['wide'],t['tall']) for t in r['texts']]
def pl(r): return [(p['at'],p['object']) for p in r['placed']]
bad=[]; n_=0
def eq(n,got,want):
    global n_; n_+=1
    if got!=want: bad.append((n,got,want))
A=((40,40),(200,40))
for n,a in [('line-base',{}),*[('line-type%d'%i,dict(t=i)) for i in (1,3,4,5,6,7)],('line-thick-t5',dict(t=5,th=True)),('line-reversed',{}),('linetype-edit',dict(t=1))]:
    eq(n,lines(rd(n)),[L(*A,**a)])
for n,p in dict({'line-vertical':((40,40),(40,160)),'line-diagonal':((40,40),(200,160)),'line-diag-rev':((200,40),(40,160)),'line-zero':((100,60),(100,60)),'line-max':((0,0),(1023,1023)),'line-low':((40,300),(300,440)),'window-moved':((200,130),(360,240))}).items():
    eq(n,lines(rd(n)),[L(*p)])
eq('win',(rd('window-moved')['window'],rd('line-low')['window'],rd('text-far')['window'],rd('circle-far')['window']),((160,96),(0,256),(544,208),(440,304)))
eq('polyline',lines(rd('polyline-open')),chain((40,120),(80,40),(120,120),(160,40),(200,120)))
eq('triangle',lines(rd('triangle')),chain((40,120),(200,120),(120,32),(40,120)))
eq('rect-t3',lines(rd('rect-thick-t3')),rect(40,40,200,120,3,True))
eq('rect-rev',set(lines(rd('rect-reversed'))),set(rect(40,40,200,120)))
for n,c in {'circle-plain':((160,96),60,0,1023,0,0,False),'circle-mark':((160,96),60,0,1023,1,0,False),'circle-thick':((160,96),60,0,1023,0,0,True),
 'circle-type1':((160,96),60,0,1023,0,1,False),'circle-r127':((160,128),127,0,1023,0,0,False),'circle-r2':((160,96),2,0,1023,0,0,False),
 'circle-corner':((16,16),60,0,1023,0,0,False),'circle-far':((600,400),60,0,1023,0,0,False),'arc-over-zero':((160,96),60,768,255,0,0,False),
 'arc-long':((160,96),60,255,0,0,0,False),'arc-equal':((160,96),60,256,256,0,0,False),'arc-1-degree':((160,96),127,256,259,0,0,False)}.items():
    eq(n,circ(rd(n)),[c])
for n,w_,t_ in [('text-base',False,False),('text-wide',True,False),('text-tall',False,True),('text-wide-tall',True,True)]:
    eq(n,txt(rd(n)),[((40,40),'ABC',0,w_,t_)])
for a in (90,180,270): eq('text-%d'%a,txt(rd('text-%d'%a)),[((160,96),'ABC',a,False,False)])
eq('digits',txt(rd('text-digits'))[0][1],'0123456789 +-*/=.,:;()?!%&')
eq('long',txt(rd('text-long'))[0][1],'ABCDEFGHIJKLMNOPQRSTUVWXYZABCDEFGP')
eq('three',[(t[0],t[1]) for t in txt(rd('text-three'))],[((40,72),'THIRD'),((40,56),'SECOND'),((40,40),'FIRST')])
eq('far',txt(rd('text-far')),[((700,300),'FAR',0,False,False)])
for n,p in {'obj-twice':[((40,40),1),((120,80),1)],'obj-two-defs':[((40,40),1),((100,40),2)],'obj-deleted':[((40,40),1)],'obj-unplaced':[]}.items():
    eq(n,pl(rd(n)),p)
for n in ('obj-ell','obj-ell-mirx','obj-ell-miry','obj-filled','obj-wide','obj-tall','obj-copy','obj-copy-tall'): eq(n,pl(rd(n)),[((40,40),1)])
box=lambda n,i=0:(rd(n)['objects'][i]['shape'],rd(n)['objects'][i]['box'],rd(n)['objects'][i]['points'])
eq('sq',box('obj-unplaced'),('wide',(0,0,8,8),32)); eq('filled',box('obj-filled'),('wide',(0,0,8,8),81))
eq('ell',box('obj-ell'),('wide',(0,0,10,16),27)); eq('mirx',box('obj-ell-mirx'),('wide',(85,0,95,16),27)); eq('miry',box('obj-ell-miry'),('wide',(0,25,10,41),27))
eq('two',[box('obj-two-defs',i) for i in (0,1)],[('wide',(0,0,8,8),32),('wide',(0,1,10,16),26)])
eq('wide',box('obj-wide'),('wide',(0,0,90,20),111)); eq('tall',box('obj-tall'),('tall',(0,0,20,80),101))
eq('copy',box('obj-copy'),('wide',(8,8,48,40),144)); eq('copyt',box('obj-copy-tall'),('tall',(8,8,32,72),176))
eq('two-lines',lines(rd('two-lines')),[L(*A),L((40,80),(200,80))]); eq('line-del',lines(rd('line-deleted')),[L((40,80),(200,80))])
eq('empty',(lines(rd('empty')),lines(rd('all-deleted'))),([],[])); eq('text-del',txt(rd('text-deleted')),[((40,40),'KEEP',0,False,False)])
base=rd('shapes-base')
for n,(dx,dy) in (('shapes-moved',(40,24)),('shapes-wrapped',(920,0))):
    r=rd(n); m=lambda p:((p[0]+dx)%1024,(p[1]+dy)%1024)
    eq(n+' lines',lines(r),[(frozenset(map(m,s)),t,th) for s,t,th in lines(base)])
    eq(n+' circ',[c['centre'] for c in r['circles']],[m(c['centre']) for c in base['circles']])
    eq(n+' text',[t['at'] for t in r['texts']],[m(t['at']) for t in base['texts']])
pos={1:(10,20),2:(30,40),3:(50,60),4:(300,70),5:(80,500),6:(600,700),7:(1023,1023),8:(1,1),9:(256,256)}
eq('pos',rd('positions')['positions'],pos); eq('pos.p',rd('positions','p')['positions'],pos)
m=rd('many-200-lines'); eq('many',lines(m),[L((8+16*i,8+8*j),(8+16*i+12,8+8*j+6)) for j in range(20) for i in range(10)])
g=rd('everything')
eq('ev .l',(lines(rd('everything','l')),circ(rd('everything','l'))),(lines(g),circ(g)))
eq('ev .t',txt(rd('everything','t')),txt(g)); eq('ev .o',(pl(rd('everything','o')),rd('everything','o')['objects'][0]['data']),(pl(g),g['objects'][0]['data']))
eq('ev .i',rd('everything','i')['objects'][0]['data'],g['objects'][0]['data']); eq('ev .k',rd('everything','k')['line_patterns'],g['line_patterns'])
eq('ev .p',rd('everything','p'),{k:g[k] for k in ('cursor','window','positions')})
eq('ev pl',pl(g),[((220,100),1),((250,100),1)]); eq('ev txt',txt(g),[((296,60),'UP',90,False,False),((200,48),'SMALL TEXT',0,False,False),((200,20),'TITLE',0,True,True)])
eq('ev circ',circ(g),[((160,60),30,0,1023,1,0,False),((160,130),30,256,767,0,0,False)])
# endpoint order in the file
o={'p1x<=p2x':0,'other':[]}
for f in sorted(os.listdir(F)):
    if f.endswith('.g') and f!='shapes-wrapped.g':
        for l in rd(f[:-2])['lines']:
            a,b=l['p1'],l['p2']
            if a[0]<b[0] or a[0]==b[0] and a[1]>=b[1]: o['p1x<=p2x']+=1
            else: o['other'].append((f,a,b))
print(n_,'checks,',len(bad),'differ'); [print(str(b)[:300]) for b in bad]
print('line order',o['p1x<=p2x'],o['other'][:5])
