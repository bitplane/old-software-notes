def folder(user,project):
    s.home(); s.menu('FILE','Change Dir'); time.sleep(.6)
    s.type(user+'\n'); time.sleep(.5); s.type(project+'\n'); time.sleep(.8)
    if 'Y or N' in s.ask(): s.key('y'); time.sleep(.8)
    s.still(.5); s.home()
def export(code):
    for i in ('Make DXF','Make HPGL'):
        s.menu('OUTPUT',i); s.ans(code); time.sleep(.5); s.still(.6); s.yes(20)
    s.home()
def picture(path):
    s.home(); s.menu('DISPLAY','Redraw Sheet'); s.still(.8); s.nag(); s.home(); s.move(600,440); time.sleep(.3); s.still(.3); grab().save(path)
def restart():
    s.home(); s.menu('FILE','QUIT to DOS',wait=False); time.sleep(1.5); s.key('y'); time.sleep(3); s.still(1)
    s.type('tsquare\n'); time.sleep(6); s.type('1\n'); time.sleep(1.5); s.type('tsquare\n'); time.sleep(5); s.still(1)
    s.nag(); s.press(3); time.sleep(.5); s.press(1); time.sleep(.4); s.x,s.y=320,240; s.sync(); s.home()
def openno(n):
    s.home(); s.menu('FILE','Get Drawing',wait=False); t0=time.time()
    while 'file number' not in s.ask() and time.time()-t0<4: time.sleep(.05)
    s.type(f'{n}\n'); time.sleep(1); s.still(.8); s.nag()
def qs(title,nth=0,item='Options'):
    s.home(); s.menu(title,item,nth); out=[]; i=0
    while not s.idle() and i<25:
        a=s.ask()
        if not a: break
        out.append(a[:110]); i+=1; s.key('Return'); time.sleep(.2); s.still(.3)
    s.home(); print('==',title,nth,item); [print('  ',j+1,q) for j,q in enumerate(out)]
def sheet(): s.home(); s.menu('DISPLAY','Sheet View'); s.still(.5); s.home()
def save(name,code):
    s.home(); s.menu('FILE','Save Drawing'); t0=time.time()
    while 'drawing name' not in s.ask() and time.time()-t0<20: time.sleep(.1)
    s.type(name+'\n'); t0=time.time()
    while 'number' not in s.ask() and time.time()-t0<10: time.sleep(.1)
    s.type('1\n'); time.sleep(.4); s.yes(15); s.still(.4); s.yes(3)
    export(code); picture(D+f'/pics/{name}.png'); print('saved',name,code,flush=True)
def contact(names,out='c',cols=4):
    from PIL import Image,ImageDraw
    ims=[Image.open(D+f'/pics/{n}.png').convert('RGB').crop((0,18,640,462)) for n in names]
    c=Image.new('RGB',(cols*400,((len(ims)+cols-1)//cols)*278),(90,90,90))
    for i,(n,im) in enumerate(zip(names,ims)):
        c.paste(im.resize((398,276),1),(i%cols*400,i//cols*278)); ImageDraw.Draw(c).text((i%cols*400+200,i//cols*278+4),n,fill=(255,255,255))
    c.save(D+f'/shots/{out}.png')
def delete(name):
    s.home(); s.menu('FILE','Del Drawing',wait=False); t0=time.time()
    while 'drawing name' not in s.ask() and time.time()-t0<5: time.sleep(.1)
    s.type(name+'\n'); time.sleep(1.2); s.sync(); s.click(100,23); time.sleep(1.2); print(s.ask()); 
    if name in s.ask(): s.key('y'); time.sleep(1); 
    s.still(.5); s.home()
def title():
    s.home(); s.menu('FILE','Save Drawing',wait=False); t0=time.time()
    while 'drawing name' not in s.ask() and time.time()-t0<20: time.sleep(.1)
    time.sleep(.3); t=s.ask(); m=re.search(r'chars\s*\)\s*:\s*(.*?)(\s*/|$)',t); t=m[1].strip() if m else t
    for i in range(32): s.key('Delete')
    for i in range(32): s.key('BackSpace')
    s.key('Return'); time.sleep(.6); s.home(); return t
def reopen(names):
    exec(open(D+'/run/dump.py').read().replace("if __name__=='__main__':",'if 0:'),g:={})
    I=g['index']()
    for n in names:
        s.nag(); s.home(); s.clear(); openno(I[n]); s.home(); s.menu('DISPLAY','Sheet View'); s.still(.5); s.home()
        picture(D+f'/pics/{n}.re.png'); t=title()
        ok='ok' if t and (n==t or n.endswith(t) and len(n)-len(t)<=1) else 'TITLE?'
        print(n,I[n],ok,repr(t),flush=True); open(D+'/run/reopen.log','a').write(f'{n}\t{I[n]}\t{ok}\t{t}\n')
