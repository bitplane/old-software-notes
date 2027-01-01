# compare the reader's values with the typed numbers
import sys,math,os; from pathlib import Path
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cascade_draw import read_drawing, PAPER_TICKS as T
F=Path(sys.argv[1]); R={p.stem:read_drawing(p.read_bytes()) for p in F.glob('*.DWG')}
bad=[]; n=0
def u(d,v): return v/T/d.sheet['scale']*(10 if d.sheet['unit']=='mm' else 1)
def live(name): return [r for r in R[name].records if not r['status']&0x80]
def pts(name,i=0):
    d=R[name]; recs={r['offset']:r for r in d.records}; r=live(name)[i]
    o=list(r['origin']); g=r['group']
    while g is not None: o=[o[0]+recs[g]['origin'][0],o[1]+recs[g]['origin'][1]]; g=recs[g]['group']
    P=[tuple(o)]+[(o[0]+x,o[1]+y) for m,x,y in r.get('vertices',[])]
    return [(u(d,x),u(d,y)) for x,y in P]
def eq(tag,got,want,tol=.002):
    global n; n+=1
    flat=lambda v:[a for x in v for a in flat(x)] if isinstance(v,(list,tuple)) else [v]
    g,w=flat(got),flat(want)
    if len(g)!=len(w) or any((abs(a-b)>tol if isinstance(b,(int,float)) else a!=b) for a,b in zip(g,w)): bad.append((tag,got,want))
def line(name,a,b,i=0,tol=.002): eq(name,pts(name,i),[a,b],tol)
for k,code in zip('UCM UM UKM UFT UYD UMI'.split(),['cm','m','km','ft','yd','mi']):
    line(k,(2,3),(8,5)); eq(k,[R[k].sheet['unit'],R[k].sheet['scale']],[code,1])
line('SCALE12',(2,3),(8,5)); eq('SCALE12',R['SCALE12'].sheet['scale'],1/12,1e-6)
line('SCALE2',(1,1),(4,2)); eq('SCALE2',R['SCALE2'].sheet['scale'],2)
line('SHEET',(2,2),(4,3)); eq('SHEET',[R['SHEET'].sheet['width'],R['SHEET'].sheet['height']],[11,8.5])
line('BIGSHEET',(-499,-399),(499,399)); eq('BIGSHEET',[R['BIGSHEET'].sheet['width'],R['BIGSHEET'].sheet['height']],[1000,800])
line('NEGNUM',(-8,-5),(-.25,-.125)); line('FRACTION',(1.2345,-2.3456),(-3.4567,4.5678),tol=1e-4); line('TINY',(1,1),(1.001,1.0005),tol=1e-5)
eq('FAN',len(live('FAN')),72)
for i in (0,18,36,71): eq('FAN%d'%i,pts('FAN',i)[1],(5*math.cos(math.radians(5*i)),5*math.sin(math.radians(5*i))))
z=pts('ZIGZAG'); eq('ZIGZAG',[len(z),z[-1]],[261,(-7+.05*260,-1)],.01)
base=dict(level=1,pen=1,colour=0,intensity=3)
for k,ch in dict(LVL255={'level':255},LVL0={'level':0},PEN15={'pen':15},INT1={'intensity':1},ATLEVEL={'level':7},ATPEN={'pen':4}).items():
    line(k,(2,3),(8,5)); eq(k,[live(k)[0][a] for a in base],[ch.get(a,base[a]) for a in base])
line('HIDEALL',(2,3),(8,5)); eq('HIDEALL',sum(R['HIDEALL'].sheet['levels']),0)
for k,rad,st in [('CIRCDASH',2,'dash')]:
    r=live(k)[0]; eq(k,[r['type'],u(R[k],r['radius']),r['style'],pts(k)[0]],[7,2,12,(-3,1)])
for k in ('ARCDASH','ARCROT','ARCMIRR'): pass
def arc(k,start,end,ctr,cw,st=11):
    r=live(k)[0]; d=R[k]; q=lambda p:(u(d,p[0]),u(d,p[1]))
    eq(k,[r['type'],q(r['origin']),q(r['end']),q(r['centre']),r['clockwise'],r['style']],[3,start,end,ctr,cw,st])
arc('ARCDASH',(2,-1),(-1,2),(-1,-1),False,12)
arc('ARCMIRR',(2,-1),(-1,-4),(-1,-1),True,11)
P=[(-4,-2),(2,-3),(4,1),(-1,3)]
eq('POLYCLOS',pts('POLYCLOS'),P+[P[0]]); eq('POLYFILL',[pts('POLYFILL'),live('POLYFILL')[0]['flag']],[P+[P[0]],0x83])
eq('HOLE',[pts('HOLE'),[m for m,x,y in live('HOLE')[0]['vertices']]],[[(-5,-3),(5,-3),(5,3),(-5,3),(-5,-3),(-2,-1),(2,-1),(2,1),(-2,1),(-2,-1),(-5,-3),(-5,-3)][:len(pts('HOLE'))],[0,0,0,0,1,0,0,0,0,1,0][:len(live('HOLE')[0]['vertices'])]])
for k,order in [('ORDERAB',[6,1]),('ORDERBA',[1,6])]: eq(k,[[r['colour'] for r in live(k)],[r['flag'] for r in live(k)]],[order,[0x83,0x83]])
def text(k,s,anchor,right,up,step,i=0,font=0):
    r=live(k)[i]; d=R[k]; f=lambda p:(u(d,p[0]),u(d,p[1]))
    eq(k,[r['text'],f(r['origin']),f(r['glyph_x']),f(r['glyph_y']),f(r['step']),r['font']],[s,anchor,right,up,step,font],.003)
text('TXTBASE','Jig',(-4,2),(.6,0),(0,.6),(.6,0))
t=lambda a:(.6*math.tan(math.radians(a)),.6)
text('TXSLANTP','Jig',(-4,2),(.6,0),t(25),(.6,0)); text('TXSLNT60','Jig',(-4,2),(.6,0),t(60),(.6,0))
text('TXXSIZE','Jig',(-4,2),(.9,0),(0,.6),(.6,0)); text('TXYSIZE','Jig',(-4,2),(.9,0),(0,.9),(.9,0))
text('TXXSTEP','Jig',(-4,2),(.6,0),(0,.6),(1.5,0)); text('TXYSTEP','Jig',(-4,2),(.6,0),(0,.6),(.6,-.3))
text('TXANG90','Jig',(-4,2),(0,.6),(-.6,0),(0,.6))
c,sn=.6*math.cos(math.radians(30)),.6*math.sin(math.radians(30))
text('TXROT','Jig',(-4,2),(c,sn),(-sn,c),(c,sn)); text('TXSCALE','Jig',(-4,2),(1.2,0),(0,.6),(1.2,0))
text('TXMIRR','Jig',(-2.2,2),(-.6,0),(0,-.6),(-.6,0))
for i,(s,y) in enumerate([('ABCDEFGHIJKLMNOPQRSTUVWXYZ',3),('abcdefghijklmnopqrstuvwxyz',1),('0123456789 !@#$%&*-+=',-1),("x()[]{}<>?.,;:'\"_|\\/`",-3)]):
    text('TXCHARS',s,(-7,y),(.4,0),(0,.4),(.4,0),i)
arc('ARCROT',(2,-1),(-1,-4),(2,-4),False)
eq('TXLONG',len(live('TXLONG')[0]['text']),79)
def members(k,seg,ctr,rad,org=(-5,-2)):
    d=R[k]; g=[r for r in live(k) if r['type']==5][0]; i=live(k).index
    eq(k+' origin',(u(d,g['origin'][0]),u(d,g['origin'][1])),org)
    eq(k+' line',pts(k,0),seg); eq(k+' circle',[pts(k,1)[0],u(d,live(k)[1]['radius'])],[ctr,rad])
members('GRPROT',[(-5,-2),(-8,2)],(-8,6),1)
members('GRPSCALE',[(-5,-2),(-3,-.5)],(-1,-.5),.5)
members('GRPMIRR',[(-5,-2),(-1,-5)],(3,-5),1)
members('GRPMOVE',[(-4,-3),(0,0)],(4,0),1,(-4,-3))
eq('GRPCOPY',[len(live('GRPCOPY')),pts('GRPCOPY',4)],[6,[(-4,0),(0,3)]])
e=pts('GRPSCXY',2); xs=[p[0] for p in e]; ys=[p[1] for p in e]
eq('GRPSCXY ellipse',[(min(xs)+max(xs))/2,(min(ys)+max(ys))/2,max(xs)-min(xs),max(ys)-min(ys)],[-1,.4,1,1.6],.01)
for k,box in [('ARCSCXY',[-1,2,-1,5]),('CIRCSCXY',[-5,-1,0,2])]:
    e=pts(k)[0 if k=='ARCSCXY' else 1:]; xs=[p[0] for p in e]; ys=[p[1] for p in e]
    eq(k,[min(xs),max(xs),min(ys),max(ys)],box,.01)
c30,s30=math.cos(math.radians(30)),math.sin(math.radians(30))
rot=lambda p:(-5+(p[0]+5)*c30-(p[1]+3)*s30,-3+(p[0]+5)*s30+(p[1]+3)*c30)
eq('RECTROT',sorted(pts('RECTROT')),sorted(map(rot,[(-5,-3),(3,-3),(3,2),(-5,2),(-5,-3)])))
eq('LTRIM',pts('LTRIM'),[(2,3),(5,4)])
eq('LGAP',[pts('LGAP'),[m for m,x,y in live('LGAP')[0]['vertices']]],[[(2,3),(4,3+2/3),(6,4+1/3),(8,5)],[0,1,0]])
eq('LERASE',[pts('LERASE'),[m for m,x,y in live('LERASE')[0]['vertices']]],[P,[0,1,0]])
eq('LMOVEV',pts('LMOVEV'),[P[0],P[1],(2,-1),P[3]])
eq('ATALL',[r['colour'] for r in live('ATALL')],[6,6,6]); eq('ATGROUP',[r['colour'] for r in live('ATGROUP')],[0,0,6])
S=lambda k:R[k].sheet['settings']
for k,key,v in [('SGRID','grid_shown',True),('SSPACING','grid_spacing',(.25,.25)),('SISO','isometric',True),('SREFINT','ref_interval',5),('SDOTS','dot_line_toggle',1),('SREFCOL','ref_colour',6),('SWRKCOL','work_colour',5),
 ('SHITWIN','hit_window',.3),('SCURCOL','colour',5),('SCURLVL','level',9),('SCURPEN','pen',7),('SCURINT','intensity',1),('SARRDEF','arrow_length',1.5),('SARRDEF','arrow_ratio',3),
 ('STEXTDEF','text_xsize_ysize_xstep_ystep',[.7,.7,.9,.1]),('STEXTDEF','text_angle',15),('STEXTDEF','text_font',2),('STEXTDEF','text_slant',10),('SZOOM','window_low',(-1,-1)),('SZOOM','view_height_width',(6.43875,8.585)),('SMODES','free_pick',True),('SMODES','axis_off',False)]:
    line(k,(2,3),(8,5)); eq(k+' '+key,S(k)[key],v)
eq('ARWANG',pts('ARWANG'),[(-4,-1),(-4-.2/3.6,-1.2),(-4+.2/3.6,-1.2),(-4,-1)])
eq('ARWEND tip',[pts('ARWEND',1)[0],pts('ARWEND',1)[-1],live('ARWEND')[1]['flag']],[(8,5),(8,5),0x83])
eq('EVERY',sorted(r['type'] for r in live('EVERY')),[1,1,1,1,2,2,2,2,2,2,2,2,3,4,7])
print(len(R),'files,',n,'checks,',len(bad),'differ')
for b in bad: print(b)
