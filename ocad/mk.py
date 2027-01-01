#!/usr/bin/env python3
# mk.py NAME... - in the box: open the base map, do the words, save as c:\work\fine\NAME.ocd, picture shots/mk-NAME.png
import sys,os,subprocess,time
W=os.path.expanduser('~/work/ocad'); os.chdir(W)
ORDER=open('s/order.txt').read().split()
os.environ.update(DISPLAY=':535',PATH=W+'/s:'+os.environ['PATH'])
TOOL=dict(dup=201,chsym=226,border=251,reverse=276,undo=301,rmpoint=333,corner=358,normal=383,hatchdir=408,rotate=433,hole=459,cut=484,obj=509,point=535,curve=567,ellipse=592,circle=617,rect=642,straight=668,free=692)
def b(n): return [f'{TOOL[n]},81']
def sy(n):
    i=ORDER.index(f'{float(n)}'); return [f'{905+23*(i%5)},{107+23*(i//5)}']
def pts(p): return ':'.join(f'{x:g},{y:g}' for x,y in p)
END=['g:34,-25','w:.3']
def poly(s,*p,t='straight'): return b(t)+sy(s)+['G:'+pts(p)]+END
def at(s,x,y,t='straight'): return b(t)+sy(s)+[f'g:{x},{y}','w:.3']
def D(a,c): return ['D:'+pts([a,c]),'w:.4']
def drag(s,a,c,t='straight'): return b(t)+sy(s)+['G:'+pts([a,c]),'w:.3']
def sq(s,x0,y0,x1,y1): return poly(s,(x0,y0),(x1,y0),(x1,y1),(x0,y1))
def sel(x,y): return b('obj')+[f'g:{x},{y}','w:.3']
def tx(s,x,y,t):
    w=b('straight')+sy(s)+[f'g:{x},{y}','w:.4']
    for i,l in enumerate(t.split('\n')): w+=(['k:Return'] if i else [])+(['t:'+l] if l else [])
    return w+['w:.3']+b('obj')+['w:.3']
ZOOM=lambda k,z:['k:alt+v','w:.3','k:'+k,'w:.8','z:%s:0,0'%z]
def scales(m,e,n,a,g): return ['k:alt+o','k:s','win:Scales','w:.3','F:'+f'{m},{m},{m},10,{e},{n},{a},{g}','676,306','w:.8']
LINE=('base-line',[])
def on(base,*w): return (base,sum(w,[]))
D_={}
def d(name,base,*w): D_[name]=on(base,*w)
d('base-line','symbols',poly(201,(-20,0),(20,0)))
d('line-symbol','base-line',sel(0,0),sy(202),b('chsym'))
d('line-moved','base-line',sel(0,0),D((-20,0),(-20,10)))
d('line-deleted','base-line',sel(0,0),['k:Delete','w:.5'])
d('line-optimized','line-deleted',['k:alt+x','w:.3','k:o','w:1','k:Return','w:1','k:Return','w:.5'])
d('line-duplicated','base-line',sel(0,0),b('dup'))
d('line-rotated','base-line',sel(0,0),b('rotate'),['g:0,0','w:.3'],D((16,0),(0,16)))
d('line-cut','base-line',sel(-10,0),b('cut'),['g:0,0','w:.5'])
d('bend','symbols',poly(201,(-20,-10),(0,10),(20,-10)))
d('bend-normal','bend',sel(-10,0),b('normal'),['g:0,10','w:.5'])
d('bend-point-removed','bend',sel(-10,0),b('rmpoint'),['g:0,10','w:.5'])
d('fence','symbols',poly(208,(-20,0),(20,0)))
d('fence-reversed','fence',sel(0,0),b('reverse'))
d('point','symbols',at(101,0,0))
d('point-arrow','symbols',at(103,0,0))
d('point-arrow-90','symbols',drag(103,(0,0),(-10,0)))
d('area-square','symbols',sq(302,-10,-10,10,10))
d('area-hatched','symbols',sq(303,-10,-10,10,10))
d('area-hatch-turned','area-hatched',sel(-10,0),b('hatchdir'),D((0,0),(0,8)))
d('area-hole','area-square',sel(-10,0),b('straight'),b('hole'),['G:'+pts([(-4,-4),(4,-4),(4,4),(-4,4)])],END)
d('circle','symbols',b('circle'),sy(201),['G:-10,0:10,0'],END)
d('ellipse','symbols',b('ellipse'),sy(201),['G:-20,0:20,0','G:0,0:0,10'],END)
d('rectangle','symbols',b('rect'),sy(201),['G:-20,-10:20,-10','G:20,-10:20,10'],END)
d('polyline-closed','symbols',poly(201,(-20,-10),(20,-10),(20,10),(-20,10),(-20,-10)))
d('curve','symbols',b('curve'),sy(201),['G:-20,0:-20,12','G:20,0:20,-12'],END)
d('line-text','symbols',b('straight'),sy(406),['G:-20,0:20,0','g:34,-25','win:Edit Line Text','w:.3','t:OCAD line text','k:Return','w:.5'])
d('text','symbols',tx(401,0,0,'OCAD'))
d('text-accents','symbols',tx(401,-20,0,'Äöü ß é è ñ ç ø µ ° € ½'))
d('text-long','symbols',tx(401,-30,0,('abcdefghij0123456789'*10)))
d('text-lines','symbols',tx(401,0,0,'one\ntwo\nthree'))
d('text-empty','symbols',tx(401,0,0,''))
d('text-rotated','text',sel(1,1),b('rotate'),['g:0,0','w:.3'],D((16,0),(16,16)))
d('text-box','symbols',drag(401,(-20,10),(20,-10)),['t:OCAD','w:.3'],b('obj'),['w:.3'])
d('rect-symbol','symbols',b('straight'),sy(501),D((-20,-10),(20,10)))
ZM=lambda ups,z,click=True:['k:alt+v','w:.8']+['k:Up']*ups+['w:.3','k:Return','w:1.5']+(['444,429','w:2'] if click else [])+[f'z:{z}:0,0']
def E(n): return sy(n)+['k:alt+s','w:.5','k:e','w:2.5']
LOK=['664,301','w:1']; TOK=['693,296','w:1']; ROK=['679,289','w:1']
def menu(a,c): return ['k:alt+'+a,'w:.5','k:'+c,'w:1.2']
d('tiny-line','symbols',ZM(1,100),poly(201,(0,0),(0.1,0)),ZM(4,12.5))
d('far-line','symbols',ZM(8,0.78125,False),poly(201,(-384,-256),(384,256)),ZM(4,12.5))
d('offset-large','base-line',scales(10000,500000,6000000,0,500))
d('sym-width','base-line',E(201),['set:435,392:1.00'],LOK)
d('sym-colour','base-line',E(201),['cb:505,361:3'],LOK)
d('sym-round-ends','base-line',E(201),['416,418','w:.3'],LOK)
d('sym-renamed','base-line',E(201),['set:505,328:Renamed line'],LOK)
d('sym-renumbered','base-line',E(201),['set:455,296:999.1'],LOK)
d('sym-dashed','base-line',E(201),['383,253','w:.8','set:490,378:4.00','set:490,488:2.00'],LOK)
d('sym-hidden','base-line',sy(201),['k:alt+s','w:.8','32,289','w:1'])
d('sym-protected','base-line',sy(201),menu('s','t'))
CO=menu('s','o')+['350,308','w:.3','740,356','w:1.2']
d('colour-cmyk','base-line',CO,['set:400,404:50','697,281','w:.8','740,292','w:1'])
d('colour-renamed','base-line',CO,['set:500,282:Ink black','697,281','w:.8','740,292','w:1'])
d('text-size','text',E(401),['set:450,378:24.0'],TOK)
d('text-centred','text',E(401),['346,247','w:.8','cb:510,302:1'],TOK)
d('rect-grid','symbols',b('straight'),sy(502),D((-20,-12),(20,12)))
d('rect-grid-off','rect-grid',E(502),['425,441','w:.3'],ROK)
d('rect-grid-all-numbered','rect-grid',E(502),['set:660,469:0'],ROK)
d('info-text','base-line',['k:alt+f','w:.6','54,130','w:1.2','500,392','t:First line of the information','k:Return','t:Second line: Grüße, 20 °C','411,526','w:.8'])
d('two-lines','symbols',poly(201,(-20,0),(0,0)),poly(201,(0,0),(20,10)))
d('lines-merged','two-lines',sel(-10,0),['kd:shift','g:10,5','ku:shift','w:.4'],menu('e','m'))
d('area-bordered','area-square',sel(-10,0),sy(205),b('border'),['w:.8'])
d('many-300','symbols',at(101,-30,20),sel(-30,20),b('dup')*299)
d('empty',None,['ask:ctrl+n:New Map','w:.8','k:e','w:.3','k:Return','w:1.2'])
d('text-font','text',E(401),['626,327','w:.8','k:End','k:Up','k:Up','k:Up','k:Up','k:Up','k:Up','k:Up','k:Up','k:Return','w:.5'],TOK)
def title():
    r=subprocess.run(['xdotool','search','--name','^OCAD - ','getwindowname','%@'],capture_output=True,text=True).stdout
    return r.strip()
def m(*w): return subprocess.run(['s/m',*w]).returncode
def path(n): return 'c:\\work\\'+('symbols.ocd' if n=='symbols' else 'fine\\'+n+'.ocd')
def opn(n):
    m('k:Escape','ask:ctrl+o:Open','win:Open','w:.4','k:Home','k:shift+End','t:'+path(n),'k:Return','w:1.2'); 
    ok=path(n).lower() in title().lower()
    m(*b('obj'),'k:alt+v','k:r','w:.6','settle'); return ok
def save(n):
    f=f'box/pfx/drive_c/work/fine/{n}.ocd'
    m('k:alt+f','k:a','win:Save As','w:.3','k:Home','k:shift+End','t:c:\\work\\fine\\'+n+'.ocd','k:Return','yes','w:1')
    return os.path.exists(f) and title().lower().endswith(f'\\{n}.ocd'.lower())
def shot(n): subprocess.run(['bash','-c','. s/lib.sh; shot '+n])
if __name__=='__main__':
    subprocess.run(['bash','-c','. s/lib.sh; wake'])
    for n in sys.argv[1:]:
        base,w=D_[n]
        if base and not opn(base): print(n,'BASE NOT OPEN',title()); shot('fail'); break
        if m(*w): print(n,'WORDS FAILED'); shot('fail'); break
        m('settle')
        if not save(n): print(n,'NOT SAVED',title()); shot('fail'); break
        m('k:alt+v','k:r','w:.5','settle'); shot('mk-'+n); print(n,'ok',os.path.getsize(f'box/pfx/drive_c/work/fine/{n}.ocd'))
    subprocess.run(['bash','-c','. s/lib.sh; nap'])
