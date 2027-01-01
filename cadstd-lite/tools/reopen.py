# reopen.py v5|v6 NAME.. : opens each file again, checks the title, takes the picture with the grid off
import sys,os,time,subprocess as S,hashlib
sys.dont_write_bytecode=True
import ui
v=sys.argv[1]
def title():
    return S.run(['bash','-c',"for i in $(xdotool search --onlyvisible --name 'CadStd Lite v' 2>/dev/null); do xdotool getwindowname $i; done"],capture_output=True,text=True).stdout.strip()
def wheel(n):
    for i in range(n): ui.x('click',4); time.sleep(.25)
for n in sys.argv[2:]:
    for go in range(2):
        ui.do('open C:\\n\\%s.cad'%n)
        ok=('\\%s.cad'%n) in title()
        if ok: break
        ui.do('k Escape')
    if not ok: print(n,'NOT OPENED',repr(title()),flush=True); continue
    ui.do('k Home'); time.sleep(.4)
    if v=='v5': ui.do('c 915 379'); ui.do('s .3'); ui.do('c 870 394')
    else: ui.do('c 408 57'); ui.do('s .3'); ui.do('c 408 75')
    time.sleep(.3)
    if n in('line-negative',): ui.do('k Next Next Next Next')
    if n=='text-long': ui.do('k Next Next')
    ui.do('m 400 680'); time.sleep(.5)
    crop='810x587+2+97' if v=='v5' else '808x610+2+74'
    p=f'{ui.D}/pics/{n}.png'
    S.run(['import','-window','root','-crop',crop,'+repage','-colors','64',p])
    print(n,'opened',hashlib.md5(open(p,'rb').read()).hexdigest()[:8],flush=True)
    if n in('circle-tiny','line-thin','line-thick','v5-line-thin'):
        xy=(10,10) if n=='circle-tiny' else (50,20)
        ui.do('m %d %d'%((31.5+2.69*xy[0],656-2.69*xy[1]) if v=='v5' else (33.5+2.513*xy[0],642.3-2.513*xy[1]))); wheel(30 if n=='circle-tiny' else 14); time.sleep(.6)
        S.run(['import','-window','root','-crop',crop,'+repage','-colors','64',f'{ui.D}/shots/zoom-{n}.png'])
